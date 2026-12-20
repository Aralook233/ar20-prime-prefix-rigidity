import sys,time
QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def isp(n):
    if n<2:return False
    d=2
    while d*d<=n:
        if n%d==0:return False
        d+=1
    return True
def allowed(x):
    return all(not (RQ[q]<x and x%q==RQ[q]) for q in QS)
def rank(rows):
    piv={}
    for x in rows:
        while x:
            b=x.bit_length()-1
            if b in piv: x^=piv[b]
            else: piv[b]=x;break
    return len(piv)
def check_N(S,D,stopfirst=False):
    Sm=0
    for p in S: Sm|=1<<p
    n=len(S)
    dk=[0]*(D+1)
    for k in range(1,D+1):
        dk[k]=((Sm>>k)^(Sm<<k))&Sm
    # precompute per-q residue -> list rows
    cls={}
    for q in QS:
        L=[[] for _ in range(q)]
        for k in range(1,D+1):
            L[k%q].append(k)
        cls[q]=L
    bad=[]
    for t in range(D+1,2*D+1):
        if not allowed(t): continue
        ks=set()
        for q in QS: ks.update(cls[q][(t-RQ[q])%q])
        rr=rank([dk[k] for k in ks])
        if rr!=n-1: bad.append((t,n-1-rr))
    return bad
if __name__=='__main__':
    t0=time.time(); DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 120
    nsets=0; bads=[]; totalt=0
    for D in range(55,DMAX+1):
        if not allowed(D): continue
        base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
        rough=[r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
        free=[r for r in rough if r<D]
        need=[D] if D not in base else []
        for mask in range(1<<len(free)):
            sel=need+[free[i] for i in range(len(free)) if (mask>>i)&1]
            S=sorted(set(base)|set(sel))
            if S[-1]!=D: continue
            nsets+=1
            bad=check_N(S,D)
            if bad:
                bads.append((D,len(S),bad[:6],S))
                print('NFAIL',D,len(S),bad[:6],S,flush=True)
        print('D',D,'nsets',nsets,'elapsed',round(time.time()-t0,1),flush=True)
    print('DONE DMAX',DMAX,'nsets',nsets,'failing',len(bads),'time',round(time.time()-t0,1))
    for b in bads: print('NF',b)
