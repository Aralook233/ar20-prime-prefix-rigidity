// W(H) scan: for every palindromic H deg h <= Hmax, compute the minimal N such that
// kernel (symmetric G) of the composite-position equations is exactly span{H}.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading.Tasks;
class WScan
{
    static bool[] isp; static byte[] a; static int Hmax;
    static void Sieve(int n){ isp=new bool[n+1]; for(int i=2;i<=n;i++) isp[i]=true; for(int i=2;(long)i*i<=n;i++) if(isp[i]) for(int j=i*i;j<=n;j+=i) isp[j]=false; }
    static int Lead(ulong x){ int r=0; if((x>>32)!=0){x>>=32;r+=32;} if((x>>16)!=0){x>>=16;r+=16;} if((x>>8)!=0){x>>=8;r+=8;} if((x>>4)!=0){x>>=4;r+=4;} if((x>>2)!=0){x>>=2;r+=2;} if((x>>1)!=0){x>>=1;r+=1;} return r; }
    static void Main(string[] args)
    {
        Hmax=args.Length>0?int.Parse(args[0]):52;
        int Nabs=130;
        Sieve(2*Nabs+10);
        a=new byte[Nabs+1];
        for(int n=0;n<=Nabs;n++) a[n]=(byte)(isp[2*n+3]?1:0);
        var sw=Stopwatch.StartNew();
        for(int h=2;h<=Hmax;h++)
        {
            int Nmax=Math.Max(2*h, h<=18? Nabs : 2*h);
            // for h<=18 scan a little beyond; h>=19 just to 2h
            int nv=h/2+1;
            long total=1L<<(h/2);
            var hist=new long[Nmax+2];
            object lockb=new object();
            int maxneed=-1; ulong argmax=0; int never=0;
            Parallel.For(0L,total,new ParallelOptions{MaxDegreeOfParallelism=12},mask=>{
                ulong H=1UL|(1UL<<h);
                for(int i=1;i<=h/2;i++) if(((mask>>(i-1))&1L)!=0){H|=1UL<<i;H|=1UL<<(h-i);}
                byte[] a0=new byte[Nmax+1];
                for(int n=0;n<=Nmax;n++){ int s=a[n]; int up=Math.Min(h,n); for(int i=1;i<=up;i++) if(((H>>i)&1UL)!=0) s^=a0[n-i]; a0[n]=(byte)s; }
                ulong[] basis=new ulong[nv]; int rank=0; int need=-1;
                for(int n=0;n<=Nmax;n++){
                    if(a[n]==0){ ulong x=0; int up=Math.Min(n,h); for(int j=0;j<=up;j++) if(a0[n-j]!=0){int vi=j<=h-j?j:h-j; x^=1UL<<vi;} while(x!=0){int p=Lead(x); if(basis[p]!=0) x^=basis[p]; else {basis[p]=x;rank++;break;}} }
                    if(need<0 && rank==nv-1) { need=n; }
                }
                lock(lockb){ if(need<0){never++;} else { hist[need]++; if(need>maxneed){maxneed=need;argmax=H;} } }
            });
            Console.Write("h="+h+" total="+total+" never="+never+" maxneed="+maxneed+" argmax="+argmax.ToString("x")+" hist=");
            for(int n=0;n<=Nmax;n++) if(hist[n]!=0) Console.Write(n+":"+hist[n]+" ");
            Console.WriteLine(" elapsed="+sw.Elapsed.TotalSeconds.ToString("F1"));
            Console.Out.Flush();
        }
    }
}
