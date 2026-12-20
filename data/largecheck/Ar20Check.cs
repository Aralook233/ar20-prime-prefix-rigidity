// AR20 actual-prefix KernelSupportRigid checker, C# (.NET Framework 4.x, csc /unsafe /optimize+).
//
// For each m, A_m = sum_{j: 2j+3 prime, j <= (p_m-3)/2} X^j over F2.
// H = gcd(A, reverse(A)), h = deg H, A0 = A/H, d = floor(h/2)+1.
// The h-symmetric G of degree <= h are G = sum_{i<d} g_i S_i with
// S_i = X^i + X^{h-i} (i != h-i), S_{h/2}=X^{h/2}.  E=A0*G.
// Support-exclusion holds iff the linear map g -> E has kernel exactly {0, H-vector}
// on the zero-coefficient rows of A.  We compute the rank of those rows
// (e = 0..D with A_e=0), stopping as soon as rank reaches d-1.
// If the final rank is d-1, kernel dim = 1 and (since H is always in the kernel) it is span(H).
// If the final rank is < d-1, a nontrivial kernel vector exists: a genuine counterexample.
//
// Usage: Ar20Check.exe <start_m> <end_m> <threads> <chunksize> <outdir> [tag]
// Per-chunk checkpoint files chunk_<lo>_<hi>.txt are skipped on restart.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Threading;

class Ar20Check
{
    static int[] primes;
    static string outdir;
    static int chunkSize;
    static int nextChunk = -1;
    static int totalChunks;
    static long totalCand = 0;
    static object logLock = new object();
    static Stopwatch sw;
    static string progressPath;
    static int startM, endM;
    static int chunksDoneBefore = 0;

    static int[] SievePrimes(int n)
    {
        bool[] isp = new bool[n + 1];
        for (int i = 2; i <= n; i++) isp[i] = true;
        for (int i = 2; (long)i * i <= n; i++)
            if (isp[i])
                for (long j = (long)i * i; j <= n; j += i) isp[j] = false;
        List<int> l = new List<int>();
        for (int i = 2; i <= n; i++) if (isp[i]) l.Add(i);
        return l.ToArray();
    }

    // ---------------- polynomial primitives (little-endian u64 words) ----------------

