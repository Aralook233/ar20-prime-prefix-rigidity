// D-template diagnostics for AR20 actual prime-exponent prefixes S_m.
// Compiles with .NET Framework csc.exe (C# 5):  csc /optimize+ /out:dtemplate.exe dtemplate.cs
//
// Outputs (in <outdir>): summary.csv, components_nontriv.csv, singleton_profile.csv,
// templates.csv, rank_check.csv, largest_component.csv, syndrome_examples.txt
//
// Definitions
//   S_m = { (p-3)/2 : p prime, 3 <= p <= p_m },      |S_m| = n = m-1
//   c_d = #{ {x,y} subset S_m : y-x = d }
//   G_uniq: vertices S_m, edge {x,y} iff c_{|x-y|} = 1
//   H_m = G_uniq restricted to edges with d in B_m,
//   B_m = { 1<=k<=D_m : D_{m+1}-k not in S_m }     (the P_m row set)
//   syndrome T_w = { 1<=k<=D_m : <w,d_k> = 1 },  <w,d_k> = parity of crossing pairs at distance k.
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;

class DTemplate
{
    static int[] primes;
    static int[] S;
    static int n;
    static int[] pos;
    static int maxVal;
    static int[] cnt;
    static bool[] isUniq;
    static int[] pairA, pairB;
    static int QMAX = 16;

    static int[] Sieve(int lim)
    {
        bool[] isp = new bool[lim + 1];
        for (int i = 0; i <= lim; i++) isp[i] = true;
        isp[0] = isp[1] = false;
        for (int i = 2; (long)i * i <= lim; i++)
            if (isp[i]) for (long j = (long)i * i; j <= lim; j += i) isp[j] = false;
        List<int> l = new List<int>();
        for (int i = 2; i <= lim; i++) if (isp[i]) l.Add(i);
        return l.ToArray();
    }

    static int Pop(ulong x)
    {
        x = x - ((x >> 1) & 0x5555555555555555UL);
        x = (x & 0x3333333333333333UL) + ((x >> 2) & 0x3333333333333333UL);
        x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FUL;
        return (int)((x * 0x0101010101010101UL) >> 56);
    }

    static int PopArr(ulong[] a, int off, int W)
    {
        int s = 0;
        for (int w = 0; w < W; w++) s += Pop(a[off + w]);
        return s;
    }

    static int PopAnd(ulong[] a, int off, ulong[] b, int W)
    {
        int s = 0;
        for (int w = 0; w < W; w++) s += Pop(a[off + w] & b[w]);
        return s;
    }

