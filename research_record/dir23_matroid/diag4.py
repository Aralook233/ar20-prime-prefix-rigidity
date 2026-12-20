import sys, itertools
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir15")
from gf2 import S_of_m, rank_rows
def rows_for(S):
    D=max(S); pos=set(S); out=[]
    for k in range(1,D+1):
        r=0
        for i,p in enumerate(S):
            v=((p-k) in pos)^((p+k) in pos)
            if v: r|=1<<i
        out.append(r)
    return out
for m in [9,10,12,15]:
    S=S_of_m(m); D=max(S); rows=rows_for(S); n=len(S); r=n-1
    bases=[]
    for comb in itertools.combinations(range(1,D+1), r):
        if rank_rows([rows[k-1] for k in comb])==r: bases.append(comb)
    # lex smallest basis
    b=min(bases)
    # check Schubert property: all X of size r with x_i<=b_i are bases
    sch=[]; 
    for comb in itertools.combinations(range(1,D+1), r):
        if all(comb[i]<=b[i] for i in range(r)): sch.append(comb)
    print("m",m,"D",D,"r",r,"#bases",len(bases),"lexmin",b,"#Schubert",len(sch),"equal?",set(bases)==set(sch))
    if set(bases)!=set(sch):
        extra=[c for c in sch if c not in bases][:5]; missing=[c for c in bases if c not in sch][:5]
        print("  Schubert-but-not-basis examples",extra)
        print("  basis-but-not-Schubert examples",missing)
