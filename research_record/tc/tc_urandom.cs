// Random t-complete sets: test the uniform-row-strengthening U-lemma
// (rows k<g and rows t-x with x forbidden in [g,D]) instead of the full kept rows.
// Compile: csc /optimize+ /out:tc_urandom.exe tc_urandom.cs
// Usage: tc_urandom.exe TMAX TSTART TRIALS SEED
using System;
using System.Collections.Generic;
using System.Diagnostics;

class URandom {
    static bool[] sv, allowedArr;
    static int t, W;
    static ulong[] rows, basis, tmp;

    static int topBit(ulong[] r, int off) {
        for (int w = W - 1; w >= 0; w--) {
            ulong v = r[off + w];
            if (v != 0) { int b = 63; while (((v >> b) & 1UL) == 0) b--; return w * 64 + b; }
        }
        return -1;
    }

    static int rankSel(int[] ks, int nk, int n) {
        Array.Clear(basis, 0, n * W);
        int rank = 0;
        for (int z = 0; z < nk; z++) {
            int k = ks[z];
            for (int w = 0; w < W; w++) tmp[w] = rows[k * W + w];
            while (true) {
                int pb = topBit(tmp, 0);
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

    static int rankU(int[] s, int n) {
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
        int[] ks = new int[t + 2]; int nk = 0;
        for (int k = 1; k < g; k++) ks[nk++] = k;
        for (int x = g; x <= D; x++) if (!allowedArr[x]) ks[nk++] = t - x;
        return rankSel(ks, nk, n);
    }

    static Random rng;
    static void Main(string[] args) {
        int tmax = int.Parse(args[0]), tstart = int.Parse(args[1]), trials = int.Parse(args[2]);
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
        for (t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            List<int> B = new List<int>(), C = new List<int>();
            for (int x = 0; x < t; x++) { if (sv[2 * x + 3]) B.Add(x); else if (allowedArr[x]) C.Add(x); }
            int nb = B.Count, nc = C.Count;
            int Wmax = (nb + nc + 63) / 64;
            rows = new ulong[(t + 2) * Wmax];
            basis = new ulong[(nb + nc + 2) * Wmax];
            tmp = new ulong[Wmax];
            int[] s = new int[nb + nc];
            for (int tr = 0; tr < trials; tr++) {
                double p = ps[rng.Next(ps.Length)];
                int n = 0;
                for (int i = 0; i < nb; i++) s[n++] = B[i];
                for (int i = 0; i < nc; i++) if (rng.NextDouble() < p) s[n++] = C[i];
                Array.Sort(s, 0, n);
                W = (n + 63) / 64;
                int r = rankU(s, n);
                tested++;
                if (r != n - 1) {
                    fails++;
                    Console.WriteLine("UFAIL t=" + t + " trial=" + tr + " p=" + p + " n=" + n + " D=" + s[n - 1] + " g=" + (t - s[n - 1]) + " rank=" + r + " n-1=" + (n - 1));
                    Console.Write("S="); for (int i = 0; i < n; i++) Console.Write(s[i] + " "); Console.WriteLine();
                    if (fails >= 5) return;
                }
            }
            Console.WriteLine("t=" + t + " nB=" + nb + " nc=" + nc + " tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("URANDOM DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
