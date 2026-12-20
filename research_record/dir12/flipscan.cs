// flipscan: for even h<=Hmax, for each n in [2h-K,2h] flip the pattern bit a_n
// and test whether some palindromic H of degree h has rank < h/2 at window 2h.
// Also (mode "all") can scan all n in [0,2h].
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading.Tasks;
class FlipScan
{
    static bool[] isp; static byte[] a; static int Hmax; static int K; static bool allmode; static int Nabs;
    static void Sieve(int n){ isp=new bool[n+1]; for(int i=0;i<=n;i++) isp[i]=true; isp[0]=false; if(n>=1) isp[1]=false; for(int i=2;(long)i*i<=n;i++) if(isp[i]) for(int j=i*i;j<=n;j+=i) isp[j]=false; }
    static int Lead(ulong x){ int r=0; if((x>>32)!=0){x>>=32;r+=32;} if((x>>16)!=0){x>>=16;r+=16;} if((x>>8)!=0){x>>=8;r+=8;} if((x>>4)!=0){x>>=4;r+=4;} if((x>>2)!=0){x>>=2;r+=2;} if((x>>1)!=0){x>>=1;r+=1;} return r; }
    static int RankAt(int h, ulong H, byte[] pat, int N, int p, ulong[][] bas, int m)
    {
        int nv=m+1;
        byte[] a0=new byte[N+1];
        ulong[] basis=new ulong[nv]; int rk=0;
        int start=0;
        if(p>=0){ // rows < p unchanged: copy snapshot after p-1
            if(p>0){ Array.Copy(bas[p-1],basis,nv); rk=0; for(int i=0;i<nv;i++) if(basis[i]!=0) rk++; }
        }
        // compute a0 for n>=start (for p>=0, n<p already computed in base, but we just recompute from 0; cheap)
        for(int n=0;n<=N;n++){
            int s=pat[n]; int up=Math.Min(h,n);
            for(int i=1;i<=up;i++) if(((H>>i)&1UL)!=0) s^=a0[n-i];
            a0[n]=(byte)s;
            if(n<start) continue;
            if(pat[n]==0){
                ulong x=0; int up2=Math.Min(n,h);
                for(int j=0;j<=up2;j++) if(a0[n-j]!=0){ int vi=j<=h-j?j:h-j; x^=1UL<<vi; }
                while(x!=0){ int q=Lead(x); if(basis[q]!=0) x^=basis[q]; else {basis[q]=x;rk++;break;} }
            }
        }
        return rk;
    }
    static void Main(string[] args)
    {
        Hmax=args.Length>0?int.Parse(args[0]):28;
        K=args.Length>1?int.Parse(args[1]):12;
        allmode=args.Length>2 && args[2]=="all";
        Nabs=2*Hmax+20;
        Sieve(2*Nabs+10);
        a=new byte[Nabs+1];
        for(int n=0;n<=Nabs;n++) a[n]=(byte)(isp[2*n+3]?1:0);
        var sw=Stopwatch.StartNew();
        for(int h=2;h<=Hmax;h+=2)
        {
            int N=2*h; int m=h/2; int nv=m+1;
            long total=1L<<m;
            // crit[p] = (count bad, example H)
            var crit=new long[N+1]; var critEx=new ulong[N+1];
            int basebad=0; ulong baseex=0; ulong argmax=0; int maxneed=-1;
            int Kuse= allmode? N : Math.Min(K,N);
            object lk=new object();
            Parallel.For(0L,total,new ParallelOptions{MaxDegreeOfParallelism=12},mask=>{
                ulong H=1UL|(1UL<<h);
                for(int i=1;i<=m;i++) if(((mask>>(i-1))&1L)!=0){H|=1UL<<i;H|=1UL<<(h-i);}
                byte[] a0=new byte[N+1];
                // base rows and basis snapshots
                ulong[][] snap=new ulong[N+1][];
                ulong[] basis=new ulong[nv]; int rk=0;
                for(int n=0;n<=N;n++){
                    int s=a[n]; int up=Math.Min(h,n);
                    for(int i=1;i<=up;i++) if(((H>>i)&1UL)!=0) s^=a0[n-i];
                    a0[n]=(byte)s;
                    if(a[n]==0){ ulong x=0; int up2=Math.Min(n,h);
                        for(int j=0;j<=up2;j++) if(a0[n-j]!=0){int vi=j<=h-j?j:h-j; x^=1UL<<vi;}
                        while(x!=0){int q=Lead(x); if(basis[q]!=0) x^=basis[q]; else {basis[q]=x;rk++;break;}}
                    }
                    if(n>=N-Kuse-1){ snap[n]=(ulong[])basis.Clone(); }
                }
                lock(lk){ if(rk<m){basebad++; if(baseex==0)baseex=H;} }
                for(int p=Math.Max(0,N-Kuse);p<=N;p++){
                    byte[] b=(byte[])a.Clone(); b[p]^=1;
                    // rows < p unchanged. Recompute with pattern b.
                    byte[] a0b=new byte[N+1];
                    ulong[] bas=new ulong[nv]; int rkb=0;
                    if(p>0){ Array.Copy(snap[p-1],bas,nv); for(int i=0;i<nv;i++) if(bas[i]!=0)rkb++; }
                    for(int n=0;n<=N;n++){
                        int s=b[n]; int up=Math.Min(h,n);
                        for(int i=1;i<=up;i++) if(((H>>i)&1UL)!=0) s^=a0b[n-i];
                        a0b[n]=(byte)s;
                        if(n<p) continue;
                        if(b[n]==0){ ulong x=0; int up2=Math.Min(n,h);
                            for(int j=0;j<=up2;j++) if(a0b[n-j]!=0){int vi=j<=h-j?j:h-j; x^=1UL<<vi;}
                            while(x!=0){int q=Lead(x); if(bas[q]!=0) x^=bas[q]; else {bas[q]=x;rkb++;break;}}
                        }
                    }
                    if(rkb<m){ lock(lk){ crit[p]++; if(critEx[p]==0)critEx[p]=H; } }
                }
            });
            var cs=new List<string>();
            for(int p=Math.Max(0,N-Kuse);p<=N;p++) if(crit[p]>0) cs.Add(p+"(a="+a[p]+",cnt="+crit[p]+",ex="+critEx[p].ToString("x")+")");
            Console.WriteLine("h="+h+" basebad="+basebad+(basebad>0?" ex="+baseex.ToString("x"):"")+" crit=["+string.Join(", ",cs.ToArray())+"] elapsed="+sw.Elapsed.TotalSeconds.ToString("F1"));
            Console.Out.Flush();
        }
    }
}
