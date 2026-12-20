import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *
qs=[3,5,7,11]; M=1155
def res_allowed(r): return all(r%q != ((q-3)//2)%q for q in qs)

t0=time.time(); m=42
S=S_of_m(m); n=len(S); D=S[-1]; rows=rows_of_S(S,D)
print('m',m,'n',n,'D',D,'S',S)
# (i) admissible t in (D,2D]: delete all special rows A_S(t)
bad=[]; tested=0
for t in range(D+1,2*D+1):
    if not res_allowed(t): continue
    tested+=1
    A=[t-y for y in range(D+1,t) if res_allowed(y) and 1<=t-y<=D]
    C=[k for k in range(1,D+1) if k not in set(A)]
    if rank_rows([rows[k-1] for k in C])!=n-1: bad.append(t)
print('t in (D,2D]: admissible tested',tested,'bad after deleting all special rows',len(bad),bad[:10])
# (ii) t>2D: depends only on t mod M; test representatives 2D+1..2D+M
bad2=[]; tested2=0
for t in range(2*D+1,2*D+1+M):
    if not res_allowed(t%M): continue
    tested2+=1
    A=[k for k in range(1,D+1) if res_allowed((t-k)%M)]
    C=[k for k in range(1,D+1) if k not in set(A)]
    if rank_rows([rows[k-1] for k in C])!=n-1: bad2.append(t)
print('t>2D representatives: admissible tested',tested2,'bad',len(bad2),bad2[:10])
# (iii) covering C(S_9) for every d mod M and small d
S9=S_of_m(9); pos=[q for q in S9 if q>0]
def forbidden_non_exception(y):
    return any(y>((q-3)//2) and (y-((q-3)//2))%q==0 for q in qs)
cov_bad=[]
for d in range(M):
    if not any(forbidden_non_exception(d+q) for q in pos): cov_bad.append(d)
print('covering C(S9): d residues with no witness',len(cov_bad),cov_bad[:10])
print('small d witnesses:',[(d,next(q for q in pos if forbidden_non_exception(d+q))) for d in range(1,8)])
# (iv) direct P_m check m=30..41 actual t (the induction starts at 42)
badp=[]
for mm in range(30,42):
    Sm=S_of_m(mm); nn=len(Sm); Dm=Sm[-1]; tt=S_of_m(mm+1)[-1]; gg=tt-Dm
    rr=rows_of_S(Sm,Dm); E=set(tt-q for q in Sm if q>=gg); B=[k for k in range(1,Dm+1) if k not in E]
    if rank_rows([rr[k-1] for k in B])!=nn-1: badp.append(mm)
print('direct P_m bad in 30..41:',badp,'elapsed %.1f'%(time.time()-t0))
