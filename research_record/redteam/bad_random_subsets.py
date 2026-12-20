import random, sys
from comb_explore import sieve, d_rows, rank_f2, check

def sieveP(N):
    bs=sieve(N+3)
    return [(p-3)//2 for p in range(3,N+1,2) if bs[p]]

if __name__=='__main__':
    N=200000
    P=sieveP(N)
    print('P size',len(P))
    random.seed(12345)
    for size in [8,10,12,13,14,15,16,18,20,25,30,40,60,100]:
        bad=0
        for trial in range(200 if size<=20 else 60):
            S=[0]+sorted(random.sample(P[1:min(len(P),2000)], size-1))
            rk,want=check(S)
            if rk!=want:
                bad+=1
                if bad<=3: print('BAD size',size,S[:30])
        print('size',size,'trials','done','bad',bad,flush=True)
