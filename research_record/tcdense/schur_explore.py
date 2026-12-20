"""Explore the Schur/elimination structure of B(t+M) against B(t)."""
import sys
import dense_scan as d

M = 1155

def rank(rows):
    return d.rank_pivots(rows)[0]

def joint(t, cols, k, S=None):
    """row on concatenated cols (bits in order)."""
    if S is None:
        S = set(d.A_t(t))
    r = 0
    for i, p in enumerate(cols):
        if ((p + k in S) ^ (p - k in S)):
            r ^= 1 << i
    return r

def explore(t):
    S = d.A_t(t); n = len(S); D = S[-1]; Sset = set(S)
    B = [k for k in range(1, D + 1) if t - k not in Sset]
    C0 = [p for p in S if p != 0]
    t2 = t + M
    S2 = d.A_t(t2); D2 = S2[-1]; S2set = set(S2)
    B2 = [k for k in range(1, D2 + 1) if t2 - k not in S2set]
    H = [p for p in S2 if p not in Sset]
    low = [k for k in B2 if k <= M]
    shift = [k for k in B2 if k > M]
    print('t', t, 't2', t2, 'n', n, 'n2', len(S2), 'D', D, 'D2', D2,
          '|B|', len(B), '|B2|', len(B2), 'low', len(low), 'shift', len(shift), 'H', len(H))
    mlh = [joint(t2, H, k, S2set) for k in low]
    mlc = [joint(t2, C0, k, S2set) for k in low]
    mlall = [joint(t2, H + C0, k, S2set) for k in low]
    rlh = rank(mlh)
    rcomb = rank(mlall)
    print(' rank low|H', rlh, 'rank low|C0', rank(mlc), 'rank low all', rcomb,
          'compat codim', rcomb - rlh, 'K dim', len(C0) - (rcomb - rlh))
    oldc = [joint(t, C0, l, Sset) for l in B]
    print(' rank oldB|C0', rank(oldc), 'n-1', n - 1)
    shh = [joint(t2, H, k, S2set) for k in shift]
    shc = [joint(t2, C0, k, S2set) for k in shift]
    shall = [joint(t2, H + C0, k, S2set) for k in shift]
    print(' rank shift|H', rank(shh), 'rank shift|C0', rank(shc), 'rank shift all', rank(shall),
          'cols total', len(H) + len(C0))
    # total rank of B(t+M) as a check
    allrows = [joint(t2, H + C0, k, S2set) for k in B2]
    print(' rank all B2', rank(allrows), 'target', len(H) + len(C0) - 1)

if __name__ == '__main__':
    for t in [int(x) for x in sys.argv[1:]]:
        explore(t)
