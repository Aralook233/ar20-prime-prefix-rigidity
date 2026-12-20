// Test U-lemma (forbidden rows + short rows) on the actual prefix B_t
// for every true target t <= TMAX.
// Compile: csc /optimize+ /out:tc_uprefix.exe tc_uprefix.cs
// Usage: tc_uprefix.exe TMAX [TSTART]
using System;
using System.Collections.Generic;
using System.Diagnostics;

class UPrefix {
    static bool[] sv, allowedArr;
    static int t;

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
        long tested = 0, failsU = 0, failsV = 0;
        for (t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            List<int> B = new List<int>();
            for (int x = 0; x < t; x++) if (sv[2 * x + 3]) B.Add(x);
            int n = B.Count; int D = B[n - 1]; int g = t - D;
            int W = (n + 63) / 64;
            ulong[] rows = new ulong[(D + 1) * W];
            for (int i = 0; i < n; i++) {
                int si = B[i]; int wi = i / 64, shi = i % 64;
                for (int j = i + 1; j < n; j++) {
                    int d = B[j] - si; int off = d * W;
                    rows[off + wi] ^= 1UL << shi;
                    rows[off + j / 64] ^= 1UL << (j % 64);
                }
            }
            int[] ksV = new int[D + 2], ksU = new int[D + 2];
            int nv = 0;
            for (int x = g; x <= D; x++) if (!allowedArr[x]) ksV[nv++] = t - x;
            int nu = 0;
            for (int k = 1; k < g; k++) ksU[nu++] = k;
            for (int z = 0; z < nv; z++) ksU[nu++] = ksV[z];
            ulong[] basis = new ulong[(n + 2) * W];
            ulong[] tmp = new ulong[W];
            int rv = rankSel(rows, ksV, nv, n, W, basis, tmp);
            int ru = rankSel(rows, ksU, nu, n, W, basis, tmp);
            tested++;
            if (rv != n - 1) { failsV++; if (failsV <= 10) Console.WriteLine("VFAIL prefix t=" + t + " n=" + n + " D=" + D + " g=" + g + " rV=" + rv + " n-1=" + (n - 1)); }
            if (ru != n - 1) { failsU++; if (failsU <= 10) Console.WriteLine("UFAIL prefix t=" + t + " n=" + n + " D=" + D + " g=" + g + " rU=" + ru + " n-1=" + (n - 1)); }
            if (t % 100 < 6 || failsU > 0) Console.WriteLine("t=" + t + " n=" + n + " D=" + D + " g=" + g + " rV=" + rv + " rU=" + ru + " tested=" + tested + " failsV=" + failsV + " failsU=" + failsU + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("UPREFIX DONE tested=" + tested + " failsV=" + failsV + " failsU=" + failsU + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
