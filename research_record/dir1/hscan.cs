// Fast h-only scan for AR20 prime polynomial, C# (.NET Framework 4.x csc).
// h(m) = deg gcd(A_m, reverse(A_m)) over F2.
// Usage: hscan N threads chunksize outfile
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Text;
using System.Threading.Tasks;

class HScan
{
    static bool[] isp;
    static int[] primes; // 0-based: primes[0]=2, primes[1]=3,...

    static void Sieve(int n)
    {
        isp = new bool[n + 1];
        for (int i = 2; i <= n; i++) isp[i] = true;
        for (int i = 2; (long)i * i <= n; i++)
            if (isp[i]) for (int j = i * i; j <= n; j += i) isp[j] = false;
        var l = new List<int>();
        for (int i = 2; i <= n; i++) if (isp[i]) l.Add(i);
        primes = l.ToArray();
    }

    static unsafe int Deg(ulong* a, int len)
    {
        while (len > 0 && a[len - 1] == 0) len--;
        if (len == 0) return -1;
        ulong w = a[len - 1];
        int b = 0;
        if ((w >> 32) == 0) { b += 32; w <<= 32; }
        if ((w >> 48) == 0) { b += 16; w <<= 16; }
        if ((w >> 56) == 0) { b += 8; w <<= 8; }
        if ((w >> 60) == 0) { b += 4; w <<= 4; }
        if ((w >> 62) == 0) { b += 2; w <<= 2; }
        if ((w >> 63) == 0) { b += 1; }
        return (len - 1) * 64 + (63 - b);
    }
    static int TrimLenFromEnd(ulong[] a, int len)
    {
        while (len > 0 && a[len - 1] == 0) len--;
        return len;
    }
    static unsafe int TrimLen(ulong* a, int len)
    {
        while (len > 0 && a[len - 1] == 0) len--;
        return len;
    }
    static unsafe void XorShift(ulong* dst, int dlen, ulong* src, int slen, int sh)
    {
        int ws = sh >> 6, bs = sh & 63;
        if (bs == 0)
        {
            for (int i = 0; i < slen; i++) dst[ws + i] ^= src[i];
        }
        else
        {
            ulong carry = 0;
            for (int i = 0; i < slen; i++)
            {
                ulong v = src[i];
                dst[ws + i] ^= (v << bs) | carry;
                carry = v >> (64 - bs);
            }
            if (carry != 0)
            {
                if (ws + slen < dlen) dst[ws + slen] ^= carry;
                else throw new Exception("overflow");
            }
        }
    }
    // gcd degree; a and b work buffers (overwritten)
    static int GcdDeg(ulong[] a, ulong[] b, int lena, int lenb)
    {
        int da, db;
        unsafe
        {
            fixed (ulong* pa = a, pb = b)
            {
                ulong* x = pa; ulong* y = pb;
                lena = TrimLen(x, lena); lenb = TrimLen(y, lenb);
                while (lenb > 0)
                {
                    da = Deg(x, lena); db = Deg(y, lenb);
                    if (da < db)
                    {
                        ulong* t = x; x = y; y = t;
                        int tl = lena; lena = lenb; lenb = tl;
                    }
                    db = Deg(y, lenb);
                    while (true)
                    {
                        da = Deg(x, lena);
                        if (da < db) break;
                        XorShift(x, lena, y, lenb, da - db);
                        lena = TrimLen(x, lena);
                        if (lena == 0) break;
                    }
                    // swap: x <- y (divisor), y <- remainder
                    ulong* t2 = x; x = y; y = t2;
                    int tl2 = lena; lena = lenb; lenb = tl2;
                }
                return Deg(x, lena);
            }
        }
    }
    static ulong Rev64(ulong x)
    {
        x = ((x & 0x5555555555555555UL) << 1) | ((x >> 1) & 0x5555555555555555UL);
        x = ((x & 0x3333333333333333UL) << 2) | ((x >> 2) & 0x3333333333333333UL);
        x = ((x & 0x0F0F0F0F0F0F0F0FUL) << 4) | ((x >> 4) & 0x0F0F0F0F0F0F0F0FUL);
        x = ((x & 0x00FF00FF00FF00FFUL) << 8) | ((x >> 8) & 0x00FF00FF00FF00FFUL);
        x = ((x & 0x0000FFFF0000FFFFUL) << 16) | ((x >> 16) & 0x0000FFFF0000FFFFUL);
        return (x << 32) | (x >> 32);
    }