    static unsafe int Degree(ulong* a, int len)
    {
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

    static unsafe int DegOfWord(ulong w)
    {
        int b = 0;
        if ((w >> 32) == 0) { b += 32; w <<= 32; }
        if ((w >> 48) == 0) { b += 16; w <<= 16; }
        if ((w >> 56) == 0) { b += 8; w <<= 8; }
        if ((w >> 60) == 0) { b += 4; w <<= 4; }
        if ((w >> 62) == 0) { b += 2; w <<= 2; }
        if ((w >> 63) == 0) { b += 1; }
        return 63 - b;
    }

    static unsafe void XorShift(ulong* dst, ulong* src, int slen, int sh)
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
            if (carry != 0) dst[ws + slen] ^= carry;
        }
    }

    // Euclidean gcd, consumes the two work buffers, copies gcd into hout; returns degree.
    static unsafe int GcdDeg(ulong* px, ulong* py, int lena, int lenb, ulong* hout)
    {
        ulong* x = px; ulong* y = py;
        int lx = lena, ly = lenb;
        while (lx > 0 && x[lx - 1] == 0) lx--;
        while (ly > 0 && y[ly - 1] == 0) ly--;
        if (lx == 0)
        {
            for (int i = 0; i < ly; i++) hout[i] = y[i];
            return ly == 0 ? -1 : Degree(y, ly);
        }
        if (ly == 0)
        {
            for (int i = 0; i < lx; i++) hout[i] = x[i];
            return Degree(x, lx);
        }
        while (ly > 0)
        {
            int dx = Degree(x, lx);
            int dy = Degree(y, ly);
            if (dx < dy)
            {
                ulong* tp = x; x = y; y = tp;
                int tl = lx; lx = ly; ly = tl;
                int td = dx; dx = dy; dy = td;
            }
            // x mod y: high-degree shifted cancellations
            while (dx >= dy)
            {
                XorShift(x, y, ly, dx - dy);
                while (lx > 0 && x[lx - 1] == 0) lx--;
                if (lx == 0) break;
                dx = Degree(x, lx);
            }
            // swap: new x = old y (divisor), new y = remainder
            ulong* tp2 = x; x = y; y = tp2;
            int tl2 = lx; lx = ly; ly = tl2;
        }
        for (int i = 0; i < lx; i++) hout[i] = x[i];
        return Degree(x, lx);
    }

    // q = a / h (exact division), a has degree da, h has degree dh.
    // qbuf must be zeroed for qlen words by caller (we zero it here).
    static unsafe bool DivExact(ulong* a, int da, ulong* hbuf, int dh, ulong* rem, ulong* qbuf, int qwords)
    {
        int aw = da / 64 + 1;
        for (int i = 0; i < aw; i++) rem[i] = a[i];
        for (int i = 0; i < qwords; i++) qbuf[i] = 0;
        int hw = dh / 64 + 1;
        int dr = da;
        while (dr >= dh)
        {
            int s = dr - dh;
            qbuf[s >> 6] |= 1UL << (s & 63);
            XorShift(rem, hbuf, hw, s);
            // find new degree; bit dr has been cancelled
            int hi = (dr - 1) >> 6;
            while (hi >= 0 && rem[hi] == 0) hi--;
            if (hi < 0) { dr = -1; break; }
            dr = hi * 64 + DegOfWord(rem[hi]);
        }
        // exact division should leave zero remainder
        for (int i = 0; i <= dr; i++) { }
        for (int i = 0; i < aw; i++) if (rem[i] != 0) return false;
        return true;
    }

    // ---------------- per-chunk work ----------------

    class ChunkStat
    {
        public int lo, hi, maxh, maxd, maxRank, fails, skipped, rowsTotal, maxRows;
        public long cands;
        public double seconds;
    }

    static ChunkStat ProcessChunk(int lo, int hi)
    {
        ChunkStat st = new ChunkStat();
        st.lo = lo; st.hi = hi;
        Stopwatch csw = Stopwatch.StartNew();
        string path = Path.Combine(outdir, "chunk_" + lo + "_" + hi + ".txt");
        int dmax = (primes[hi - 1] - 3) / 2;
        int cap = dmax / 64 + 8;
        ulong[] arrA = new ulong[cap];
        ulong[] g1 = new ulong[cap];
        ulong[] g2 = new ulong[cap];
        ulong[] hbuf = new ulong[cap];
        ulong[] rem = new ulong[cap];
        ulong[] qbuf = new ulong[cap];
        for (int idx = 1; idx < lo; idx++)
        {
            int e = (primes[idx] - 3) / 2;
            arrA[e >> 6] |= 1UL << (e & 63);
        }
        List<string> lines = new List<string>(hi - lo + 1);
        for (int m = lo; m <= hi; m++)
        {
            int d = (primes[m - 1] - 3) / 2;
            if (m > lo)
            {
                // was added at the end of the previous iteration
            }
            if ((arrA[d >> 6] & (1UL << (d & 63))) == 0) arrA[d >> 6] |= 1UL << (d & 63);
            int nwords = d / 64 + 1;
            int pad = nwords * 64 - (d + 1);
            int h = -1;
            bool divok = true;
            int dd = 1, target = 0, rank = 0, rows = 0;
            string status = "OK";
            unsafe
            {
                fixed (ulong* pa = arrA, p1 = g1, p2 = g2, ph = hbuf, pr = rem, pq = qbuf)
                {
                    // reverse A (degree d) into g2
                    for (int i = 0; i < nwords; i++) p2[i] = p1[i] = 0;
                    for (int i = 0; i < nwords; i++) p1[i] = pa[i];
                    // rev words: reverse_bits of arrA[nwords-1-i], then shift right by pad
                    if (pad == 0)
                    {
                        for (int i = 0; i < nwords; i++) p2[i] = Rev64(pa[nwords - 1 - i]);
                    }
                    else
                    {
                        for (int i = 0; i < nwords; i++)
                        {
                            ulong v = Rev64(pa[nwords - 1 - i]) >> pad;
                            if (i + 1 < nwords) v |= Rev64(pa[nwords - 2 - i]) << (64 - pad);
                            p2[i] = v;
                        }
                    }
                    // gcd
                    h = GcdDeg(p1, p2, nwords, nwords, ph);
                    dd = h / 2 + 1;
                    target = dd - 1;
                    if (h >= 2)
                    {
                        int hwords = h / 64 + 1;
                        // A0 = A / H
                        divok = DivExact(pa, d, ph, h, pr, pq, (d - h) / 64 + 1);
                        if (!divok) status = "DIVFAIL";
                        else
                        {
                            // Gaussian elimination of rows at zero coefficients of A, until rank = dd-1
                            ulong[] basis = new ulong[dd];
                            int Dmh = d - h;
                            int p1w = (Dmh) / 64 + 1;
                            int rank_ = 0;
                            int e = 0;
                            for (; e <= d && rank_ < target; e++)
                            {
                                if (((pa[e >> 6] >> (e & 63)) & 1UL) != 0) continue;
                                rows++;
                                ulong row = 0;
                                for (int i = 0; i < dd; i++)
                                {
                                    int j1 = e - i;
                                    int j2 = e - (h - i);
                                    bool c1 = (j1 >= 0 && j1 <= Dmh) && (((pq[j1 >> 6] >> (j1 & 63)) & 1UL) != 0);
                                    bool c2 = (i != h - i) && (j2 >= 0 && j2 <= Dmh) && (((pq[j2 >> 6] >> (j2 & 63)) & 1UL) != 0);
                                    if (c1 ^ c2) row |= 1UL << i;
                                }
                                while (row != 0)
                                {
                                    int p = 0;
                                    ulong low = row & (ulong)(-(long)row);
                                    while (low > 1) { low >>= 1; p++; }
                                    if (basis[p] != 0) row ^= basis[p];
                                    else { basis[p] = row; rank_++; break; }
                                }
                            }
                            rank = rank_;
                            if (rank_ == target) status = "OK";
                            else status = "COUNTEREXAMPLE";
                            if (rows > st.maxRows) st.maxRows = rows;
                            st.rowsTotal += rows;
                        }
                    }
                    else
                    {
                        status = "OK";
                    }
                }
            }
            if (h > st.maxh) st.maxh = h;
            if (dd > st.maxd) st.maxd = dd;
            if (rank > st.maxRank) st.maxRank = rank;
            if (status == "COUNTEREXAMPLE" || status == "DIVFAIL") st.fails++;
            st.cands += (1L << dd);
            lines.Add(m + " " + h + " " + dd + " " + rank + " " + status);
            if (m < hi)
            {
                int e = (primes[m] - 3) / 2;
                arrA[e >> 6] |= 1UL << (e & 63);
            }
        }
        st.seconds = csw.Elapsed.TotalSeconds;
        // write atomically
        string tmp = path + ".tmp" + Thread.CurrentThread.ManagedThreadId;
        File.WriteAllLines(tmp, lines);
        if (File.Exists(path)) File.Delete(path);
        File.Move(tmp, path);
        return st;
    }

    static unsafe ulong Rev64(ulong x)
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
        startM = int.Parse(args[0]);
        endM = int.Parse(args[1]);
        int nthr = int.Parse(args[2]);
        chunkSize = int.Parse(args[3]);
        outdir = args[4];
        Directory.CreateDirectory(outdir);
        progressPath = Path.Combine(outdir, "progress.log");
        double x = endM;
        int bound = endM < 6 ? 20 : (int)(x * (Math.Log(x) + Math.Log(Math.Log(x))) * 1.3) + 1000;
        while (true)
        {
            primes = SievePrimes(bound);
            if (primes.Length >= endM) break;
            bound *= 2;
        }
        Console.Error.WriteLine("primes ready: " + primes.Length + " bound " + bound + " last " + primes[endM - 1]);
        totalChunks = (endM - startM + chunkSize) / chunkSize;
        // pre-count existing chunk files
        for (int ci = 0; ci < totalChunks; ci++)
        {
            int lo = startM + ci * chunkSize;
            int hi = Math.Min(endM, lo + chunkSize - 1);
            if (File.Exists(Path.Combine(outdir, "chunk_" + lo + "_" + hi + ".txt"))) chunksDoneBefore++;
        }
        Console.Error.WriteLine("chunks=" + totalChunks + " preexisting=" + chunksDoneBefore + " threads=" + nthr);
        sw = Stopwatch.StartNew();
        Thread[] th = new Thread[nthr];
        for (int t = 0; t < nthr; t++)
        {
            th[t] = new Thread(() =>
            {
                while (true)
                {
                    int ci = Interlocked.Increment(ref nextChunk);
                    if (ci >= totalChunks) break;
                    int lo = startM + ci * chunkSize;
                    int hi = Math.Min(endM, lo + chunkSize - 1);
                    string path = Path.Combine(outdir, "chunk_" + lo + "_" + hi + ".txt");
                    if (File.Exists(path)) continue;
                    ChunkStat st;
                    try
                    {
                        st = ProcessChunk(lo, hi);
                    }
                    catch (Exception ex)
                    {
                        lock (logLock)
                        {
                            File.AppendAllText(progressPath, "ERROR " + lo + "-" + hi + " " + ex + "\n");
                        }
                        continue;
                    }
                    lock (logLock)
                    {
                        int done = 0;
                        for (int cj = 0; cj < totalChunks; cj++)
                        {
                            int l2 = startM + cj * chunkSize;
                            int h2 = Math.Min(endM, l2 + chunkSize - 1);
                            if (File.Exists(Path.Combine(outdir, "chunk_" + l2 + "_" + h2 + ".txt"))) done++;
                        }
                        totalCand += st.cands;
                        string line = string.Format("chunk {0}-{1} done={2}/{3} maxh={4} maxd={5} fails={6} cands={7} rows={8} maxrows={9} chunksec={10:F2} wallsec={11:F1} t={12}",
                            st.lo, st.hi, done, totalChunks, st.maxh, st.maxd, st.fails, st.cands, st.rowsTotal, st.maxRows, st.seconds, sw.Elapsed.TotalSeconds, DateTime.UtcNow.ToString("HH:mm:ss"));
                        File.AppendAllText(progressPath, line + "\n");
                        Console.Error.WriteLine(line);
                    }
                }
            });
            th[t].IsBackground = false;
            th[t].Start();
        }
        for (int t = 0; t < nthr; t++) th[t].Join();
        Console.Error.WriteLine("ALL DONE wallsec=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
