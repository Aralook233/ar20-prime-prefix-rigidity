from comb_explore import sieve, rank_f2
from row_subset import rows_all

class Bas:
    def __init__(self): self.p={}
    def add(self,r):
        while r:
            b=r.bit_length()-1
            if b in self.p: r^=self.p[b]
            else: self.p[b]=r; return True
        return False
    def rank(self): return len(self.p)

if __name__=='__main__':
    N=200000
    bs=sieve(N+3)
    P=[(p-3)//2 for p in range(3,N+1,2) if bs[p]]
    for q in list(range(9,40))+[50,60,80,100,150,200]:
        S=P[:q]; n=len(S); R=rows_all(S); ks=sorted(R)
        B=Bas(); thr=None
        for k in ks:
            B.add(R[k])
            if B.rank()==n-1: thr=k; break
        B2=Bas(); thr2=None
        for k in reversed(ks):
            B2.add(R[k])
            if B2.rank()==n-1: thr2=k; break
        print('q',q,'L',S[-1],'incr threshold k<=',thr,'decr threshold k>=',thr2,'#diff',len(ks),flush=True)
