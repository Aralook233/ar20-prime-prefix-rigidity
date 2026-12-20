import itertools, random
from gf2 import prime_list, rank_rows

pr = prime_list()
E = [(pr[i]-3)//2 for i in range(1, 120)]   # odd-prime exponents

def prep(S):
    S = sorted(S); D = max(S); n = len(S); Ss = set(S); pos = {q:i for i,q in enumerate(S)}
    dm = [0]*(D+1)
    for k in range(1, D+1):
        r = 0
        for i,p in enumerate(S):
            if (p-k in pos) ^ (p+k in pos): r |= 1<<i
        dm[k] = r
    return S,D,n,Ss,dm

def Vgood(S):
    S,D,n,Ss,dm = prep(S)
    for t in range(D+1, 2*D+1):
        rows = [dm[k] for k in range(1, D+1) if t-k not in Ss]
        if rank_rows(rows) != n-1: return False
    return True

def Vbad_param(S, t):
    S,D,n,Ss,dm = prep(S)
    rows = [dm[k] for k in range(1, D+1) if t-k not in Ss]
    return rank_rows(rows) != n-1

def search(K, extra, ext_count=6):
    core = E[:K]
    pool = E[K:K+extra]
    # all subsets of pool added to core
    res = []
    for mask in range(1<<len(pool)):
        S = core + [pool[j] for j in range(len(pool)) if mask>>j & 1]
        if not Vgood(S): continue
        ev = E[K+extra:K+extra+ext_count]
        for i in range(K+extra, K+extra+ext_count):
            S2 = sorted(S + [E[i]])
            # find a bad t if any
            D2 = max(S2); n2 = len(S2); Ss2=set(S2); pos2={q:j for j,q in enumerate(S2)}
            dm2=[0]*(D2+1)
            for k in range(1,D2+1):
                r=0
                for j,p in enumerate(S2):
                    if (p-k in pos2)^(p+k in pos2): r|=1<<j
                dm2[k]=r
            bad=None
            for t in range(D2+1, 2*D2+1):
                rows=[dm2[k] for k in range(1,D2+1) if t-k not in Ss2]
                if rank_rows(rows)!=n2-1: bad=t; break
            if bad is not None:
                res.append((mask, i, bad))
                break
        # only record first counterexample per mask
    return res

if __name__ == '__main__':
    import sys
    for K in [16,20,24,28,32,36]:
        r = search(K, 3, 6)
        print(f"K={K} core S_{K} (|core|={K}) extra=3: counterexamples {len(r)}: {r[:5]}", flush=True)
