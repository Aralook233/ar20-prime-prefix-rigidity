"""Eliminate H using shift rows (k>M), then inspect the reduced C0 rows."""
import sys
import dense_scan as d

M = 1155

def joint(t, cols, k, S):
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
    nc = len(C0); nh = len(H); W = nc + nh
    # joint rows, H bits at positions nc..nc+nh-1
    def row(k):
        return joint(t2, C0 + H, k, S2set)
    # eliminate H using shift rows first
    piv = {}
    used = set()
    for k in shift:
        r = row(k)
        while r >> nc:
            p = r.bit_length() - 1
            if p in piv:
                r ^= piv[p]
            else:
                piv[p] = r; used.add(k); break
    print('t', t, 'H pivots from shift', len(piv), 'expected', nh)
    # reduce all non-used shift rows and all low rows to C0
    reduced = []
    for k in shift:
        if k in used: continue
        r = row(k)
        while r >> nc:
            p = r.bit_length() - 1
            if p in piv: r ^= piv[p]
            else: print('cannot reduce shift', k); break
        reduced.append((('shift', k), r & ((1 << nc) - 1)))
    for k in low:
        r = row(k)
        while r >> nc:
            p = r.bit_length() - 1
            if p in piv: r ^= piv[p]
            else: print('cannot reduce low', k); break
        reduced.append((('low', k), r & ((1 << nc) - 1)))
    print('num reduced rows', len(reduced), 'rank on C0', d.rank_pivots([r for _, r in reduced])[0], 'nc', nc)
    # old rows
    old = {joint(t, C0, l, Sset): l for l in B}
    matches = [(tag, k, old.get(r)) for (tag, k), r in reduced if r in old]
    print('exact old-row matches among reduced:', len(matches), 'of', len(reduced), 'sample', matches[:20])
    # Compare spans; also rank of reduced shift-only and reduced low-only
    rs = [r for (tag, k), r in reduced if tag == 'shift']
    rl = [r for (tag, k), r in reduced if tag == 'low']
    print('rank reduced-shift', d.rank_pivots(rs)[0], 'rank reduced-low', d.rank_pivots(rl)[0])

if __name__ == '__main__':
    for t in [int(x) for x in sys.argv[1:]]:
        explore(t)
