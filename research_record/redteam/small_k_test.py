from comb_explore import sieve, rank_f2
from row_subset import rows_all
N=200000
bs=sieve(N+3)
P=[(p-3)//2 for p in range(3,N+1,2) if bs[p]]
bad=[]; ex=[]
for q in range(40,301):
    S=P[:q]; n=len(S); R=rows_all(S)
    r=rank_f2([R[k] for k in R if k<=q])
    if r!=n-1:
        bad.append(q); ex.append((q,S[-1],r,n-1))
    if q%20==0: print('q',q,'done',flush=True)
print('BAD q (rows k<=q not full):',bad)
print(ex[:60])