    sealed class DSU
    {
        public int[] p, sz;
        public DSU(int n) { p = new int[n]; sz = new int[n]; for (int i = 0; i < n; i++) { p[i] = i; sz[i] = 1; } }
        public int Find(int x) { while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; } return x; }
        public void Union(int a, int b)
        {
            a = Find(a); b = Find(b);
            if (a == b) return;
            if (sz[a] < sz[b]) { int t = a; a = b; b = t; }
            p[b] = a; sz[a] += sz[b];
        }
        public int[] Ids(out int r, out List<int>[] members)
        {
            int[] id = new int[p.Length];
            int[] rootId = new int[p.Length];
            for (int i = 0; i < p.Length; i++) rootId[i] = -1;
            r = 0;
            for (int i = 0; i < p.Length; i++)
            {
                int rt = Find(i);
                if (rootId[rt] < 0) rootId[rt] = r++;
                id[i] = rootId[rt];
            }
            members = new List<int>[r];
            for (int c = 0; c < r; c++) members[c] = new List<int>();
            for (int i = 0; i < p.Length; i++) members[id[i]].Add(i);
            return id;
        }
    }

    static string JoinInts(List<int> a, string sep)
    {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < a.Count; i++) { if (i > 0) sb.Append(sep); sb.Append(a[i]); }
        return sb.ToString();
    }

    static string JoinInts(int[] a, int from, int len, string sep)
    {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < len; i++) { if (i > 0) sb.Append(sep); sb.Append(a[from + i]); }
        return sb.ToString();
    }

    // Gaussian elimination over F2 on r vectors of W words each stored in a (offset c*W).
    // Returns the rank.
    static int F2Rank(ulong[] a, int r, int W)
    {
        int D = W * 64;
        ulong[][] basis = new ulong[D][];
        int rank = 0;
        ulong[] v = new ulong[W];
        for (int c = 0; c < r; c++)
        {
            int off = c * W;
            bool zero = true;
            for (int w = 0; w < W; w++) { v[w] = a[off + w]; if (v[w] != 0) zero = false; }
            if (zero) continue;
            while (true)
            {
                int hiW = W - 1;
                while (hiW >= 0 && v[hiW] == 0) hiW--;
                if (hiW < 0) break;
                ulong top = v[hiW];
                int hb = 63;
                while (((top >> hb) & 1UL) == 0) hb--;
                int p = hiW * 64 + hb;
                if (basis[p] == null) { basis[p] = (ulong[])v.Clone(); rank++; break; }
                ulong[] b = basis[p];
                for (int w = 0; w <= hiW; w++) v[w] ^= b[w];
            }
        }
        return rank;
    }

    // does a component (members = vertex indices) form a full residue-class union mod q?
    static bool IsPeriodic(List<int> mem, int q, int[][] classCount)
    {
        uint mask = 0;
        for (int t = 0; t < mem.Count; t++) mask |= (1u << (S[mem[t]] % q));
        int sum = 0;
        for (int r = 0; r < q; r++) if (((mask >> r) & 1u) != 0) sum += classCount[q][r];
        return sum == mem.Count;
    }

    static void Main(string[] args)
    {
        int MMAX = int.Parse(args[0]);
        string outdir = args[1];
        int RANKMAX = args.Length > 2 ? int.Parse(args[2]) : 500;
        HashSet<int> rankSample = new HashSet<int>();
        if (args.Length > 3 && args[3] != "-")
            foreach (string s in args[3].Split(',')) if (s.Trim().Length > 0) rankSample.Add(int.Parse(s));
        Directory.CreateDirectory(outdir);

        primes = Sieve(200000);
        maxVal = (primes[MMAX] - 3) / 2 + 2;
        S = new int[MMAX + 2];
        pos = new int[maxVal + 1];
        for (int i = 0; i <= maxVal; i++) pos[i] = -1;
        cnt = new int[maxVal + 1];
        isUniq = new bool[maxVal + 1];
        pairA = new int[maxVal + 1];
        pairB = new int[maxVal + 1];
        n = 0;

        StreamWriter fsum = new StreamWriter(Path.Combine(outdir, "summary.csv"));
        StreamWriter fcomp = new StreamWriter(Path.Combine(outdir, "components_nontriv.csv"));
        StreamWriter fsingle = new StreamWriter(Path.Combine(outdir, "singleton_profile.csv"));
        StreamWriter ftempl = new StreamWriter(Path.Combine(outdir, "templates.csv"));
        StreamWriter frank = new StreamWriter(Path.Combine(outdir, "rank_check.csv"));
        StreamWriter flarge = new StreamWriter(Path.Combine(outdir, "largest_component.csv"));
        StreamWriter fex = new StreamWriter(Path.Combine(outdir, "syndrome_examples.txt"));

        fsum.WriteLine("m,n,D,t,nB,uniq,gu_edges_inB,gu_comps,gu_largest,gu_second,gu_largest_frac,gu_nontriv_count,gu_nontriv_vertices,gu_sizes_nontriv,gu_size_hist,gu_isolated,gu_connected,gu_rank_unique,gu_rank_fraction,gu_min_cut_weight,hb_edges,hb_comps,hb_largest,hb_second,hb_largest_frac,hb_isolated,hb_connected,hb_rank_unique,hb_rank_fraction,hb_min_cut_weight,hb_sizes_nontriv,hb_size_hist,mod4_edge_viol_gu,mod4_edge_viol_hb,mod4_const_gu,mod4_const_hb,uniq_all_even,gu_q_div_all,hb_q_div_all");
        fcomp.WriteLine("m,graph,comp_id,size,min,max,span,syndrome_size,syndrome_in_B,syndrome_out_B,cut_pairs,cut_colours,syndrome_even_colours,syndrome_density,in_full_kernel,in_B_kernel,least_period_q,is_initial_segment,is_interval,is_AP,self_reflection_axis,refl2307_overlap,refl2307_closed,eq_mod4,eq_mod4_complement,comp_support");
        fsingle.WriteLine("m,graph,singleton_count,synd_min,synd_mean,synd_max,syndB_min,syndB_mean,syndB_max,cutcol_min,cutcol_mean,cutcol_max,full_kernel_zero_count,in_B_zero_count,least_q_leQ_count,periodic_any_q_count");
        ftempl.WriteLine("m,n,D,mod4_weight,mod4_synd_size,mod4_synd_in_B,mod4_in_full_kernel,mod4_in_B_kernel,mod4_viol_gu_edges,mod4_viol_hb_edges,mod4_const_gu,mod4_const_hb,mod4_min_symdiff_gu,mod4_min_symdiff_hb,w2307_weight,w2307_synd_size,w2307_synd_in_B,w2307_in_full_kernel,w2307_in_B_kernel,w2307_viol_gu_edges,w2307_const_gu,w2307_const_hb,w2307_min_symdiff_gu,w2307_min_symdiff_hb,refl2307_closed_nontriv_gu,refl2307_closed_nontriv_hb,max_refl2307_overlap_frac_gu,max_refl2307_overlap_frac_hb");
        frank.WriteLine("m,n,D,r_gu,rank_gu_syndrome,r_gu_minus_rank,gu_full_rigid,rank_unique_gu,r_hb,rank_hb_B_syndrome,r_hb_minus_rank,hb_Pm_hold,rank_unique_hb,rank_hb_full_syndrome,hb_full_rigid");
        flarge.WriteLine("m,graph,size,comp_id,vertices");

        // m from 2 upward: at the start of iteration m, add element with prime index m-1
        for (int m = 2; m <= MMAX; m++)
        {
            int x = (primes[m - 1] - 3) / 2;
            int newIdx = n;
            for (int i = 0; i < n; i++)
            {
                int d = x - S[i];
                cnt[d]++;
                if (cnt[d] == 1) { isUniq[d] = true; pairA[d] = i; pairB[d] = newIdx; }
                else if (cnt[d] == 2) isUniq[d] = false;
            }
            S[n] = x; pos[x] = n; n++;
            if (m < 9) continue;

            int D = S[n - 1];
            int t = (primes[m] - 3) / 2;
            int W = (D >> 6) + 1;
            // B mask
            ulong[] Bmask = new ulong[W];
            int nB = 0;
            for (int k = 1; k <= D; k++)
            {
                int q = t - k;
                bool excluded = (q >= 0 && q <= maxVal && pos[q] >= 0);
                if (!excluded) { Bmask[k >> 6] |= (1UL << (k & 63)); nB++; }
            }
            // unique differences
            List<int> uniq = new List<int>();
            for (int k = 1; k <= D; k++) if (isUniq[k]) uniq.Add(k);

            DSU du = new DSU(n);
            DSU db = new DSU(n);
            foreach (int d in uniq)
            {
                du.Union(pairA[d], pairB[d]);
                if (((Bmask[d >> 6] >> (d & 63)) & 1UL) != 0) db.Union(pairA[d], pairB[d]);
            }
            int ru, rb;
            List<int>[] memu, memb;
            int[] gidu = du.Ids(out ru, out memu);
            int[] gidb = db.Ids(out rb, out memb);

            int[] csizeU = new int[ru], csizeB = new int[rb];
            for (int i = 0; i < n; i++) { csizeU[gidu[i]]++; csizeB[gidb[i]]++; }
            int[] su = (int[])csizeU.Clone(); Array.Sort(su); Array.Reverse(su);
            int[] sb = (int[])csizeB.Clone(); Array.Sort(sb); Array.Reverse(sb);

            // parity and crossing-presence masks per vertex
            ulong[] parM = new ulong[n * W];
            ulong[] preM = new ulong[n * W];
            for (int i = 0; i < n; i++)
            {
                int wi = i * W;
                int si = S[i];
                for (int j = i + 1; j < n; j++)
                {
                    int k = S[j] - si;
                    ulong bit = 1UL << (k & 63);
                    int w = k >> 6;
                    parM[wi + w] ^= bit; parM[j * W + w] ^= bit;
                    preM[wi + w] |= bit; preM[j * W + w] |= bit;
                }
            }
            ulong[] gsynd = new ulong[ru * W];
            ulong[] gpres = new ulong[ru * W];
            ulong[] bsynd = new ulong[rb * W];
            ulong[] bpres = new ulong[rb * W];
            for (int i = 0; i < n; i++)
            {
                int cu = gidu[i], cb = gidb[i];
                int oi = i * W, ou = cu * W, ob = cb * W;
                for (int w = 0; w < W; w++)
                {
                    gsynd[ou + w] ^= parM[oi + w];
                    gpres[ou + w] |= preM[oi + w];
                    bsynd[ob + w] ^= parM[oi + w];
                    bpres[ob + w] |= preM[oi + w];
                }
            }

            // per-component stats
            int[] gSyndSize = new int[ru], gSyndB = new int[ru], gCutCol = new int[ru];
            int[] bSyndSize = new int[rb], bSyndB = new int[rb], bCutCol = new int[rb];
            for (int c = 0; c < ru; c++)
            {
                gSyndSize[c] = PopArr(gsynd, c * W, W);
                gSyndB[c] = PopAnd(gsynd, c * W, Bmask, W);
                gCutCol[c] = PopArr(gpres, c * W, W);
            }
            for (int c = 0; c < rb; c++)
            {
                bSyndSize[c] = PopArr(bsynd, c * W, W);
                bSyndB[c] = PopAnd(bsynd, c * W, Bmask, W);
                bCutCol[c] = PopArr(bpres, c * W, W);
            }

            // residue class counts for periodic template checks
            int[][] classCount = new int[QMAX + 1][];
            for (int q = 2; q <= QMAX; q++)
            {
                classCount[q] = new int[q];
                for (int i = 0; i < n; i++) classCount[q][S[i] % q]++;
            }
            int[] classMaskAll = new int[QMAX + 1]; // all S residues, to see whether S itself is periodic
            for (int q = 2; q <= QMAX; q++)
            {
                int mask = 0;
                for (int r = 0; r < q; r++) if (classCount[q][r] > 0) mask |= (1 << r);
                classMaskAll[q] = mask;
            }

            // mod4 template (odd exponent = prime == 1 mod 4)
            int mod4W = 0;
            for (int i = 0; i < n; i++) if ((S[i] & 1) == 1) mod4W++;
            ulong[] mod4S = new ulong[W];
            for (int i = 0; i < n; i++) if ((S[i] & 1) == 1) for (int w = 0; w < W; w++) mod4S[w] ^= parM[i * W + w];
            int mod4Synd = PopArr(mod4S, 0, W), mod4SyndB = PopAnd(mod4S, 0, Bmask, W);
            int mod4ViolGu = 0, mod4ViolH = 0;
            foreach (int d in uniq)
            {
                int pa = S[pairA[d]] & 1, pb = S[pairB[d]] & 1;
                if (pa != pb) { mod4ViolGu++; if (((Bmask[d >> 6] >> (d & 63)) & 1UL) != 0) mod4ViolH++; }
            }
            // reflection axis 2307 template
            bool[] in2307 = new bool[n];
            int w2307 = 0;
            for (int i = 0; i < n; i++)
            {
                int b = 2307 - S[i];
                if (b >= 0 && b <= maxVal && pos[b] >= 0) { in2307[i] = true; w2307++; }
            }
            ulong[] r2307S = new ulong[W];
            for (int i = 0; i < n; i++) if (in2307[i]) for (int w = 0; w < W; w++) r2307S[w] ^= parM[i * W + w];
            int r2307Synd = PopArr(r2307S, 0, W), r2307SyndB = PopAnd(r2307S, 0, Bmask, W);
            int r2307ViolGu = 0, r2307ViolH = 0;
            foreach (int d in uniq)
            {
                bool pa = in2307[pairA[d]], pb = in2307[pairB[d]];
                if (pa != pb) { r2307ViolGu++; if (((Bmask[d >> 6] >> (d & 63)) & 1UL) != 0) r2307ViolH++; }
            }

            // min symmetric difference from template set to any component or its complement
            // GU
            int minD4u = int.MaxValue, minD4b = int.MaxValue, minD7u = int.MaxValue, minD7b = int.MaxValue;
            int closed7u = 0, closed7b = 0;
            double maxOv7u = 0, maxOv7b = 0;
            var extraStats = new List<Tuple<string, int, int, int, double>>(); // (graph, comp, reflOverlap, closed, ovfrac)

            // nontrivial GU components
            for (int c = 0; c < ru; c++)
            {
                List<int> mem = memu[c];
                int sz = mem.Count;
                if (sz == 1) continue;
                int oddCnt = 0;
                for (int t2 = 0; t2 < sz; t2++) if ((S[mem[t2]] & 1) == 1) oddCnt++;
                int dM = sz + mod4W - 2 * oddCnt;
                int dMc = sz + (n - mod4W) - 2 * (sz - oddCnt);
                minD4u = Math.Min(minD4u, Math.Min(dM, dMc));
                int refl = 0;
                for (int t2 = 0; t2 < sz; t2++) { int b = 2307 - S[mem[t2]]; if (b >= 0 && b <= maxVal && pos[b] >= 0 && gidu[pos[b]] == c) refl++; }
                maxOv7u = Math.Max(maxOv7u, refl / (double)sz);
                if (refl == sz) closed7u++;
                int inT7 = 0; for (int t2 = 0; t2 < sz; t2++) if (in2307[mem[t2]]) inT7++;
                int d7 = sz + w2307 - 2 * inT7;
                int d7c = sz + (n - w2307) - 2 * (sz - inT7);
                minD7u = Math.Min(minD7u, Math.Min(d7, d7c));
            }
            for (int c = 0; c < rb; c++)
            {
                List<int> mem = memb[c];
                int sz = mem.Count;
                if (sz == 1) continue;
                int oddCnt = 0;
                for (int t2 = 0; t2 < sz; t2++) if ((S[mem[t2]] & 1) == 1) oddCnt++;
                int dM = sz + mod4W - 2 * oddCnt;
                int dMc = sz + (n - mod4W) - 2 * (sz - oddCnt);
                minD4b = Math.Min(minD4b, Math.Min(dM, dMc));
                int refl = 0;
                for (int t2 = 0; t2 < sz; t2++) { int b = 2307 - S[mem[t2]]; if (b >= 0 && b <= maxVal && pos[b] >= 0 && gidb[pos[b]] == c) refl++; }
                maxOv7b = Math.Max(maxOv7b, refl / (double)sz);
                if (refl == sz) closed7b++;
                int inT7 = 0; for (int t2 = 0; t2 < sz; t2++) if (in2307[mem[t2]]) inT7++;
                int d7 = sz + w2307 - 2 * inT7;
                int d7c = sz + (n - w2307) - 2 * (sz - inT7);
                minD7b = Math.Min(minD7b, Math.Min(d7, d7c));
            }

            // write component rows
            for (int c = 0; c < ru; c++)
            {
                List<int> mem = memu[c];
                int sz = mem.Count;
                if (sz == 1) continue;
                bool periodic = false; int leastQ = 0;
                for (int q = 2; q <= QMAX && !periodic; q++) if (IsPeriodic(mem, q, classCount)) { periodic = true; leastQ = q; }
                int c0 = S[mem[0]], c1 = S[mem[sz - 1]];
                bool interval = (c1 - c0 + 1 == sz);
                bool initseg = true; for (int z = 0; z < sz; z++) if (mem[z] != z) { initseg = false; break; }
                bool ap = true; if (sz >= 3) { int g = S[mem[1]] - S[mem[0]]; for (int z = 1; z < sz; z++) if (S[mem[z]] - S[mem[z - 1]] != g) { ap = false; break; } } else ap = true;
                int axis = 0; bool symm = true;
                for (int z = 0; z < sz / 2; z++) if (S[mem[z]] + S[mem[sz - 1 - z]] != c0 + c1) { symm = false; break; }
                if (symm && (sz % 2 == 1) && 2 * S[mem[sz / 2]] != c0 + c1) symm = false;
                if (symm && sz >= 3) axis = c0 + c1;
                int refl = 0;
                for (int t2 = 0; t2 < sz; t2++) { int b = 2307 - S[mem[t2]]; if (b >= 0 && b <= maxVal && pos[b] >= 0 && gidu[pos[b]] == c) refl++; }
                int oddCnt = 0; for (int t2 = 0; t2 < sz; t2++) if ((S[mem[t2]] & 1) == 1) oddCnt++;
                bool eqMod4 = (oddCnt == sz && mod4W == sz);
                bool eqMod4c = (oddCnt == 0 && (n - mod4W) == sz);
                fcomp.WriteLine(string.Join(",", new string[] {
                    m.ToString(), "GU", c.ToString(), sz.ToString(), S[mem[0]].ToString(), S[mem[sz-1]].ToString(), (S[mem[sz-1]]-S[mem[0]]).ToString(),
                    gSyndSize[c].ToString(), gSyndB[c].ToString(), (gSyndSize[c]-gSyndB[c]).ToString(),
                    ((long)sz*(n-sz)).ToString(), gCutCol[c].ToString(), (gCutCol[c]-gSyndSize[c]).ToString(),
                    (gSyndSize[c]/(double)D).ToString("R", System.Globalization.CultureInfo.InvariantCulture),
                    (gSyndSize[c]==0?"1":"0"), (gSyndB[c]==0?"1":"0"), leastQ.ToString(),
                    (initseg?"1":"0"), (interval?"1":"0"), (ap?"1":"0"), axis.ToString(), refl.ToString(), (refl==sz?"1":"0"),
                    (eqMod4?"1":"0"), (eqMod4c?"1":"0"), JoinInts(mem.Select(z => S[z]).ToList(), ";")
                }));
            }
            for (int c = 0; c < rb; c++)
            {
                List<int> mem = memb[c];
                int sz = mem.Count;
                if (sz == 1) continue;
                bool periodic = false; int leastQ = 0;
                for (int q = 2; q <= QMAX && !periodic; q++) if (IsPeriodic(mem, q, classCount)) { periodic = true; leastQ = q; }
                int c0 = S[mem[0]], c1 = S[mem[sz - 1]];
                bool interval = (c1 - c0 + 1 == sz);
                bool initseg = true; for (int z = 0; z < sz; z++) if (mem[z] != z) { initseg = false; break; }
                bool ap = true; if (sz >= 3) { int g = S[mem[1]] - S[mem[0]]; for (int z = 1; z < sz; z++) if (S[mem[z]] - S[mem[z - 1]] != g) { ap = false; break; } } else ap = true;
                int axis = 0; bool symm = true;
                for (int z = 0; z < sz / 2; z++) if (S[mem[z]] + S[mem[sz - 1 - z]] != c0 + c1) { symm = false; break; }
                if (symm && (sz % 2 == 1) && 2 * S[mem[sz / 2]] != c0 + c1) symm = false;
                if (symm && sz >= 3) axis = c0 + c1;
                int refl = 0;
                for (int t2 = 0; t2 < sz; t2++) { int b = 2307 - S[mem[t2]]; if (b >= 0 && b <= maxVal && pos[b] >= 0 && gidb[pos[b]] == c) refl++; }
                int oddCnt = 0; for (int t2 = 0; t2 < sz; t2++) if ((S[mem[t2]] & 1) == 1) oddCnt++;
                bool eqMod4 = (oddCnt == sz && mod4W == sz);
                bool eqMod4c = (oddCnt == 0 && (n - mod4W) == sz);
                fcomp.WriteLine(string.Join(",", new string[] {
                    m.ToString(), "HB", c.ToString(), sz.ToString(), S[mem[0]].ToString(), S[mem[sz-1]].ToString(), (S[mem[sz-1]]-S[mem[0]]).ToString(),
                    bSyndSize[c].ToString(), bSyndB[c].ToString(), (bSyndSize[c]-bSyndB[c]).ToString(),
                    ((long)sz*(n-sz)).ToString(), bCutCol[c].ToString(), (bCutCol[c]-bSyndSize[c]).ToString(),
                    (bSyndSize[c]/(double)D).ToString("R", System.Globalization.CultureInfo.InvariantCulture),
                    (bSyndSize[c]==0?"1":"0"), (bSyndB[c]==0?"1":"0"), leastQ.ToString(),
                    (initseg?"1":"0"), (interval?"1":"0"), (ap?"1":"0"), axis.ToString(), refl.ToString(), (refl==sz?"1":"0"),
                    (eqMod4?"1":"0"), (eqMod4c?"1":"0"), JoinInts(mem.Select(z => S[z]).ToList(), ";")
                }));
            }

            // singleton profiles
            for (int gg = 0; gg < 2; gg++)
            {
                int r = gg == 0 ? ru : rb;
                int[] szs = gg == 0 ? gSyndSize : bSyndSize;
                int[] szsb = gg == 0 ? gSyndB : bSyndB;
                int[] ccs = gg == 0 ? gCutCol : bCutCol;
                int[] cids = gg == 0 ? gidu : gidb;
                List<int>[] mems = gg == 0 ? memu : memb;
                int cntS = 0; long sumS = 0, sumB = 0, sumC = 0; int minS = int.MaxValue, maxS = int.MinValue, minB = int.MaxValue, maxB = int.MinValue, minC = int.MaxValue, maxC = int.MinValue;
                int zeroFull = 0, zeroB = 0, leastQcnt = 0, anyQcnt = 0;
                for (int c = 0; c < r; c++)
                {
                    if (mems[c].Count != 1) continue;
                    cntS++;
                    int sv = szs[c], bv = szsb[c], cv = ccs[c];
                    sumS += sv; sumB += bv; sumC += cv;
                    if (sv < minS) minS = sv; if (sv > maxS) maxS = sv;
                    if (bv < minB) minB = bv; if (bv > maxB) maxB = bv;
                    if (cv < minC) minC = cv; if (cv > maxC) maxC = cv;
                    if (sv == 0) zeroFull++; if (bv == 0) zeroB++;
                    bool anyq = false; int lq = 0;
                    for (int q = 2; q <= QMAX; q++) if (IsPeriodic(mems[c], q, classCount)) { anyq = true; if (lq == 0) lq = q; }
                    if (anyq) anyQcnt++; if (lq != 0) leastQcnt++;
                }
                fsingle.WriteLine(string.Join(",", new string[] {
                    m.ToString(), gg == 0 ? "GU" : "HB", cntS.ToString(),
                    (minS==int.MaxValue?0:minS).ToString(), (cntS>0?(sumS/(double)cntS).ToString("R", System.Globalization.CultureInfo.InvariantCulture):"0"), (maxS==int.MinValue?0:maxS).ToString(),
                    (minB==int.MaxValue?0:minB).ToString(), (cntS>0?(sumB/(double)cntS).ToString("R", System.Globalization.CultureInfo.InvariantCulture):"0"), (maxB==int.MinValue?0:maxB).ToString(),
                    (minC==int.MaxValue?0:minC).ToString(), (cntS>0?(sumC/(double)cntS).ToString("R", System.Globalization.CultureInfo.InvariantCulture):"0"), (maxC==int.MinValue?0:maxC).ToString(),
                    zeroFull.ToString(), zeroB.ToString(), leastQcnt.ToString(), anyQcnt.ToString()
                }));
            }

            // summary counts
            int guSecond = su.Length > 1 ? su[1] : 0;
            int hbSecond = sb.Length > 1 ? sb[1] : 0;
            int guNontrivCount = 0, guNontrivVert = 0, hbNontrivCount = 0, hbNontrivVert = 0;
            for (int c = 0; c < ru; c++) if (csizeU[c] > 1) { guNontrivCount++; guNontrivVert += csizeU[c]; }
            for (int c = 0; c < rb; c++) if (csizeB[c] > 1) { hbNontrivCount++; hbNontrivVert += csizeB[c]; }
            // size histogram
            StringBuilder hu = new StringBuilder();
            {
                var dict = new SortedDictionary<int, int>();
                foreach (int v in csizeU) { if (!dict.ContainsKey(v)) dict[v] = 0; dict[v]++; }
                bool first = true; foreach (var kv in dict) { if (!first) hu.Append("|"); first = false; hu.Append(kv.Key + ":" + kv.Value); }
            }
            StringBuilder hh = new StringBuilder();
            {
                var dict = new SortedDictionary<int, int>();
                foreach (int v in csizeB) { if (!dict.ContainsKey(v)) dict[v] = 0; dict[v]++; }
                bool first = true; foreach (var kv in dict) { if (!first) hh.Append("|"); first = false; hh.Append(kv.Key + ":" + kv.Value); }
            }
            int guIsol = 0, hbIsol = 0;
            for (int c = 0; c < ru; c++) if (csizeU[c] == 1) guIsol++;
            for (int c = 0; c < rb; c++) if (csizeB[c] == 1) hbIsol++;
            int minCutU = 0, minCutB = 0;
            {
                int mn = int.MaxValue; for (int c = 0; c < ru; c++) mn = Math.Min(mn, csizeU[c]);
                minCutU = Math.Min(mn, n - su[0]);
                mn = int.MaxValue; for (int c = 0; c < rb; c++) mn = Math.Min(mn, csizeB[c]);
                minCutB = Math.Min(mn, n - sb[0]);
            }
            string uniqSizesU = string.Join(";", su.Where(v => v > 1).Select(v => v.ToString()).ToArray());
            string uniqSizesB = string.Join(";", sb.Where(v => v > 1).Select(v => v.ToString()).ToArray());
            int guEdgesInB = 0;
            foreach (int d in uniq) if (((Bmask[d >> 6] >> (d & 63)) & 1UL) != 0) guEdgesInB++;
            bool allEven = true; foreach (int d in uniq) if ((d & 1) == 1) { allEven = false; break; }
            List<int> qdivgu = new List<int>(), qdivhb = new List<int>();
            for (int q = 2; q <= QMAX; q++)
            {
                bool okgu = true, okhb = true;
                foreach (int d in uniq)
                {
                    if (d % q != 0) okgu = false;
                    if (okgu == false && okhb == false) break;
                }
                // HB requires the edge d be in B and d%q==0
                foreach (int d in uniq)
                {
                    bool inB = ((Bmask[d >> 6] >> (d & 63)) & 1UL) != 0;
                    if (!inB || d % q != 0) { okhb = false; break; }
                }
                if (okgu) qdivgu.Add(q);
                if (okhb && guEdgesInB > 0) qdivhb.Add(q);
            }
            fsum.WriteLine(string.Join(",", new string[] {
                m.ToString(), n.ToString(), D.ToString(), t.ToString(), nB.ToString(), uniq.Count.ToString(), guEdgesInB.ToString(),
                ru.ToString(), su[0].ToString(), guSecond.ToString(), (su[0]/(double)n).ToString("R", System.Globalization.CultureInfo.InvariantCulture),
                guNontrivCount.ToString(), guNontrivVert.ToString(), uniqSizesU, hu.ToString(), guIsol.ToString(), (ru==1?"1":"0"),
                (n-ru).ToString(), ((n-ru)/(double)(n-1)).ToString("R", System.Globalization.CultureInfo.InvariantCulture), minCutU.ToString(),
                guEdgesInB.ToString(), rb.ToString(), sb[0].ToString(), hbSecond.ToString(), (sb[0]/(double)n).ToString("R", System.Globalization.CultureInfo.InvariantCulture),
                hbIsol.ToString(), (rb==1?"1":"0"), (n-rb).ToString(), ((n-rb)/(double)(n-1)).ToString("R", System.Globalization.CultureInfo.InvariantCulture), minCutB.ToString(), uniqSizesB, hh.ToString(),
                mod4ViolGu.ToString(), mod4ViolH.ToString(), (mod4ViolGu==0?"1":"0"), (mod4ViolH==0?"1":"0"), (allEven?"1":"0"),
                string.Join(";", qdivgu.Select(q => q.ToString()).ToArray()), string.Join(";", qdivhb.Select(q => q.ToString()).ToArray())
            }));

            ftempl.WriteLine(string.Join(",", new string[] {
                m.ToString(), n.ToString(), D.ToString(), mod4W.ToString(), mod4Synd.ToString(), mod4SyndB.ToString(),
                (mod4Synd==0?"1":"0"), (mod4SyndB==0?"1":"0"), mod4ViolGu.ToString(), mod4ViolH.ToString(), (mod4ViolGu==0?"1":"0"), (mod4ViolH==0?"1":"0"),
                (minD4u==int.MaxValue?"":minD4u.ToString()), (minD4b==int.MaxValue?"":minD4b.ToString()),
                w2307.ToString(), r2307Synd.ToString(), r2307SyndB.ToString(), (r2307Synd==0?"1":"0"), (r2307SyndB==0?"1":"0"),
                r2307ViolGu.ToString(), (r2307ViolGu==0?"1":"0"), (r2307ViolH==0?"1":"0"),
                (minD7u==int.MaxValue?"":minD7u.ToString()), (minD7b==int.MaxValue?"":minD7b.ToString()),
                closed7u.ToString(), closed7b.ToString(),
                maxOv7u.ToString("R", System.Globalization.CultureInfo.InvariantCulture), maxOv7b.ToString("R", System.Globalization.CultureInfo.InvariantCulture)
            }));

            // rank checks
            bool doRank = (m <= RANKMAX) || rankSample.Contains(m);
            if (doRank)
            {
                int rankU = F2Rank(gsynd, ru, W);
                // P_m test: rank of the B-restricted component syndromes, s_i & Bmask.
                ulong[] bsyndB = new ulong[rb * W];
                for (int c = 0; c < rb; c++) for (int w = 0; w < W; w++) bsyndB[c * W + w] = bsynd[c * W + w] & Bmask[w];
                int rankB = F2Rank(bsyndB, rb, W);
                // full-row syndrome rank for HB components (equals rb-1 iff full rigidity)
                int rankBfull = F2Rank(bsynd, rb, W);
                frank.WriteLine(string.Join(",", new string[] {
                    m.ToString(), n.ToString(), D.ToString(), ru.ToString(), rankU.ToString(), (ru-rankU).ToString(), (rankU==ru-1?"1":"0"),
                    (n-ru).ToString(), rb.ToString(), rankB.ToString(), (rb-rankB).ToString(), (rankB==rb-1?"1":"0"), (n-rb).ToString(),
                    rankBfull.ToString(), (rankBfull==rb-1?"1":"0")
                }));
            }

            // largest components
            for (int gg = 0; gg < 2; gg++)
            {
                int r = gg == 0 ? ru : rb;
                List<int>[] mems = gg == 0 ? memu : memb;
                int best = 0;
                for (int c = 1; c < r; c++) if (mems[c].Count > mems[best].Count) best = c;
                flarge.WriteLine(string.Join(",", new string[] { m.ToString(), gg == 0 ? "GU" : "HB", mems[best].Count.ToString(), best.ToString(), JoinInts(mems[best].Select(z => S[z]).ToList(), ";") }));
            }

            // syndrome supports for a few representative m (for human/machine inspection)
            if (m == 9 || m == 10 || m == 11 || m == 12 || m == 14 || m == 30 || m == 60 || m == 100 || m == 200 || m == 500 || m == 1000 || m == 2000)
            {
                fex.WriteLine("=== m=" + m + " n=" + n + " D=" + D + " t=" + t + " nB=" + nB + " uniq=[" + string.Join(",", uniq.Select(z => z.ToString()).ToArray()) + "]");
                for (int gg = 0; gg < 2; gg++)
                {
                    int r = gg == 0 ? ru : rb;
                    List<int>[] mems = gg == 0 ? memu : memb;
                    ulong[] syn = gg == 0 ? gsynd : bsynd;
                    int[] szs2 = gg == 0 ? gSyndSize : bSyndSize;
                    fex.WriteLine("-- " + (gg == 0 ? "GU" : "HB") + " components r=" + r + " sizes=[" + string.Join(",", (gg == 0 ? csizeU : csizeB).Select(z => z.ToString()).ToArray()) + "]");
                    int printedSingle = 0;
                    for (int c = 0; c < r; c++)
                    {
                        if (mems[c].Count == 1) { if (printedSingle >= 3) continue; printedSingle++; }
                        List<int> vals = mems[c].Select(z => S[z]).ToList();
                        List<int> Ts = new List<int>();
                        for (int k = 1; k <= D; k++) if (((syn[c * W + (k >> 6)] >> (k & 63)) & 1UL) != 0) Ts.Add(k);
                        int tb = 0; foreach (int k in Ts) if (((Bmask[k >> 6] >> (k & 63)) & 1UL) != 0) tb++;
                        fex.WriteLine("c" + c + " size=" + vals.Count + " support=[" + string.Join(",", vals.Select(z => z.ToString()).ToArray()) + "] syndSize=" + Ts.Count + " syndB=" + tb + " T=[" + string.Join(",", Ts.Select(z => z.ToString()).ToArray()) + "]");
                    }
                }
            }

            if (m % 25 == 0) Console.Error.WriteLine("done m=" + m);
        }
        fsum.Close(); fcomp.Close(); fsingle.Close(); ftempl.Close(); frank.Close(); flarge.Close(); fex.Close();
        Console.WriteLine("finished MMAX=" + MMAX + " RANKMAX=" + RANKMAX);
    }
}
