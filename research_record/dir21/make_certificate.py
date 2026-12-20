"""Write the compact JSON certificate for the D=2309, t=2330 counterexample."""
import os, sys, json
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, admissible_t, Fstar_set
from sym_construction import build, allowed, isp
D=2309; t=2330; g=t-D; c=2307
S,base=build(D); Sset=set(S); n=len(S); idx={p:i for i,p in enumerate(S)}
W0=[47,49,50,52,53,55,2252,2254,2255,2257,2258,2260]
w=0
for p in W0: w^=1<<idx[p]
rows=rows_all(S,D)
B=[k for k in range(1,D+1) if k<g or (t-k) not in Sset]
F=Fstar_set(D,t,g)
T=[k for k in range(1,D+1) if (rows[k]&w).bit_count()&1]
miss={str(q):[u for u in range(1,q) if u not in {k%q for k in T}] for q in QS}
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]
cert={
 'D':D,'t':t,'g':g,'axis_c':c,'n':n,
 'Allowed':all(allowed(x) for x in S),'S30_subset':set(S30)<=Sset,
 'PrimeComplete':all((2*r+3>=2 and isp(2*r+3))==(r in set(base)) for r in range(D+1)),
 'admissible_t':admissible_t(t),'maxS':max(S),'|B|':len(B),'rankB':rank_sub(rows,B),
 'target_rank':n-1,'|Fstar|':len(F),'rankF':rank_sub(rows,F),'rank_all_rows':rank_sub(rows,range(1,D+1)),
 'W0':W0,'w_weight':len(W0),'T_w':T,'missing_nonzero_residues':miss,
 'B_violations':[k for k in B if (rows[k]&w).bit_count()&1],
 'F_violations':[k for k in F if (rows[k]&w).bit_count()&1],
 'S':S
}
p=os.path.join(HERE,'counterexample_certificate.json')
open(p,'w',encoding='utf-8').write(json.dumps(cert,indent=1))
print('wrote',p)
print({k:v for k,v in cert.items() if k not in ('S','W0','T_w')})