    static void Main(string[] args)
    {
        int N = int.Parse(args[0]);
        int nthr = int.Parse(args[1]);
        int chunksize = int.Parse(args[2]);
        string outfile = args[3];
        double x = N;
        int bound = N < 6 ? 20 : (int)(x * (Math.Log(x) + Math.Log(Math.Log(x))) * 1.15) + 100;
        Sieve(bound);
        while (primes.Length < N) { bound *= 2; Sieve(bound); }
        int nchunks = (N - 8 + chunksize - 1) / chunksize;
        var sw = Stopwatch.StartNew();
        var results = new List<int>[nchunks];
        Parallel.For(0, nchunks, new ParallelOptions { MaxDegreeOfParallelism = nthr }, ci =>
        {
            int lo = 9 + ci * chunksize;
            int hi = Math.Min(N, lo + chunksize - 1);
            if (lo > hi) { results[ci] = new List<int>(); return; }
            int dmax = (primes[N - 1] - 3) / 2;
            int cap = dmax / 64 + 4;
            ulong[] arrA = new ulong[cap], g1 = new ulong[cap], g2 = new ulong[cap];
            int lena = 0;
            int dlo = (primes[lo - 1] - 3) / 2;
            for (int idx = 1; idx < lo; idx++)
            {
                int p = primes[idx]; int e = (p - 3) / 2;
                arrA[e >> 6] |= 1UL << (e & 63);
            }
            lena = dlo / 64 + 1;
            var local = new List<int>(hi - lo + 1);
            for (int m = lo; m <= hi; m++)
            {
                int d = (primes[m - 1] - 3) / 2;
                int nbits = d + 1, nwords = (nbits + 63) / 64, pad = nwords * 64 - nbits;
                unsafe
                {
                    fixed (ulong* pa = arrA, pb = g2)
                    {
                        // write reversed polynomial into g2
                        for (int i = 0; i < nwords; i++)
                        {
                            ulong r0 = Rev64(pa[nwords - 1 - i]);
                            if (pad == 0) pb[i] = r0;
                            else
                            {
                                ulong v = r0 >> pad;
                                if (i + 1 < nwords) v |= Rev64(pa[nwords - 2 - i]) << (64 - pad);
                                pb[i] = v;
                            }
                        }
                    }
                    // copy A into g1
                    fixed (ulong* pa = arrA, p1 = g1)
                    {
                        for (int i = 0; i < nwords; i++) p1[i] = pa[i];
                    }
                }
                int rlen = TrimLenFromEnd(g2, nwords);
                int h = GcdDeg(g1, g2, lena, rlen);
                local.Add(h);
                if (m < hi)
                {
                    int p = primes[m]; int e = (p - 3) / 2;
                    arrA[e >> 6] |= 1UL << (e & 63);
                    lena = e / 64 + 1;
                }
            }
            results[ci] = local;
        });
        var all = new List<int>(N - 8);
        for (int ci = 0; ci < nchunks; ci++) { if (results[ci] != null) all.AddRange(results[ci]); }
        using (var f = new StreamWriter(outfile))
        {
            int maxh = 0, maxm = 0;
            var recs = new StringBuilder();
            for (int m = 9; m <= N; m++)
            {
                int h = all[m - 9];
                f.WriteLine(m + " " + h);
                if (h > maxh) { maxh = h; maxm = m; recs.Append("(" + m + "," + h + ") "); }
            }
            Console.Error.WriteLine("N=" + N + " hmax=" + maxh + " at m=" + maxm + " time=" + sw.Elapsed.TotalSeconds + "s records=" + recs);
        }
    }
}

