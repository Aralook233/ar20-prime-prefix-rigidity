import sys
from comb_explore import sieve, d_rows, rank_f2, check
from comb_subsets import P, allbad

def nullspace(S, rows):
    n=len(S)
    # solve linear system rows * v = 0 over F2: build matrix n columns; Gaussian elimination on rows
    # Represent equations as ints; find kernel basis by RREF
    # Do elimination with pivot columns
    pivots={}
    for r in rows:
        while r:
            b=r.bit_length()-1
            if b in pivots: r^=pivots[b]
            else:
                pivots[b]=r; break
    # pivots keyed by highest col; derive nullspace
    pivcols=sorted(pivots.keys())
    free=[c for c in range(n) if c not in pivots]
    basis=[]
    for f in free:
        v=1<<f
        for p in pivcols:  # pivots are echelon (highest bits = pivot)
            if (pivots[p]>>f)&1: v |= 1<<p
        # But need solve v such that row dot v=0; back substitution is more subtle.
        basis.append(v)
    return basis

# Let's implement robust nullspace via RREF over columns.
def nullspace2(S, rows):
    n=len(S)
    # rows as list of ints; compute RREF with lowest-column pivots
    rs=[r for r in rows if r]
    piv=[]; rr=[]
    for r in rs:
        rr.append(r)
    row=0
    for col in range(n):
        sel=None
        for i in range(row,len(rr)):
            if (rr[i]>>col)&1: sel=i; break
        if sel is None: continue
        rr[row],rr[sel]=rr[sel],rr[row]
        for i in range(len(rr)):
            if i!=row and ((rr[i]>>col)&1): rr[i]^=rr[row]
        piv.append(col); row+=1
    free=[c for c in range(n) if c not in piv]
    basis=[]
    for f in free:
        v=1<<f
        for i,col in enumerate(piv):
            if (rr[i]>>f)&1: v|=1<<col
        basis.append(v)
    return basis

if __name__=='__main__':
    q=int(sys.argv[1]) if len(sys.argv)>1 else 15
    bads=allbad(q)
    from collections import Counter
    bads.sort(key=lambda x: -len(x[0]))
    for S,rk,want in bads[:6]:
        R=d_rows(S)
        nb=nullspace2(S,R)
        print('S',S,'n',len(S),'rank',rk,'want',want,'nullity',len(nb))
        for v in nb:
            bits=[S[i] for i in range(len(S)) if (v>>i)&1]
            print('   v bits', bits, 'weight', len(bits))
        # is S symmetric about some c? check reflections s -> c - s mod? exact reflection with c=max or other
        for c in range(0, 2*S[-1]+1):
            if all((c-x) in set(S) for x in S):
                print('   reflection symmetric c=',c)
                break
