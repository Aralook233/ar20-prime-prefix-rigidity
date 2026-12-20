import time
from gf2 import S_of_m, rank_rows

def scan(m):
    S = S_of_m(m); D = max(S); n = len(S); Ss = set(S); pos = {q: i for i, q in enumerate(S)}
    dm = [0]*(D+1)
    for k in range(1, D+1):
        r = 0
        for i, p in enumerate(S):
            if (p-k in pos) ^ (p+k in pos): r |= 1 << i
        dm[k] = r
    bad = []
    for h in range(1, D+1):
        t = D+h
        rows = [dm[k] for k in range(1, D+1) if t-k not in Ss]
        if rank_rows(rows) != n-1: bad.append(h)
    return D, n, bad

if __name__ == "__main__":
    T0 = time.time()
    for m in range(66, 301):
        D, n, bad = scan(m)
        print(f"m={m} D={D} n={n} nbad={len(bad)} bad={bad[:60]}", flush=True)
    print("total time", time.time()-T0)
