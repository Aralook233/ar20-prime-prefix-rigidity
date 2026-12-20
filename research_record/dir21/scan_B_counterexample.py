"""Check C_PC (B-row spanning for all admissible t) on the D=2309 quasi-reflection set."""
import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, admissible_t
from sym_construction import build

D=2309; S,base=build(D); Sset=set(S); n=len(S); rows=rows_all(S,D); target=n-1
print('n',n,'D',D,flush=True)
# sample t from bad a values and all m in (D,2D]
bad_a=[8,20,29,68,113,143,164]
t0=time.time(); fails=[]; cnt=0
for a in bad_a:
    for m in range(1,3):
        t=a+1155*m
        if not (D<t<=2*D) or not admissible_t(t): continue
        g=t-D; B=[k for k in range(1,D+1) if k<g or (t-k) not in Sset]
        rr=rank_sub(rows,B); cnt+=1
        print('selected a',a,'m',m,'t',t,'g',g,'B',len(B),'rank',rr,'target',target,'def',target-rr,flush=True)
# scan all admissible t in (D,2D]
print('scanning all...',flush=True)
for t in range(D+1,2*D+1):
    if not admissible_t(t): continue
    g=t-D; B=[k for k in range(1,D+1) if k<g or (t-k) not in Sset]
    rr=rank_sub(rows,B); cnt+=1
    if rr!=target:
        fails.append((t,g,len(B),rr,target-rr)); print('BFAIL',fails[-1],flush=True)
        if len(fails)>=20: break
print('done cnt',cnt,'fails',len(fails),'time',time.time()-t0)
