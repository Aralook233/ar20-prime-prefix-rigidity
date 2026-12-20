// qscan start Hmax Q : check whether equations at composite n whose 2n+3 has a prime factor <= Q suffice
using System; using System.Collections.Generic; using System.Diagnostics; using System.Threading.Tasks;
class QScan {
    static bool[] isp; static int[] spf; static byte[] a; static int Hmax,Q,START;
    static void Sieve(int n){ isp=new bool[n+1]; for(int i=2;i<=n;i++) isp[i]=true; for(int i=2;(long)i*i<=n;i++) if(isp[i]) for(int j=i*i;j<=n;j+=i) isp[j]=false;
        spf=new int[n+1]; for(int i=2;i<=n;i++) if(spf[i]==0) for(int j=i;j<=n;j+=i) if(spf[j]==0) spf[j]=i; }
    static int Lead(ulong x){ int r=0; if((x>>32)!=0){x>>=32;r+=32;} if((x>>16)!=0){x>>=16;r+=16;} if((x>>8)!=0){x>>=8;r+=8;} if((x>>4)!=0){x>>=4;r+=4;} if((x>>2)!=0){x>>=2;r+=2;} if((x>>1)!=0){x>>=1;r+=1;} return r; }
    static void Main(string[] args){
        START=int.Parse(args[0]); Hmax=int.Parse(args[1]); Q=int.Parse(args[2]);
        int Nmax=2*Hmax; Sieve(2*Nmax+10);
        a=new byte[Nmax+1]; for(int n=0;n<=Nmax;n++) a[n]=(byte)(isp[2*n+3]?1:0);
        var sw=Stopwatch.StartNew();
        for(int h=START;h<=Hmax;h++){
            int N=2*h; int nv=h/2+1; long total=1L<<(h/2); int bad=0; object lockb=new object(); var badlist=new List<ulong>();
            Parallel.For(0L,total,new ParallelOptions{MaxDegreeOfParallelism=12},mask=>{
                ulong H=1UL|(1UL<<h); for(int i=1;i<=h/2;i++) if(((mask>>(i-1))&1L)!=0){H|=1UL<<i;H|=1UL<<(h-i);}
                byte[] a0=new byte[N+1];
                for(int n=0;n<=N;n++){int s=a[n];int up=Math.Min(h,n);for(int i=1;i<=up;i++) if(((H>>i)&1UL)!=0) s^=a0[n-i]; a0[n]=(byte)s;}
                ulong[] basis=new ulong[nv]; int rank=0;
                for(int n=0;n<=N;n++){
                    if(a[n]!=0) continue;
                    if(spf[2*n+3]>Q) continue;
                    ulong x=0; int up=Math.Min(n,h);
                    for(int j=0;j<=up;j++) if(a0[n-j]!=0){int vi=j<=h-j?j:h-j; x^=1UL<<vi;}
                    while(x!=0){int p=Lead(x); if(basis[p]!=0) x^=basis[p]; else {basis[p]=x;rank++;break;}} if(rank==nv-1) break; }
                if(nv-rank!=1){lock(lockb){bad++;badlist.Add(H);}}
            });
            Console.WriteLine("h="+h+" Q="+Q+" bad="+bad+" elapsed="+sw.Elapsed.TotalSeconds.ToString("F1"));
            foreach(var H in badlist) Console.WriteLine("  BAD H="+H.ToString("x"));
            Console.Out.Flush();
        }
    }
}


