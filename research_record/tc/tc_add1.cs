// Test all t-complete sets S = B_t union {x} (one optional composite-Allowed x)
// for every true prime-exponent target t in [TSTART,TMAX].
// Compile: csc /optimize+ /out:tc_add1.exe tc_add1.cs
// Usage: tc_add1.exe TMAX [TSTART]
using System;
using System.Collections.Generic;
using System.Diagnostics;

class AddOne {
    static bool[] sv;
    static bool[] allowedArr;
    static int t;
    static int W;
    static ulong[] rows, basis;

    static int rankSet(int[] s, int n, bool[] inS) {
        int D = s[n - 1];
        Array.Clear(rows, 0, (D + 1) * W);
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
        long fails = 0, tested = 0, targets = 0;
        for (t = tstart; t <= tmax; t++) {
            if (!sv[2 * t + 3]) continue;
            targets++;
            List<int> B = new List<int>();
            List<int> C = new List<int>();
            for (int x = 0; x < t; x++) { if (sv[2 * x + 3]) B.Add(x); else if (allowedArr[x]) C.Add(x); }
            int nb = B.Count, nc = C.Count;
            int maxn = nb + 1;
            W = (maxn + 63) / 64;
            rows = new ulong[(t + 2) * W];
            basis = new ulong[(maxn + 2) * W];
            bool[] inS = new bool[t + 1];
            int[] s = new int[nb + 1];
            // baseline B
            for (int i = 0; i < nb; i++) { s[i] = B[i]; inS[B[i]] = true; }
            int r0 = rankSet(s, nb, inS);
            if (r0 != nb - 1) { fails++; Console.WriteLine("FAIL BASE t=" + t + " rank=" + r0 + " n-1=" + (nb - 1)); }
            for (int ci = 0; ci < nc; ci++) {
                int x = C[ci];
                // insert x into sorted s
                int pos = 0; while (pos < nb && B[pos] < x) pos++;
                for (int i = nb; i > pos; i--) s[i] = s[i - 1];
                s[pos] = x; inS[x] = true;
                int r = rankSet(s, nb + 1, inS);
                tested++;
                if (r != nb) {
                    fails++;
                    Console.WriteLine("FAIL ADD t=" + t + " x=" + x + " n=" + (nb + 1) + " rank=" + r + " n-1=" + nb);
                    if (fails >= 10) return;
                }
                inS[x] = false;
                for (int i = pos; i < nb; i++) s[i] = s[i + 1];
                s[nb] = 0;
            }
            Console.WriteLine("t=" + t + " nB=" + nb + " nc=" + nc + " tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("ADD1 DONE targets=" + targets + " tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
