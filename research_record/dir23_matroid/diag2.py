import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir15")
from gf2 import prime_list, S_of_m, rank_rows
PR=prime_list(1000000)

def rows_for(S, cols, t):
    pos=set(S)
    out=[]
    for k in range(1,t+1):
        r=0
        for i,p in enumerate(cols):
            v=((p-k) in pos)^((p+k) in pos)
            if v: r|=1<<i
        out.append(r)
    return out

print("m n D t | r(M_m) r(B) rselffirstD r rows1..D(all old cols) r tail rows k>D | r(B)+modified rows? ")
for m in range(9,36):
    S=S_of_m(m); n=len(S); D=max(S); t=(PR[m]-3)//2
    Sset=set(S)
    rows=rows_for(S,S,D)
    rM=rank_rows(rows)
    B=[k for k in range(1,D+1) if (t-k) not in Sset]
    rB=rank_rows([rows[k-1] for k in B])
    X=rows_for(S+[t], S, t)  # restriction to old cols, rows k=1..t
    mask=(1<<n)-1
    rX=rank_rows(X)
    r1D=rank_rows(X[:D])
    tail=X[D:]
    rtail=rank_rows(tail)
    # rank of B rows = unmodified old rows embedded (equal to rB)
    # rank with B rows + modified rows only: all X rows with k<=D = r1D
    # rank of B rows + tail rows (k>D) : does tail alone with B span full?
    rBtail=rank_rows([rows[k-1] for k in B]+tail)
    print(m,n,D,t,"|",rM,rB,r1D,rX,rtail,"| rBtail",rBtail, flush=True)
