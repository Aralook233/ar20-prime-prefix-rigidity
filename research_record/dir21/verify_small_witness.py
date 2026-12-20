"""Verify the sparse 12-point witness directly."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, QS, RQ, admissible_t, Fstar_set
from sym_construction import build
D=2309; t=2330; g=t-D
S,base=build(D); Sset=set(S); n=len(S); idx={p:i for i,p in enumerate(S)}
rows=rows_all(S,D)
W0=[47,49,50,52,53,55,2252,2254,2255,2257,2258,2260]
assert all(p in Sset for p in W0)
w=0
for p in W0: w ^= 1<<idx[p]
B=[k for k in range(1,D+1) if k<g or (t-k) not in Sset]
F=Fstar_set(D,t,g)
T=[k for k in range(1,D+1) if ((rows[k]&w).bit_count()&1)]
viol=[k for k in B if (rows[k]&w).bit_count()&1]
violF=[k for k in F if (rows[k]&w).bit_count()&1]
print('n',n,'weight w0',len(W0),'nonconstant',len(W0) not in (0,n))
print('t',t,'admissible',admissible_t(t),'|B|',len(B),'B violations',viol[:20],len(viol),'|F|',len(F),'F violations',len(violF))
print('T_w0',T,'len',len(T))
print('T residues by q',{q:sorted(set(k%q for k in T)) for q in QS})
print('missing nonzero',{q:[u for u in range(1,q) if u not in {k%q for k in T}] for q in QS})
print('w0 pairs under c=2307',[(p,2307-p) for p in W0[:6]])
