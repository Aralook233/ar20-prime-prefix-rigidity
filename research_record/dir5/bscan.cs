// Boundary scan: for every palindromic H deg h <= Hmax, N=2h-1,
// list H whose kernel has dim > 1, and for each extra G classify primitive, val, first violation.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading.Tasks;
class BScan
{
    static bool[] isp;
    static byte[] a;
    static int Hmax, FMAX;
    static void Sieve(int n)
    {
        isp = new bool[n + 1];
        for (int i = 2; i <= n; i++) isp[i] = true;
        for (int i = 2; (long)i * i <= n; i++)
            if (isp[i]) for (int j = i * i; j <= n; j += i) isp[j] = false;
    }
    static int Lead(ulong x)
    {
        int r = 0;
        if ((x >> 32) != 0) { x >>= 32; r += 32; }
        if ((x >> 16) != 0) { x >>= 16; r += 16; }
        if ((x >> 8) != 0) { x >>= 8; r += 8; }
        if ((x >> 4) != 0) { x >>= 4; r += 4; }
        if ((x >> 2) != 0) { x >>= 2; r += 2; }
        if ((x >> 1) != 0) { x >>= 1; r += 1; }
        return r;
    }
    static int Val(ulong x) {
        int r=0; while((x&1UL)==0){x>>=1;r++;} return r;
    }
    static bool Par(ulong x){ x^=x>>32; x^=x>>16; x^=x>>8; x^=x>>4; x^=x>>2; x^=x>>1; return (x&1UL)!=0; }
    static ulong PolyMod(ulong x, ulong y){ int dy=Lead(y); while(x!=0 && Lead(x)>=dy) x^=y<<(Lead(x)-dy); return x; }
    static ulong PolyGcd(ulong x, ulong y){ while(y!=0){ ulong r=PolyMod(x,y); x=y; y=r; } return x; }
    static void Main(string[] args)
    {
        Hmax = args.Length>0 ? int.Parse(args[0]) : 52;
        FMAX = 8*Hmax + 80;
        Sieve(2*FMAX + 10);
        a = new byte[FMAX + 1];
        for (int n = 0; n <= FMAX; n++) a[n] = (byte)(isp[2*n+3] ? 1 : 0);
        var sw = Stopwatch.StartNew();
        int totalPrim=0;
        for (int h = 2; h <= Hmax; h++)
        {
            int N = 2*h - 1;
            int nv = h/2 + 1;
            long total = 1L << (h/2);
            object lockb = new object();
            var rows = new List<ulong[]>();
            var hs = new List<ulong>();
            Parallel.For(0L, total, new ParallelOptions{MaxDegreeOfParallelism=12}, mask => {
                ulong H = 1UL | (1UL << h);
                for (int i = 1; i <= h/2; i++)
                    if (((mask >> (i-1)) & 1L) != 0) { H |= 1UL << i; H |= 1UL << (h-i); }
                byte[] a0 = new byte[N+1];
                for (int n = 0; n <= N; n++) {
                    int s = a[n]; int up = Math.Min(h,n);
                    for (int i = 1; i <= up; i++) if (((H>>i)&1UL)!=0) s ^= a0[n-i];
                    a0[n] = (byte)s;
                }
                ulong[] basis = new ulong[nv];
                int rank = 0;
                for (int n = 0; n <= N; n++) {
                    if (a[n] != 0) continue;
                    ulong x = 0; int up = Math.Min(n,h);
                    for (int j = 0; j <= up; j++) if (a0[n-j] != 0) { int vi = j <= h-j ? j : h-j; x ^= 1UL << vi; }
                    while (x != 0) { int p = Lead(x); if (basis[p]!=0) x ^= basis[p]; else { basis[p]=x; rank++; break; } }
                }
                if (nv - rank > 1) { lock(lockb){ hs.Add(H); rows.Add(basis); } }
            });
            int cntPrim=0;
            foreach (ulong H in hs) { }
            // reconstruct per H (must recompute? basis stored in rows aligned with hs)
            var details = new List<string>();
            for (int idx=0; idx<hs.Count; idx++) {
                ulong H = hs[idx]; ulong[] basis = rows[idx];
                var extra = new List<string>();
                for (int f=0; f<nv; f++) {
                    if (basis[f]!=0) continue;
                    ulong z = 1UL << f;
                    for (int p=0; p<nv; p++) if (basis[p]!=0 && Par(basis[p]&z)) z |= 1UL<<p;
                    ulong G=0;
                    for (int i=0;i<nv;i++) if(((z>>i)&1UL)!=0){ G|=1UL<<i; if(i!=h-i) G|=1UL<<(h-i); }
                    ulong hv=0; for(int i=0;i<nv;i++) if(((H>>i)&1UL)!=0) hv|=1UL<<i;
                    if (z==hv) continue;
                    bool prim = PolyGcd(H,G)==1;
                    int t = Val(G);
                    // first violation
                    byte[] a0 = new byte[FMAX+1];
                    for (int n=0;n<=FMAX;n++){
                        int s=a[n]; int up=Math.Min(h,n);
                        for(int i=1;i<=up;i++) if(((H>>i)&1UL)!=0) s^=a0[n-i];
                        a0[n]=(byte)s;
                    }
                    int F=-1;
                    for(int n=N+1;n<=FMAX;n++){
                        int s=0;
                        for(int j=0;j<=h && j<=n;j++) if(((G>>j)&1UL)!=0) s^=a0[n-j];
                        if(s!=0 && a[n]==0){ F=n; break; }
                    }
                    if (prim) cntPrim++;
                    extra.Add("G="+G.ToString("x")+" prim="+(prim?1:0)+" t="+t+" F="+F);
                }
                if (cntPrim>0 || extra.Count>0)
                    details.Add("H="+H.ToString("x")+" nv="+nv+" rank="+(nv-0)+" extras=["+string.Join("; ",extra.ToArray())+"]");
            }
            totalPrim += cntPrim;
            Console.WriteLine("h="+h+" boundaryBadH="+hs.Count+" primPairs="+cntPrim+" elapsed="+sw.Elapsed.TotalSeconds.ToString("F1"));
            foreach (var d in details) Console.WriteLine("  "+d);
            Console.Out.Flush();
        }
        Console.WriteLine("TOTAL primPairs="+totalPrim);
    }
}
