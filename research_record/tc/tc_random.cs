// Random t-complete set tester (all optional positions < t, including the top
// window above max B_t, are eligible).
// Compile: csc /optimize+ /out:tc_random.exe tc_random.cs
// Usage: tc_random.exe TMAX TSTART TRIALS SEED
using System;
using System.Collections.Generic;
using System.Diagnostics;

class RandomTC {
    static bool[] sv, allowedArr;
    static int t, W;
    static ulong[] rows, basis;

    static int rankSet(int[] s, int n, bool[] inS) {
        W = (n + 63) / 64;
        int D = s[n - 1];
        Array.Clear(rows, 0, (D + 1) * W);
        for (int i = 0; i < n; i++) {
            int si = s[i]; int wi = i / 64, shi = i % 64;
            for (int j = i + 1; j < n; j++) {
                int d = s[j] - si; int off = d * W;
                try {
                    rows[off + wi] ^= 1UL << shi;
                    rows[off + j / 64] ^= 1UL << (j % 64);
                } catch (Exception ee) {
                    throw new Exception("DBG n=" + n + " W=" + W + " D=" + D + " len=" + rows.Length + " d=" + d + " i=" + i + " j=" + j + " si=" + si + " sj=" + s[j] + " off=" + off + " wi=" + wi + " : " + ee.Message);
                }
            }
        }
        Array.Clear(basis, 0, n * W);
        int rank = 0;
        for (int k = 1; k <= D; k++) {
            int v = t - k;
            if (v >= 0 && inS[v]) continue;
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

    static Random rng;
    static void Main(string[] args) {
        int tmax = int.Parse(args[0]);
        int tstart = int.Parse(args[1]);
        int trials = int.Parse(args[2]);
        rng = new Random(int.Parse(args[3]));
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
        double[] ps = new double[] { 0.0, 0.01, 0.03, 0.07, 0.15, 0.3, 0.5, 0.7, 0.85, 0.95, 0.99, 1.0 };
        Stopwatch sw = Stopwatch.StartNew();
        long fails = 0, tested = 0;
        try {
        for (t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            List<int> B = new List<int>(), C = new List<int>();
            for (int x = 0; x < t; x++) { if (sv[2 * x + 3]) B.Add(x); else if (allowedArr[x]) C.Add(x); }
            int nb = B.Count, nc = C.Count;
            W = (nb + nc + 63) / 64;
            rows = new ulong[(t + 2) * W];
            basis = new ulong[(nb + nc + 2) * W];
            bool[] inS = new bool[t + 1];
            int[] s = new int[nb + nc];
            for (int tr = 0; tr < trials; tr++) {
                double p = ps[rng.Next(ps.Length)];
                int n = 0;
                for (int i = 0; i < nb; i++) { s[n++] = B[i]; inS[B[i]] = true; }
                for (int i = 0; i < nc; i++) if (rng.NextDouble() < p) { s[n++] = C[i]; inS[C[i]] = true; }
                Array.Sort(s, 0, n);
                int r = rankSet(s, n, inS);
                tested++;
                if (r != n - 1) {
                    fails++;
                    Console.WriteLine("FAIL t=" + t + " trial=" + tr + " p=" + p + " n=" + n + " D=" + s[n - 1] + " rank=" + r + " n-1=" + (n - 1));
                    Console.Write("S="); for (int i = 0; i < n; i++) Console.Write(s[i] + " "); Console.WriteLine();
                    if (fails >= 5) return;
                }
                for (int i = 0; i < n; i++) inS[s[i]] = false;
            }
            Console.WriteLine("t=" + t + " nB=" + nb + " nc=" + nc + " tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("RANDOM DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        } catch (Exception ex) { Console.WriteLine("EX " + ex.GetType().Name + ": " + ex.Message + " STACK " + ex.StackTrace); }
    }
}
