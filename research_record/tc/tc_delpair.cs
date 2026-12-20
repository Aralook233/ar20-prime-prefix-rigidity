// Parallel test of all 2-element deletions from a base t-complete set.
// Compile: csc /optimize+ /out:tc_delpair.exe tc_delpair.cs
// Usage: tc_delpair.exe basefile optfile
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Threading.Tasks;

class DelPair {
    static int[] baseS, opt; static int T; static int D; static int W;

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

    static int rankOf(int[] s, int n, bool[] inSbool, ulong[] rows, ulong[] basis, out int Dloc) {
        Dloc = s[n - 1];
        Array.Clear(rows, 0, (Dloc + 1) * W);
        for (int i = 0; i < n; i++) {
            int si = s[i]; int wi = i / 64, shi = i % 64;
            for (int j = i + 1; j < n; j++) {
                int d = s[j] - si; int off = d * W;
                rows[off + wi] ^= 1UL << shi;
                rows[off + j / 64] ^= 1UL << (j % 64);
            }
        }
        Array.Clear(basis, 0, n * W);
        int rank = 0;
        for (int k = 1; k <= Dloc; k++) {
            int v = T - k;
            if (v >= 0 && v <= T && inSbool[v]) continue;
            int roff = k * W;
            while (true) {
                int pb = topBit(rows, roff);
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
        string[] lines = File.ReadAllLines(args[0]);
        T = int.Parse(lines[0]);
        baseS = Array.ConvertAll(lines[1].Split(new char[]{' '}, StringSplitOptions.RemoveEmptyEntries), int.Parse);
        opt = Array.ConvertAll(File.ReadAllText(args[1]).Split(new char[]{' ','\n','\r'}, StringSplitOptions.RemoveEmptyEntries), int.Parse);
        D = baseS[baseS.Length - 1];
        W = (baseS.Length + 63) / 64;
        int nc = opt.Length;
        long tested = 0; int fails = 0;
        object gate = new object();
        Stopwatch sw = Stopwatch.StartNew();
        Parallel.For(0, nc, i => {
            bool[] inS = new bool[T + 1];
            ulong[] rows = new ulong[(T + 2) * W];
            ulong[] basis = new ulong[(baseS.Length + 2) * W];
            int[] s = new int[baseS.Length];
            for (int j = i + 1; j < nc; j++) {
                for (int z = 0; z < baseS.Length; z++) inS[baseS[z]] = true;
                inS[opt[i]] = false; inS[opt[j]] = false;
                int p = 0;
                foreach (int x in baseS) if (inS[x]) s[p++] = x;
                int Dl;
                int r = rankOf(s, p, inS, rows, basis, out Dl);
                inS[opt[i]] = true; inS[opt[j]] = true;
                System.Threading.Interlocked.Increment(ref tested);
                if (r != p - 1) {
                    lock (gate) {
                        fails++;
                        Console.WriteLine("FAIL deleted=" + opt[i] + "," + opt[j] + " n=" + p + " D=" + Dl + " rank=" + r + " n-1=" + (p - 1));
                        Console.Write("S="); for (int z = 0; z < p; z++) Console.Write(s[z] + " "); Console.WriteLine();
                    }
                }
            }
            if (i % 20 == 0) Console.WriteLine("i=" + i + " tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
        });
        Console.WriteLine("PAIR DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
