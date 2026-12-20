import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, admissible_t, rank_sub, QS, RQ

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def Res(D,t):
    return [k for k in range(1,D+1) if any((k-(t-RQ[q]))%q==0 for q in QS)]
def adm(t): return all(not (t>RQ[q] and (t-RQ[q])%q==0) for q in QS)

if __name__=='__main__':
    DMAX=int(os.environ.get('DMAX','130'))
    res=[a for a in range(1155) if adm(a)]
    t0=time.time(); checks=0; fails_near=0; fails_far=0; first=None
    for D in range(56,DMAX+1):
        if not allowed(D): continue
        base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
        rough=[r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
        if D in base: free=[r for r in rough if r<D]; need=[]
        else: free=[r for r in rough if r<D]; need=[D]
        for mask in range(1<<len(free)):
            S=sorted(set(base)|set(need)|{free[i] for i in range(len(free)) if (mask>>i)&1})
            n=len(S); rows=rows_all(S,D)
            for a in res:
                # smallest t>D with t=a mod 1155; t=D+g, 1<=g<=D means t<=2D
                # find min t>D congruent a
                tmin=a
                if tmin<=D:
                    tmin += ((D-a)//1155+1)*1155
                checks+=1
                r=rank_sub(rows,Res(D,a))
                if r!=n-1:
                    if tmin<=2*D:
                        fails_near+=1
                        print('NEARFAIL D',D,'a',a,'tmin',tmin,'g',tmin-D,'n',n,'r',r,'S',S,flush=True)
                        if first is None: first=(D,a)
                    else:
                        fails_far+=1
            if fails_near: break
        if fails_near: break
        print('D',D,'done checks',checks,'nearfail',fails_near,'farfail',fails_far,'time',round(time.time()-t0,1),flush=True)
    print('DONE checks',checks,'nearfail',fails_near,'farfail',fails_far,'time',time.time()-t0)
