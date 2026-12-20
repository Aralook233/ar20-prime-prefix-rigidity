"""Test the induction criterion: for initial segment S_q, delete old rows d_k with k=L'-s (s in S_q),
where L' is the next shifted prime. Does the remaining row space still span the even subspace?"""
from comb_explore import sieve, rank_f2
from row_subset import rows_all

if __name__=='__main__':
    N=20000
    bs=sieve(N+3)
    P=[(p-3)//2 for p in range(3,N+1,2) if bs[p]]
    for q in range(2, 80):
        S=P[:q]; n=len(S); Lp=P[q]
        R=rows_all(S)
        K=set(Lp-s for s in S)
        rows=[R[k] for k in R if k not in K]
        rk=rank_f2(rows)
        if rk!=n-1:
            print('q',q,'n',n,'Lp',Lp,'deleted rank',rk,'want',n-1,'missing',K & set(R), flush=True)
    print('done')
