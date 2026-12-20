"""Covering H-space by row bases: how many m-row sets are needed so that every
H has at least one of them as a basis?

Candidates: all distinct 'greedy bases' (one per H, from elimination in
increasing row order).  For every candidate R we compute the bitset of H for
which R is a basis (rank m).  Then greedy set cover + (optional) ILP min cover
over this candidate family.

This is a direct finite 'witness diversity' measure: a proof by a fixed list of
t minors would need to cover H-space by t good-basis sets.
"""
import sys, json, time, math, collections
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

try:
    from pysat.solvers import Solver
    from pysat.card import CardEnc, EncType
    HAVE_PYSAT = True
except Exception as e:
    HAVE_PYSAT = False

def build(h, N):
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    allH = list(all_H(h))
    perH = [rows_for(h, H, N, a) for H in allH]
    return Z, allH, perH

def greedy_bases(h, N, Z, allH, perH):
    m = h // 2
    bases = set()
    for rows in perH:
        basis = {}
        R = []
        for n in Z:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                b = basis.get(p)
                if b is None:
                    basis[p] = x
                    R.append(n)
                    break
                x ^= b
        bases.add(tuple(R))
    return sorted(bases)

def rank_on_indices(rows, R):
    basis = {}
    rk = 0
    for n in R:
        x = rows[n]
        while x:
            p = x.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = x
                rk += 1
                break
            x ^= b
    return rk

def coverage(cand, perH, m):
    masks = []
    for R in cand:
        mask = 0
        for i, rows in enumerate(perH):
            if rank_on_indices(rows, R) == m:
                mask |= 1 << i
        masks.append(mask)
    return masks

def greedy_set_cover(universe_mask, masks, names=None, verbose=True):
    covered = 0
    chosen = []
    rem = list(range(len(masks)))
    while covered != universe_mask:
        best = None
        bestgain = -1
        for i in rem:
            gain = (masks[i] & ~covered).bit_count()
            if gain > bestgain:
                bestgain = gain; best = i
        if bestgain <= 0:
            break
        chosen.append(best)
        covered |= masks[best]
        rem.remove(best)
        if verbose:
            print(f"   pick {names[best] if names else best}: gain {bestgain}, covered {covered.bit_count()}")
    return chosen, covered

def min_cover_ilp(universe_mask, masks, upper):
    """Find minimum #masks covering universe, via pysat cardinality loop."""
    if not HAVE_PYSAT:
        return None
    n = len(masks)
    # only use masks with coverage
    first_hit = {}
    for i, mk in enumerate(masks):
        x = mk
        while x:
            lb = x & -x; j = lb.bit_length() - 1; x ^= lb
            if j not in first_hit:
                first_hit[j] = i
    # clauses: for each H, OR over masks covering H of x_i
    clauses = []
    universe = [j for j in range(universe_mask.bit_length()) if (universe_mask >> j) & 1]
    cover_lists = [[] for _ in universe]
    # to build quickly: for i, scan bits
    idxmap = {j: t for t, j in enumerate(universe)}
    for i, mk in enumerate(masks):
        x = mk & universe_mask
        while x:
            lb = x & -x; j = lb.bit_length() - 1; x ^= lb
            cover_lists[idxmap[j]].append(i + 1)
    for lst in cover_lists:
        clauses.append(lst)
    for k in range(1, upper + 1):
        if not HAVE_PYSAT:
            return None
        # sequential-counter atmost k over n vars (only need variables that appear)
        # use CardEnc.atmost with bound k on all variables
        top = min(n + 1, n)
        try:
            enc = CardEnc.atmost(lits=list(range(1, n + 1)), bound=k, top_id=n,
                                 encoding=EncType.seqcounter)
        except Exception:
            enc = CardEnc.atmost(lits=list(range(1, n + 1)), bound=k, top_id=n)
        cnf = clauses + enc.clauses
        with Solver(name='cadical153', bootstrap_with=cnf) as s:
            ok = s.solve()
            if ok:
                model = s.get_model()
                sel = [i for i in range(n) if model[i] > 0]
                return sel
    return None

if __name__ == '__main__':
    for spec in (sys.argv[1:] or ['20:56']):
        h, N = map(int, spec.split(':'))
        m = h // 2
        t0 = time.time()
        Z, allH, perH = build(h, N)
        cand = greedy_bases(h, N, Z, allH, perH)
        print(f"h={h} N={N}: Hcount={len(allH)} Z={len(Z)} greedy-distinct bases={len(cand)} "
              f"({round(time.time()-t0,1)}s)")
        masks = coverage(cand, perH, m)
        universe = (1 << len(allH)) - 1
        cover_counts = sorted((mk.bit_count() for mk in masks), reverse=True)
        print("   coverage max/min:", cover_counts[0], cover_counts[-1],
              " top10:", cover_counts[:10])
        chosen, cov = greedy_set_cover(universe, masks, None)
        print(f"   greedy cover size {len(chosen)} covered {cov.bit_count()} / {len(allH)}; bases:")
        for i in chosen:
            print("      ", cand[i], "covers", masks[i].bit_count())
        res = dict(h=h, N=N, n_H=len(allH), z=len(Z), n_greedy_bases=len(cand),
                   coverage_max=cover_counts[0], greedy_cover=len(chosen),
                   greedy_bases=[list(cand[i]) for i in chosen],
                   greedy_cover_sizes=[masks[i].bit_count() for i in chosen],
                   elapsed=round(time.time()-t0,1))
        if HAVE_PYSAT:
            t1 = time.time()
            sel = min_cover_ilp(universe, masks, len(chosen))
            if sel is not None:
                print(f"   MIN cover (ILP, candidate family) = {len(sel)} in {round(time.time()-t1,1)}s")
                for i in sel:
                    print("      ", cand[i])
                res['min_cover_candidate_family'] = len(sel)
                res['min_cover_bases'] = [list(cand[i]) for i in sel]
            else:
                print("   ILP: no min found")
        with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\cover_h{h}_N{N}.json', 'w') as f:
            json.dump(res, f)
