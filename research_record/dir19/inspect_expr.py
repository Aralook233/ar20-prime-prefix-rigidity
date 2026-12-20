import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *

def factor(n):
    f = []; d = 2
    while d*d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1
    if n > 1: f.append(n)
    return f

def reduce_with(rows, K, target):
    """Express rows[target] as xor of rows[k], k in K; return list of k or None."""
    # build basis over single bits with annotations
    basis = {}
    for k in K:
        r = rows[k]; ann = 1 << k
        while r:
            p = r.bit_length() - 1
            if p in basis:
                r ^= basis[p][0]; ann ^= basis[p][1]
            else:
                basis[p] = (r, ann); break
    r = rows[target]; ann = 0
    while r:
        p = r.bit_length() - 1
        if p in basis:
            r ^= basis[p][0]; ann ^= basis[p][1]
        else:
            return None
    return [k for k in range(1, D+1) if (ann >> k) & 1]

if __name__ == '__main__':
    m = int(sys.argv[1]); g = int(sys.argv[2])
    S = S_of_m(m); D = max(S); n = len(S); t = D + g
    rows = rows_all(S, D)
    F = Fstar_set(D, t, g); Fs = set(F)
    print("m", m, "D", D, "n", n, "t", t, "g", g, "admissible", admissible_t(t),
          "|F*|", len(F), "rankF", rank_sub(rows, F), "rankB", rank_sub(rows, B_set(S,D,t,g)))
    B = B_set(S, D, t, g)
    extra = [k for k in B if k not in Fs]
    print("|B\\F*|", len(extra), "first extra", extra[:20])
    for k in extra[:8]:
        nk = t - k
        ann = reduce_with(rows, F, k)
        print(f" k={k} n={nk} 2n+3={2*nk+3} factors={factor(2*nk+3)} exprlen={len(ann) if ann else ann}")
        if ann:
            print("   support k:", ann)
            print("   n=t-k:", [t-kk for kk in ann])
            print("   (2n+3) mods:", [(2*(t-kk)+3, factor(2*(t-kk)+3)) for kk in ann][:10])
