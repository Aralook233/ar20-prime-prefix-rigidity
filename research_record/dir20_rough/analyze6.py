import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('gf18', os.path.join(HERE,'..','dir18','gf2.py')); gf18=importlib.util.module_from_spec(spec); spec.loader.exec_module(gf18)
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import S_of_m, rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

def factor_small(n):
    fs=[]
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199]:
        while n%p==0: fs.append(p); n//=p
    if n>1: fs.append(n)
    return fs

CASES = [
([0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55, 62, 67, 68, 73, 74, 77, 80, 82, 85, 88], 89),
([0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55, 74, 94, 95], 98),
([0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55, 68, 74, 94, 95], 98),
([0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55, 74, 83, 94, 95], 98),
([0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55, 68, 74, 83, 94, 95], 98),
([0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55, 62, 64, 67, 68, 74, 80, 83, 85, 95, 97], 98),
]

for S,t in CASES:
    D=S[-1]; n=len(S); rows=rows_all(S,D); g=t-D
    F=Fstar_set(D,t,g); B=B_set(S,D,t,g)
    rF=rank_sub(rows,F); rB=rank_sub(rows,B)
    BF=sorted(set(B)-set(F))
    rough=[]; prime=[]
    for k in BF:
        x=t-k; m=2*x+3
        if is_prime(m): prime.append((k,x,m))
        else: rough.append((k,x,m,factor_small(m)))
    print("="*70)
    print("D,t,g,n",D,t,g,n,"rankF",rF,"rankB",rB,"codim",n-1-rF,"n(B\\F*)",len(BF))
    print("B\\F* =",BF)
    print("rough composite:",rough)
    print("prime-valued:",prime)
    ns=gf18.nullspace([rows[k] for k in F],n)
    # quotient dual vectors with bit0=0
    nq=[w for w in ns if (w&1)==0 and w]
    print("dim K_F",len(ns),"quotient dual dim",len(nq))
    # basis
    qb=[]
    for v in nq:
        w=v
        for b in qb:
            if w.bit_length()==b.bit_length(): w^=b
        # crude; do proper
    qbasis=[]; pivs=set()
    for v in nq:
        w=v
        while w:
            p=w.bit_length()-1
            if p in pivs:
                # find matching
                for idx,bb in enumerate(qbasis):
                    if bb[0]==p: w^=bb[1]; break
            else:
                pivs.add(p); qbasis.append((p,w)); break
    print("quotient basis size",len(qbasis))
    for p,w in qbasis:
        supp=[S[i] for i in range(n) if (w>>i)&1]
        print("  dual wt",len(supp),"supp",supp)
        print("   evals rough:",[(k,bin(rows[k]&w).count('1')%2) for k,_,_,_ in rough])
        print("   evals prime:",[(k,bin(rows[k]&w).count('1')%2) for k,_,_ in prime])
        print("   evals all BF:",[(k,bin(rows[k]&w).count('1')%2) for k in BF])
    # which single B\F* rows raise rank; which rough subsets
    for k in BF:
        rr=rank_sub(rows,F+[k])
        print("  add",k,"rank",rr,"fills",rr>rF)
    # rank from all rough rows
    rr=rank_sub(rows,F+[k for k,_,_,_ in rough])
    print("rank F + all rough =",rr)
    rr=rank_sub(rows,F+[k for k,_,_ in prime])
    print("rank F + prime-skipped =",rr)
