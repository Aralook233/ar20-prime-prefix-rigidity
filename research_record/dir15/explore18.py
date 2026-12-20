import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def Vbad(S):
    D=S[-1]; n=len(S); rows=rows_of_S(S,D); Sset=set(S); bad=[]
    for t in range(D+1,2*D+1):
        keep=[k for k in range(1,D+1) if (t-k) not in Sset]
        if rank_rows([rows[k-1] for k in keep])!=n-1: bad.append(t)
    return bad

allowed=S_of_m(21)  # first 20 exponents
m0=12
core=S_of_m(m0)
print('core',core)
tail=[x for x in allowed if x>core[-1]]
print('tail',tail)
bad=0; good=0; cnt=0
for mask in range(1<<len(tail)):
    S=core+[tail[i] for i in range(len(tail)) if (mask>>i)&1]
    cnt+=1
    if Vbad(S): continue
    good+=1; D=S[-1]
    for t0 in allowed:
        if t0<=D: continue
        S2=S+[t0]
        if Vbad(S2):
            bad+=1
            if bad<=15: print('Vcounterexample: S=',S,'t0=',t0,'Vbad(S2)=',Vbad(S2)[:6])
            break
print('subsets containing core',cnt,'V-good',good,'V-nonpreserved',bad,flush=True)
