"""Check whether old B rows (extended by zero on H) lie in low row space plus
one or a few shifted rows."""
import sys
import dense_scan as d
M=1155

def row_on(t, cols, k, S):
    r=0
    for i,p in enumerate(cols):
        if ((p+k in S) ^ (p-k in S)): r ^= 1<<i
    return r

def main(t):
    S=d.A_t(t); D=S[-1]; Sset=set(S); C0=[p for p in S if p!=0]; nc=len(C0)
    t2=t+M; S2=d.A_t(t2); D2=S2[-1]; S2set=set(S2); H=[p for p in S2 if p not in Sset]; nh=len(H)
    cols=C0+H
    B=[k for k in range(1,D+1) if t-k not in Sset]
    B2=[k for k in range(1,D2+1) if t2-k not in S2set]
    low=[k for k in B2 if k<=M]; shift=[k for k in B2 if k>M]
    L=[row_on(t2,cols,k,S2set) for k in low]
    # row echelon of L
    piv={}
    for r in L:
        while r:
            p=r.bit_length()-1
            if p in piv: r^=piv[p]
            else: piv[p]=r; break
    def can_reduce(r):
        while r:
            p=r.bit_length()-1
            if p in piv: r^=piv[p]
            else: return r
        return 0
    # for a few l: target=(old_l,0) in span(L, shift_{l+M})?
    cnt=0; tested=0
    for l in B[:30]:
        old=row_on(t,C0,l,Sset)
        target=old  # H bits zero already
        srow=row_on(t2,cols,l+M,S2set)
        # residual of target modulo L
        rt=can_reduce(target)
        rs=can_reduce(srow)
        # target in L + <srow> iff rt in {0, rs} (F2)
        ok=(rt==0 or rt==rs)
        tested+=1; cnt+=ok
        print('l',l,'#lowpiv',len(piv),'ok',ok,'weights rt rs',rt.bit_count(),rs.bit_count())
    print('tested',tested,'ok',cnt)

if __name__=='__main__':
    main(int(sys.argv[1]))
