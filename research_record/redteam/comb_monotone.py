from comb_explore import sieve, d_rows, rank_f2, check
from itertools import combinations

N = 2000
bs = sieve(N+3)
P = [(p-3)//2 for p in range(3, N+1, 2) if bs[p]]

def rigid(S):
    rk, want = check(S)
    return rk == want

for q in range(2, 14):
    base = P[:q]
    nxt = P[q]
    # enumerate all subsets of base containing 0, check rigidity before and after adding nxt
    rest = [x for x in base if x != 0]
    cnt=0; nonmono=0
    for msk in range(1 << len(rest)):
        S = [0] + [rest[i] for i in range(len(rest)) if (msk>>i)&1]
        if len(S) < 2: continue
        r = rigid(S)
        if r:
            cnt += 1
            if not rigid(S + [nxt]):
                nonmono += 1
                if nonmono <= 5:
                    print('rigid -> bad:', S, '+', nxt, flush=True)
    print('q', q, 'rigid subsets', cnt, 'become bad on adding next prime', nonmono, flush=True)
