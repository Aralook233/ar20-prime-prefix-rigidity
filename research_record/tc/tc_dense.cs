// Dense-endpoint scan: test A_t = {x<t: Allowed(x)} at every true prime-exponent target t <= TMAX.
// Compile: csc /optimize+ /out:tc_dense.exe tc_dense.cs
// Usage: tc_dense.exe TMAX [TSTART]
using System;
using System.Collections.Generic;
using System.Diagnostics;

class DenseScan {
    static bool[] sv;
    static bool[] allowedArr;
    static bool allowed(int x) { return allowedArr[x]; }

    static int rankDense(int t, int[] S, int n, out int D, out int nkept) {
        D = S[n - 1];
        int W = (n + 63) / 64;
        ulong[] rows = new ulong[(D + 1) * W];
        for (int i = 0; i < n; i++) {
            int si = S[i];
            int wi = i / 64, shi = i % 64;
            for (int j = i + 1; j < n; j++) {
                int d = S[j] - si;
                int off = d * W;
                rows[off + wi] ^= 1UL << shi;
                rows[off + j / 64] ^= 1UL << (j % 64);
            }
        }
        ulong[] basis = new ulong[(n + 2) * W];
        int rank = 0; nkept = 0;
        for (int k = 1; k <= D; k++) {
            int v = t - k;
            if (allowedArr[v]) continue; // t-k in A_t -> omitted
            nkept++;
            int roff = k * W;
            while (true) {
                int pb = -1;
                for (int w = W - 1; w >= 0; w--) {
                    ulong u = rows[roff + w];
                    if (u != 0) { int b = 63; while (((u >> b) & 1UL) == 0) b--; pb = w * 64 + b; break; }
                }
                if (pb < 0) break;
                int boff = pb * W;
                bool zero = true;
                for (int w = 0; w < W; w++) if (basis[boff + w] != 0) { zero = false; break; }
                if (zero) { for (int w = 0; w < W; w++) basis[boff + w] = rows[roff + w]; rank++; break; }
                for (int w = 0; w < W; w++) rows[roff + w] ^= basis[boff + w];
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
            foreach (int q in new int[] { 3, 5, 7, 11 }) {
                int r = (q - 3) / 2;
                if (x > r && x % q == r) { ok = false; break; }
            }
            allowedArr[x] = ok;
        }
        Stopwatch sw = Stopwatch.StartNew();
        long fails = 0, tested = 0;
        for (int t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            int[] S = new int[t];
            int n = 0;
            for (int x = 0; x < t; x++) if (allowedArr[x]) S[n++] = x;
            int D, nk;
            int r = rankDense(t, S, n, out D, out nk);
            tested++;
            if (r != n - 1) {
                fails++;
                Console.WriteLine("FAIL dense t=" + t + " n=" + n + " D=" + D + " rank=" + r + " n-1=" + (n - 1) + " kept=" + nk);
            }
            if (t % 100 < 6 || fails > 0) Console.WriteLine("t=" + t + " n=" + n + " D=" + D + " rank=" + r + " tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("DENSE SCAN DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
