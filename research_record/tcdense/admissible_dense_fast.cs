// Test dense endpoint for every *admissible* t (t mod q != r_q for q=3,5,7,11).
// Adapted from tc/tc_dense.cs; compile with csc /optimize+ /out:admissible_dense.exe admissible_dense.cs
// Usage: admissible_dense.exe TMAX [TSTART]
using System;
using System.Diagnostics;

class AdmissibleDenseFast {
    static bool[] allowedArr;
    static int rankDense(int t, int[] S, int n, out int D) {
        D = S[n - 1];
        int W = (n + 63) / 64;
        ulong[] rows = new ulong[(D + 1) * W];
        for (int i = 0; i < n; i++) {
            int si = S[i], wi = i / 64, shi = i % 64;
            for (int j = i + 1; j < n; j++) {
                int d = S[j] - si, off = d * W;
                rows[off + wi] ^= 1UL << shi;
                rows[off + j / 64] ^= 1UL << (j % 64);
            }
        }
        ulong[] basis = new ulong[(n + 2) * W];
        int rank = 0;
        for (int k = 1; k <= D; k++) {
            if (allowedArr[t - k]) continue;
            int roff = k * W;
            while (true) {
                int pb = -1;
                for (int w = W - 1; w >= 0; w--) {
                    ulong u = rows[roff + w];
                    if (u != 0) { int b = 63; while (((u >> b) & 1UL) == 0) b--; pb = w * 64 + b; break; }
                }
                if (pb < 0) break;
                int boff = pb * W; bool zero = true;
                for (int w = 0; w < W; w++) if (basis[boff + w] != 0) { zero = false; break; }
                if (zero) { for (int w = 0; w < W; w++) basis[boff + w] = rows[roff + w]; rank++; if (rank == n - 1) return rank; break; }
                for (int w = 0; w < W; w++) rows[roff + w] ^= basis[boff + w];
            }
        }
        return rank;
    }
    static void Main(string[] args) {
        int tmax = int.Parse(args[0]);
        int tstart = args.Length > 1 ? int.Parse(args[1]) : 56;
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
            if (!allowedArr[t] && t > 4) continue; // admissible t only
            int[] S = new int[t]; int n = 0;
            for (int x = 0; x < t; x++) if (allowedArr[x]) S[n++] = x;
            int D; int r = rankDense(t, S, n, out D); tested++;
            if (r != n - 1) { fails++; Console.WriteLine("FAIL dense t=" + t + " n=" + n + " D=" + D + " rank=" + r + " n-1=" + (n - 1)); }
            if (t % 100 < 5 || fails > 0) Console.WriteLine("t=" + t + " n=" + n + " D=" + D + " rank=" + r + " tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("ADMISSIBLE DENSE SCAN DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}

