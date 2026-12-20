// Exhaustive TC checker over all t-complete S for true prime-exponent targets t <= TMAX.
// Compile: csc.exe /optimize+ /out:tc_exhaustive.exe tc_exhaustive.cs
using System;
using System.Diagnostics;

class TC {
    const int W = 5; // up to 320 coordinates

    static bool[] sieve(int n) {
        bool[] s = new bool[n + 1];
        for (int i = 0; i <= n; i++) s[i] = true;
        s[0] = false; if (n >= 1) s[1] = false;
        for (int i = 2; i * i <= n; i++)
            if (s[i]) for (int j = i * i; j <= n; j += i) s[j] = false;
        return s;
    }

    static bool allowed(int x) {
        int[] qs = { 3, 5, 7, 11 };
        foreach (int q in qs) {
            int r = (q - 3) / 2;
            if (x > r && x % q == r) return false;
        }
        return true;
    }

    static int topBit(ulong[] r, int off) {
        for (int w = W - 1; w >= 0; w--) {
            ulong v = r[off + w];
            if (v != 0) {
                int b = 63;
                while (((v >> b) & 1UL) == 0) b--;
                return w * 64 + b;
            }
        }
        return -1;
    }

    static void Main(string[] args) {
        int tmax = args.Length > 0 ? int.Parse(args[0]) : 280;
        int tstart = args.Length > 1 ? int.Parse(args[1]) : 56;
        bool[] sv = sieve(2 * tmax + 10);
        Stopwatch sw = Stopwatch.StartNew();
        long totalSubsets = 0, totalTargets = 0, fails = 0;
        for (int t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            System.Collections.Generic.List<int> b = new System.Collections.Generic.List<int>();
            System.Collections.Generic.List<int> c = new System.Collections.Generic.List<int>();
            for (int x = 0; x < t; x++) {
                if (sv[2 * x + 3]) b.Add(x);
                else if (allowed(x)) c.Add(x);
            }
            int nb = b.Count, nc = c.Count;
            long total = 1L << nc;
            totalSubsets += total; totalTargets++;
            if (nb + nc > 320 || nc > 26) {
                Console.WriteLine("SKIP t=" + t + " nb=" + nb + " nc=" + nc);
                continue;
            }
            int[] s = new int[nb + nc];
            ulong[] rows = new ulong[(t + 1) * W];
            ulong[] basis = new ulong[320 * W];
            for (long mask = 0; mask < total; mask++) {
                int n = nb + (int)popcount(mask);
                int p = 0;
                int ci = 0, bi = 0;
                for (int v = 0; v < t; v++) {
                    if (bi < nb && b[bi] == v) { s[p++] = v; bi++; }
                    else if (ci < nc && c[ci] == v) {
                        if (((mask >> ci) & 1L) != 0) s[p++] = v;
                        ci++;
                    }
                }
                int dmax = s[n - 1];
                Array.Clear(rows, 0, (dmax + 1) * W);
                for (int i = 0; i < n; i++) {
                    int si = s[i];
                    int wi = i / 64, shi = i % 64;
                    for (int j = i + 1; j < n; j++) {
                        int d = s[j] - si;
                        int off = d * W;
                        rows[off + wi] ^= 1UL << shi;
                        rows[off + j / 64] ^= 1UL << (j % 64);
                    }
                }
                Array.Clear(basis, 0, 320 * W);
                int rank = 0;
                int idx = n;
                for (int k = 1; k <= dmax; k++) {
                    int v = t - k;
                    while (idx > 0 && s[idx - 1] > v) idx--;
                    bool inS = idx > 0 && s[idx - 1] == v;
                    if (inS) continue;
                    int roff = k * W;
                    // reduce row in place
                    while (true) {
                        int pb = topBit(rows, roff);
                        if (pb < 0) break;
                        int boff = pb * W;
                        bool zero = true;
                        for (int w = 0; w < W; w++) if (basis[boff + w] != 0) { zero = false; break; }
                        if (zero) {
                            for (int w = 0; w < W; w++) basis[boff + w] = rows[roff + w];
                            rank++;
                            break;
                        }
                        for (int w = 0; w < W; w++) rows[roff + w] ^= basis[boff + w];
                    }
                }
                if (rank != n - 1) {
                    fails++;
                    Console.WriteLine("FAIL t=" + t + " mask=" + mask + " n=" + n + " D=" + dmax + " rank=" + rank + " n-1=" + (n - 1));
                    Console.Write("S=");
                    for (int i = 0; i < n; i++) Console.Write(s[i] + " ");
                    Console.WriteLine();
                    if (fails > 20) { Console.WriteLine("too many fails, stopping"); return; }
                }
            }
            Console.WriteLine("t=" + t + " done subsets=" + total + " nb=" + nb + " nc=" + nc + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1") + "s cum_subsets=" + totalSubsets + " fails=" + fails);
        }
        Console.WriteLine("ALL DONE targets=" + totalTargets + " subsets=" + totalSubsets + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1") + "s");
    }

    static int popcount(long x) {
        int c = 0;
        while (x != 0) { x &= x - 1; c++; }
        return c;
    }
}
