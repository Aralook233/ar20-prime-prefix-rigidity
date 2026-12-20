// Deletion search inside a base t-complete set: test all deletion subsets of the
// optional (composite-Allowed) points of size 1..kmax, at fixed target t.
// Compile: csc /optimize+ /out:tc_delsearch.exe tc_delsearch.cs
// Usage: tc_delsearch.exe basefile optfile kmax [limit]
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;

class DelSearch {
    static int[] baseS; static int[] opt; static int t; static int D;
    static int W;                     // fixed number of 64-bit words for max n
    static bool[] inS;
    static ulong[] rows, basis;
    static int fails = 0;
    static long tested = 0;
    static int[] delvals = new int[8];
    static int deln = 0;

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

    static int rankOf(int[] s, int n) {
        D = s[n - 1];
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
            if (v >= 0 && v <= t && inS[v]) continue; // t-k in S: row omitted
            int roff = k * W;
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
        return rank;
    }

    static int[] swork;
    static void testDel() {
        int n = baseS.Length - deln;
        for (int i = 0; i < deln; i++) inS[delvals[i]] = false;
        int p = 0;
        foreach (int x in baseS) if (inS[x]) swork[p++] = x;
        int r = rankOf(swork, n);
        tested++;
        if (r != n - 1) {
            fails++;
            Console.WriteLine("FAIL n=" + n + " D=" + D + " rank=" + r + " n-1=" + (n - 1));
            Console.Write("deleted="); for (int i = 0; i < deln; i++) Console.Write(delvals[i] + " "); Console.WriteLine();
            Console.Write("S="); for (int i = 0; i < n; i++) Console.Write(swork[i] + " "); Console.WriteLine();
            if (fails >= 5) Environment.Exit(0);
        }
        for (int i = 0; i < deln; i++) inS[delvals[i]] = true;
    }

    static int kmaxCur;
    static void rec(int start, int depth) {
        if (depth == kmaxCur) { testDel(); return; }
        for (int i = start; i <= opt.Length - (kmaxCur - depth); i++) {
            delvals[depth] = opt[i];
            rec(i + 1, depth + 1);
        }
    }

    static void Main(string[] args) {
        string basefile = args[0], optfile = args[1];
        int kmax = int.Parse(args[2]);
        long limit = args.Length > 3 ? long.Parse(args[3]) : long.MaxValue;
        string[] lines = File.ReadAllLines(basefile);
        t = int.Parse(lines[0]);
        baseS = Array.ConvertAll(lines[1].Split(new char[]{' '}, StringSplitOptions.RemoveEmptyEntries), int.Parse);
        opt = File.Exists(optfile) ? Array.ConvertAll(File.ReadAllText(optfile).Split(new char[]{' ','\n','\r'}, StringSplitOptions.RemoveEmptyEntries), int.Parse) : new int[0];
        inS = new bool[t + 1];
        foreach (int x in baseS) inS[x] = true;
        int maxn = baseS.Length;
        W = (maxn + 63) / 64;
        rows = new ulong[(t + 2) * W];
        basis = new ulong[(maxn + 2) * W];
        swork = new int[maxn];
        Stopwatch sw = Stopwatch.StartNew();
        int r0 = rankOf(baseS, baseS.Length);
        Console.WriteLine("base n=" + baseS.Length + " D=" + baseS[baseS.Length - 1] + " opt=" + opt.Length + " kmax=" + kmax + " rank=" + r0 + " n-1=" + (baseS.Length - 1) + " time=" + sw.Elapsed.TotalSeconds.ToString("F2"));
        for (int k = 1; k <= kmax; k++) {
            kmaxCur = k;
            rec(0, 0);
            Console.WriteLine("size " + k + " done tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        }
        Console.WriteLine("ALL DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
