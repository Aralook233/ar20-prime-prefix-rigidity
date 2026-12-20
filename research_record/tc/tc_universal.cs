// Test whether the *set-independent* "forbidden rows" V(t,g) already span
// the even-weight space on every t-complete S (stronger than TC).
// V = { t-x : g <= x <= D, x not Allowed }, D=max S, g=t-D.
// U = V union {1,...,g-1} (short rows always kept).
// Compile: csc /optimize+ /out:tc_universal.exe tc_universal.cs
// Usage: tc_universal.exe TMAX [TSTART]
using System;
using System.Collections.Generic;
using System.Diagnostics;

class Universal {
    static bool[] sv, allowedArr;
    const int WMAX = 5;

    static int topBit(ulong[] r, int off, int W) {
        for (int w = W - 1; w >= 0; w--) {
            ulong v = r[off + w];
            if (v != 0) { int b = 63; while (((v >> b) & 1UL) == 0) b--; return w * 64 + b; }
        }
        return -1;
    }

    static int rankSel(ulong[] rows, int[] ks, int nk, int n, int W, ulong[] basis, ulong[] tmp) {
        Array.Clear(basis, 0, n * W);
        int rank = 0;
        for (int z = 0; z < nk; z++) {
            int k = ks[z];
            for (int w = 0; w < W; w++) tmp[w] = rows[k * W + w];
            while (true) {
                int pb = topBit(tmp, 0, W);
                if (pb < 0) break;
                int boff = pb * W;
                bool zero = true;
                for (int w = 0; w < W; w++) if (basis[boff + w] != 0) { zero = false; break; }
                if (zero) { for (int w = 0; w < W; w++) basis[boff + w] = tmp[w]; rank++; break; }
                for (int w = 0; w < W; w++) tmp[w] ^= basis[boff + w];
            }
        }
        return rank;
    }

    static void Main(string[] args) {
        int tmax = int.Parse(args[0]);
        int tstart = args.Length > 1 ? int.Parse(args[1]) : 56;
        sv = new bool[2 * tmax + 20];
        for (int i = 0; i < sv.Length; i++) sv[i] = true;
        sv[0] = false; sv[1] = false;
        for (int i = 2; i * i < sv.Length; i++) if (sv[i]) for (int j = i * i; j < sv.Length; j += i) sv[j] = false;
        allowedArr = new bool[tmax + 2];
        for (int x = 0; x < allowedArr.Length; x++) {
            bool ok = true;
            foreach (int q in new int[] { 3, 5, 7, 11 }) { int r = (q - 3) / 2; if (x > r && x % q == r) { ok = false; break; } }
            allowedArr[x] = ok;
        }
        Stopwatch sw = Stopwatch.StartNew();
        long total = 0, badV = 0, badU = 0; long targets = 0;
        for (int t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            targets++;
            List<int> B = new List<int>(), C = new List<int>();
            for (int x = 0; x < t; x++) { if (sv[2 * x + 3]) B.Add(x); else if (allowedArr[x]) C.Add(x); }
            int nb = B.Count, nc = C.Count;
            long nm = 1L << nc;
            int maxn = nb + nc;
            int W = (maxn + 63) / 64;
            ulong[] rows = new ulong[(t + 2) * W];
            ulong[] basis = new ulong[(maxn + 2) * W];
            ulong[] tmp = new ulong[W];
            int[] s = new int[maxn];
            int[] ksV = new int[t + 2], ksU = new int[t + 2];
            for (long mask = 0; mask < nm; mask++) {
                int n = nb + (int)popcount(mask);
                int p = 0, ci = 0, bi = 0;
                for (int v = 0; v < t; v++) {
                    if (bi < nb && B[bi] == v) { s[p++] = v; bi++; }
                    else if (ci < nc && C[ci] == v) { if (((mask >> ci) & 1L) != 0) s[p++] = v; ci++; }
                }
                int D = s[n - 1]; int g = t - D;
                Array.Clear(rows, 0, (D + 1) * W);
                for (int i = 0; i < n; i++) {
                    int si = s[i]; int wi = i / 64, shi = i % 64;
                    for (int j = i + 1; j < n; j++) {
                        int d = s[j] - si; int off = d * W;
                        rows[off + wi] ^= 1UL << shi;
                        rows[off + j / 64] ^= 1UL << (j % 64);
                    }
                }
                int nv = 0;
                for (int x = g; x <= D; x++) if (!allowedArr[x]) ksV[nv++] = t - x;
                int nu = 0;
                for (int k = 1; k < g; k++) ksU[nu++] = k;
                for (int z = 0; z < nv; z++) ksU[nu++] = ksV[z];
                int rv = rankSel(rows, ksV, nv, n, W, basis, tmp);
                int ru = rankSel(rows, ksU, nu, n, W, basis, tmp);
                total++;
                if (rv != n - 1) {
                    badV++;
                    if (badV <= 10) Console.WriteLine("VFAIL t=" + t + " mask=" + mask + " n=" + n + " D=" + D + " g=" + g + " rank=" + rv + " n-1=" + (n - 1));
                }
                if (ru != n - 1) {
                    badU++;
                    if (badU <= 10) Console.WriteLine("UFAIL t=" + t + " mask=" + mask + " n=" + n + " D=" + D + " g=" + g + " rank=" + ru + " n-1=" + (n - 1));
                }
                if (badU > 50 && badV > 50) { Console.WriteLine("too many"); return; }
            }
            Console.WriteLine("t=" + t + " done total=" + total + " badV=" + badV + " badU=" + badU + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("UNIVERSAL DONE targets=" + targets + " sets=" + total + " badV=" + badV + " badU=" + badU + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }

    static int popcount(long x) { int c = 0; while (x != 0) { x &= x - 1; c++; } return c; }
}
