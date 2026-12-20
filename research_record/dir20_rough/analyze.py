import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
# Load dir18's corrected nullspace explicitly: `lib19` imports dir15's gf2
# into sys.modules, so a plain import after lib19 would get the buggy one.
spec = importlib.util.spec_from_file_location('gf18', os.path.join(HERE, '..', 'dir18', 'gf2.py'))
gf18 = importlib.util.module_from_spec(spec); spec.loader.exec_module(gf18)
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import S_of_m, rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ
from gf2 import prime_list

def nullspace(rows, n):
    return gf18.nullspace(rows, n)

def factor_small(n):
    fs=[]
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
        while n%p==0:
            fs.append(p); n//=p
    if n>1: fs.append(n)
    return fs

def analyze(S, t=None):
    D=S[-1]; n=len(S)
    rows=rows_all(S,D)
    if t is None: t=D+1
    g=t-D
    F=Fstar_set(D,t,g); B=B_set(S,D,t,g)
    rF=rank_sub(rows,F); rB=rank_sub(rows,B)
    BF=sorted(set(B)-set(F))
    print("S=",S)
    print("D,t,g,n",D,t,g,n,"rankF",rF,"rankB",rB,"codim",n-1-rF)
    print("B\\F*",BF)
    for k in BF:
        x=t-k; m=2*x+3
        print("  k",k,"x=t-k",x,"x in S?",x in S,"2x+3",m,"factors",factor_small(m),"prime?",m in set(prime_list(m+10)))
    # dual space of E_S / span F*: nullspace vectors modulo constants
    K=nullspace([rows[k] for k in F], n)
    print("dim K_F",len(K),"dual quotient dim",n-1-rF)
    # canonical nonconstant basis: strip one dimension by choosing vectors with bit0=0
    # find basis of vectors in K with last coordinate normalized
    # print all vectors, grouped by quotient class mod 1
    # choose pivot coordinate: find a coordinate c such that some vector in K has c=1; map w -> w + w_c * 1_S kills c
    # choose c=0 (0 in S) if exists w with bit0=1
    # dual quotient basis: subspace of K with coordinate at S[0]=0 equal 0
    nonconst=[w for w in K if ((w>>0)&1)==0 and w]
    print("nonconst quotient vectors (bit0=0):",len(nonconst))
    qb={}
    for v in nonconst:
        w=v
        while w:
            p=w.bit_length()-1
            if p in qb: w^=qb[p]
            else: qb[p]=w; break
    print("quotient basis dim", len(qb))
    for idx,v in enumerate(nonconst):
        print(" dual vec",idx, "weight",bin(v).count('1'),"supp",[S[i] for i in range(n) if (v>>i)&1])
        ev={k:((bin(rows[k]&v).count('1'))&1) for k in BF}
        print("   evals on B\\F*:",ev)
    for k in BF:
        rr=rank_sub(rows, F+[k])
        print("add k",k,"rank",rr,"fills",rr>rF)

if __name__=='__main__':
    S0 = S_of_m(41); S0=[x for x in S0 if x!=64]
    print("S0",S0)
    analyze(S0, 89)
