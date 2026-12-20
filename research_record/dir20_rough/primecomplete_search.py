import sys, os, random, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ
from gf2 import prime_list

def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

def allowed(r):
    return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)

def allowed_set(D):
    return [r for r in range(D+1) if allowed(r)]

def prime_exp(D):
    return [r for r in allowed_set(D) if isp(2*r+3)]

def rough_exp(D):
    return [r for r in allowed_set(D) if not isp(2*r+3)]

if __name__=='__main__':
    random.seed(20261219)
    t0=time.time()
    holes=0; total=0; deficits=0; roughfill=0; examples=[]
    # D kept at actual prime exponent (so max S = D even without rough D)
    for D in range(83, 260):
        if not isp(2*D+3): continue
        rough=rough_exp(D)
        base=prime_exp(D)   # all prime exponents <=D; contains S30
        # sample some rough subsets
        for trial in range(12):
            k=random.randint(0,min(len(rough),8))
            sel=set(random.sample(rough,k)) if k else set()
            S=sorted(set(base)|sel)
            Dm=S[-1]; n=len(S); rows=rows_all(S,Dm)
            # sample admissible gaps: all g <=20 and 20 random up to D
            gs=[g for g in range(1,min(Dm,25)+1) if admissible_t(Dm+g)]
            gs+=random.sample(range(1,Dm+1), min(10,Dm))
            for g in gs:
                t=Dm+g
                if not admissible_t(t): continue
                total+=1
                F=Fstar_set(Dm,t,g)
                rF=rank_sub(rows,F)
                if rF!=n-1:
                    deficits+=1
                    B=B_set(S,Dm,t,g); rB=rank_sub(rows,B)
                    RF=[k for k in set(B)-set(F) if not isp(2*(t-k)+3)]
                    rr=rank_sub(rows,F+RF) if RF else rF
                    if rr==n-1: roughfill+=1
                    if len(examples)<20:
                        examples.append((Dm,t,g,n,rF,rB,rr,len(RF),S[:],sorted(set(B)-set(F))))
                    print('DEFICIT',Dm,t,g,n,rF,rB,'rankF+rough',rr,'#rough',len(RF),'time',round(time.time()-t0,1), flush=True)
    print('DONE total',total,'deficits',deficits,'roughfill',roughfill,'time',time.time()-t0)
    for e in examples: print('EX',e)
