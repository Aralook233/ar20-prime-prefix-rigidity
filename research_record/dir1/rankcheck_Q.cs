// Exhaustive check of the low-window linear rank phenomenon for ALL palindromic H
// deg h <= Hmax, window N=2h.
// For each H: A0 = A_prefix / H mod X^{N+1}; equations at composite 2n+3:
//   sum_j A0[n-j] * g_j = 0, with g_j = g_{h-j} (symmetric G).
// Report H where kernel dimension != 1 (H itself always in kernel).
// Build: csc /unsafe /optimize+ /platform:x64 /out:rankcheck.exe rankcheck.cs
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading.Tasks;

class RankCheck
{
    static bool[] isp;
    static int Hmax, Nmax, Q;
    static byte[] a;
    static void Sieve(int n)
    {
        isp = new bool[n + 1];
        for (int i = 2; i <= n; i++) isp[i] = true;
        for (int i = 2; (long)i * i <= n; i++)
            if (isp[i]) for (int j = i * i; j <= n; j += i) isp[j] = false;
    }
    static int Lead(ulong x)
    {
        // position of highest set bit, x != 0
        int r = 0;
        if ((x >> 32) != 0) { x >>= 32; r += 32; }
        if ((x >> 16) != 0) { x >>= 16; r += 16; }
        if ((x >> 8) != 0) { x >>= 8; r += 8; }
        if ((x >> 4) != 0) { x >>= 4; r += 4; }
        if ((x >> 2) != 0) { x >>= 2; r += 2; }
        if ((x >> 1) != 0) { x >>= 1; r += 1; }
        return r;
    }
    static void Main(string[] args)
    {
        Hmax = int.Parse(args[0]); Q = args.Length > 1 ? int.Parse(args[1]) : 1000000;
        Nmax = Math.Max(56, 2 * Hmax);
        Sieve(4 * Hmax + 10);
        a = new byte[Nmax + 1];
        for (int n = 0; n <= Nmax; n++) a[n] = (byte)(isp[2 * n + 3] ? 1 : 0);
        var sw = Stopwatch.StartNew();
        int badTotal = 0;
        for (int h = 0; h <= Hmax; h++)
        {
            int N = Math.Max(56, 2 * h);
            int nvars = h / 2 + 1;
            int free = h / 2;
            long total = 1L << free;
            int bad = 0;
            object lockb = new object();
            var badlist = new List<ulong>();
            Parallel.For(0L, total, new ParallelOptions { MaxDegreeOfParallelism = 12 }, mask =>
            {
                ulong H = 1UL | (1UL << h);
                for (int i = 1; i <= free; i++)
                {
                    if (((mask >> (i - 1)) & 1L) != 0)
                    {
                        H |= 1UL << i;
                        if (i != h - i) H |= 1UL << (h - i);
                    }
                }
                byte[] a0 = new byte[N + 1];
                for (int n = 0; n <= N; n++)
                {
                    int s = a[n];
                    int up = Math.Min(h, n);
                    for (int i = 1; i <= up; i++)
                        if (((H >> i) & 1UL) != 0) s ^= a0[n - i];
                    a0[n] = (byte)s;
                }
                ulong[] basis = new ulong[nvars];
                int rank = 0;
                for (int n = 0; n <= N; n++)
                {
                    if (a[n] != 0) continue;
                    { int x0 = 2 * n + 3; bool okq = false; for (int qq = 3; qq <= Q; qq += 2) if (x0 % qq == 0) { okq = true; break; } if (!okq) continue; }
                    ulong x = 0;
                    int up = Math.Min(n, h);
                    for (int j = 0; j <= up; j++)
                        if (a0[n - j] != 0)
                        {
                            int vi = j <= h - j ? j : h - j;
                            x ^= 1UL << vi;
                        }
                    while (x != 0)
                    {
                        int p = Lead(x);
                        if (basis[p] != 0) x ^= basis[p];
                        else { basis[p] = x; rank++; break; }
                    }
                }
                int dim = nvars - rank;
                if (dim != 1)
                {
                    lock (lockb) { bad++; badlist.Add(H); }
                }
            });
            badTotal += bad;
            Console.WriteLine("h=" + h + " Hcount=" + total + " bad(dim!=1)=" + bad + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
            foreach (ulong H in badlist) Console.WriteLine("  BAD H=" + H.ToString("x"));
        }
        Console.WriteLine("TOTAL BAD " + badTotal);
    }
}





