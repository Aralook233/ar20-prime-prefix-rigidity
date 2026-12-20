"""Does a common basis exist after conditioning on a few coefficients of H?

A cell of H-space is determined by fixing a subset C of free coefficients
H_1,...,H_m (m = h/2).  For each cell we redo the loop/coloop reduction
strictly inside the cell and test whether any m-subset of rows is a basis for
every H in the cell (exhaustive when candidate count <= limit).

We test all single-coefficient partitions and all pair partitions.
"""
import sys, json, time, itertools, math, collections
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def build(h, N):
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    data = []
    for H in all_H(h):
        rows = rows_for(h, H, N, a)
        loopmask = 0
        for i, n in enumerate(Z):
            if rows[n] == 0:
                loopmask |= 1 << i
        coloopmask = 0
        for i, n in enumerate(Z):
            idx = [j for j in range(len(Z)) if j != i]
            # rank by row values
            basis = {}
            rk = 0
            for j in idx:
                x = rows[Z[j]]
                while x:
                    p = x.bit_length() - 1
                    b = basis.get(p)
                    if b is None:
                        basis[p] = x
                        rk += 1
                        break
                    x ^= b
            if rk < m:
                coloopmask |= 1 << i
        data.append((H, rows, loopmask, coloopmask))
    return Z, data

def cell_common_basis(cell, Z, m, limit=500_000):
    """cell: list of (H, rows, loopmask, coloopmask). Return (status, info)."""
    L = 0
    F = 0
    for H, rows, lm, cm in cell:
        L |= lm
        F |= cm
    if L & F:
        return 'NO', 'F∩L'
    Fi = [i for i in range(len(Z)) if (F >> i) & 1]
    if len(Fi) > m:
        return 'NO', '|F|>m'
    pool = [i for i in range(len(Z)) if not ((L >> i) & 1) and not ((F >> i) & 1)]
    need = m - len(Fi)
    total = math.comb(len(pool), need) if len(pool) >= need else 0
    if total == 0:
        return 'NO', 'empty pool'
    if total > limit:
        return 'UNKNOWN', f'total={total}'
    combos = list(itertools.combinations(pool, need))
    for ci, (H, rows, lm, cm) in enumerate(cell):
        new = []
        for S in combos:
            R = Fi + list(S)
            basis = {}
            rk = 0
            for j in R:
                x = rows[Z[j]]
                while x:
                    p = x.bit_length() - 1
                    b = basis.get(p)
                    if b is None:
                        basis[p] = x
                        rk += 1
                        break
                    x ^= b
            if rk == m:
                new.append(S)
        combos = new
        if not combos:
            return 'NO', f'eliminated at H#{ci} total={total}'
    if combos:
        return 'YES', [Z[i] for i in (Fi + list(combos[0]))]
    return 'NO', 'none'

def run(h, N, combos_of_coeffs, limit=500_000):
    m = h // 2
    Z, data = build(h, N)
    print(f"h={h} N={N} built: {len(Z)} zero rows, {len(data)} H")
    out = {}
    for C in combos_of_coeffs:
        cells = collections.defaultdict(list)
        for item in data:
            H = item[0]
            key = tuple((H >> j) & 1 for j in C)
            cells[key].append(item)
        statuses = {}
        for key, cell in cells.items():
            st, info = cell_common_basis(cell, Z, m, limit)
            statuses[key] = (st, info)
        allno = all(v[0] == 'NO' for v in statuses.values())
        anyyes = any(v[0] == 'YES' for v in statuses.values())
        nunknown = sum(1 for v in statuses.values() if v[0] == 'UNKNOWN')
        out[str(C)] = {str(k): v for k, v in statuses.items()}
        print(f"  C={C}: cells={len(cells)} NO={sum(1 for v in statuses.values() if v[0]=='NO')} "
              f"YES={sum(1 for v in statuses.values() if v[0]=='YES')} UNKNOWN={nunknown}"
              + ("   <-- ALL NO" if allno else ""))
        if anyyes:
            for k, v in statuses.items():
                if v[0] == 'YES':
                    print("      YES cell", k, "basis", v[1])
                    break
    return out

if __name__ == '__main__':
    h, N = map(int, sys.argv[1:3])
    m = h // 2
    which = sys.argv[3] if len(sys.argv) > 3 else 'singles'
    if which == 'singles':
        Cs = [(j,) for j in range(1, m + 1)]
    elif which == 'pairs':
        Cs = list(itertools.combinations(range(1, m + 1), 2))
    elif which == 'all4':
        Cs = list(itertools.combinations(range(1, m + 1), 4))
    else:
        Cs = [tuple(int(x) for x in which.split(','))]
    out = run(h, N, Cs)
    with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\cond_h{h}_N{N}_{which}.json', 'w') as f:
        json.dump(out, f)
