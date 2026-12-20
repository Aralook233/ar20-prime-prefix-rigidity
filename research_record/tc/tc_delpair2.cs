// Balanced parallel test of all 2-element deletions from a base t-complete set.
// Compile: csc /optimize+ /out:tc_delpair2.exe tc_delpair2.cs
// Usage: tc_delpair2.exe basefile optfile
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Threading.Tasks;

class Worker2 {
    public bool[] inS; public ulong[] rows, basis; public int[] s;
}

class DelPair2 {
    static int[] baseS, opt; static int T, D, W;
    static int[] pi, pj; static long tested = 0; static int fails = 0; static object gate = new object();
    static int counter = 0;

    static int topBit(ulong[] r, int off) {
        for (int w = W - 1; w >= 0; w--) {
            ulong v = r[off + w];
            if (v != 0) { int b = 63; while (((v >> b) & 1UL) == 0) b--; return w * 64 + b; }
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
        int np = nc * (nc - 1) / 2;
        pi = new int[np]; pj = new int[np]; int zz = 0;
        for (int i = 0; i < nc; i++) for (int j = i + 1; j < nc; j++) { pi[zz] = i; pj[zz] = j; zz++; }
        Stopwatch sw = Stopwatch.StartNew();
        Parallel.For(0, np, () => new Worker2 {
                inS = new bool[T + 1],
                rows = new ulong[(T + 2) * W],
                basis = new ulong[(baseS.Length + 2) * W],
                s = new int[baseS.Length]
            },
            (z, state, w) => {
                int i = pi[z], j = pj[z];
                for (int k = 0; k < baseS.Length; k++) w.inS[baseS[k]] = true;
                w.inS[opt[i]] = false; w.inS[opt[j]] = false;
                int p = 0;
                for (int k = 0; k < baseS.Length; k++) if (w.inS[baseS[k]]) w.s[p++] = baseS[k];
                int Dl;
                int r = rankOf(w.s, p, w.inS, w.rows, w.basis, out Dl);
                w.inS[opt[i]] = true; w.inS[opt[j]] = true;
                System.Threading.Interlocked.Increment(ref tested);
                if (r != p - 1) {
                    lock (gate) {
                        fails++;
                        Console.WriteLine("FAIL deleted=" + opt[i] + "," + opt[j] + " n=" + p + " D=" + Dl + " rank=" + r + " n-1=" + (p - 1));
                        Console.Write("S="); for (int q = 0; q < p; q++) Console.Write(w.s[q] + " "); Console.WriteLine();
                    }
                }
                int c = System.Threading.Interlocked.Increment(ref counter);
                if (c % 2000 == 0) Console.WriteLine("tested=" + tested + " fails=" + fails + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
                return w;
            },
            w => { });
        Console.WriteLine("PAIR2 DONE tested=" + tested + " fails=" + fails + " time=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
