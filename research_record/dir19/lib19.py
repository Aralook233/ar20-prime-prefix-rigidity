"""dir19 helpers: shifted prime sets, F* rows, GF(2) ranks."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'dir15'))
from gf2 import prime_list, S_of_m, rank_rows

QS = (3, 5, 7, 11)
RQ = {q: (q - 3) // 2 for q in QS}

def admissible_t(t):
    return all(not (t > RQ[q] and (t - RQ[q]) % q == 0) for q in QS)

def rows_all(S, D):
    """rows[k] = bitmask of d_k, k=1..D. O(n^2)."""
    n = len(S); pos = {p: i for i, p in enumerate(S)}
    rows = [0] * (D + 1)
    for i in range(n):
        pi = S[i]
        for j in range(i + 1, n):
            k = S[j] - pi
            rows[k] ^= (1 << i) | (1 << j)
    return rows

def Fstar_set(D, t, g):
    out = []
    for k in range(1, D + 1):
        if k < g:
            out.append(k); continue
        n = t - k
        ok = False
        for q in QS:
            r = RQ[q]
            if n > r and (n - r) % q == 0:
                ok = True; break
        if ok: out.append(k)
    return out

def B_set(S, D, t, g):
    Ss = set(S)
    return [k for k in range(1, D + 1) if k < g or (t - k) not in Ss]

def rank_sub(rows, K):
    return rank_rows([rows[k] for k in K])
