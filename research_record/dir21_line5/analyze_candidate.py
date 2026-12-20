"""Independent exact verification / tier analysis of a candidate S (sorted list)."""
import sys, json
import cpclib as c


def is_true_constant(vec, S):
    bits = [(vec >> i) & 1 for i in range(len(S))]
    return all(b == bits[0] for b in bits)


def witness_nonconstant(null_basis):
    """return a nonconstant vector from a nullspace basis, or None."""
    for v in null_basis:
        if v == 0:
            continue
        w = v
        if w == (1 << (w.bit_length())) - 1:
            continue
        # all-ones on its own top bit only would be constant only if full mask
        return w
    return None


def validate(S):
    S = sorted(S)
    D = S[-1]
    s30 = c.S30()
    assert len(set(S)) == len(S)
    assert set(s30) <= set(S), 'S30 not subset'
    assert D in S
    assert all(c.allowed(x) for x in S), 'not allowed'
    for r in range(D + 1):
        if c.isprime(2 * r + 3):
            assert r in S, ('prime incomplete', r)
    return D


def analyze(S, verbose=True):
    S = sorted(S)
    D = validate(S)
    n = len(S)
    rows = c.rows_all(S, D)
    res = {'D': D, 'n': n, 'S': S}
    res['rkall'] = c.rank_rows(rows[1:D + 1])
    res['nullity_all'] = n - res['rkall']
    res['nullity_all_minus1'] = n - 1 - res['rkall']
    # all-classes R
    badR = []
    for a in c.all_adm_residues():
        K = c.Res_fast(D, a)
        r = c.rank_rows([rows[k] for k in K])
        if r != n - 1:
            badR.append((a, n - r))  # a, nullity
    res['R_bad'] = badR
    # near residues N
    near = set(c.near_residues(D))
    res['N_bad'] = [(a, nu) for (a, nu) in badR if a in near]
    # admissible t in (D,2D]
    badF = []
    badB = []
    admt = [t for t in range(D + 1, 2 * D + 1) if c.allowed(t)]
    res['num_adm_t'] = len(admt)
    for t in admt:
        F = c.Fstar_set(D, t)
        rF = c.rank_rows([rows[k] for k in F])
        if rF != n - 1:
            badF.append((t, n - rF))
        B = c.B_set(S, D, t)
        rB = c.rank_rows([rows[k] for k in B])
        if rB != n - 1:
            badB.append((t, n - rB))
    res['F_bad'] = badF
    res['B_bad'] = badB
    if verbose:
        print('D', D, 'n', n, 'rankall', res['rkall'], 'nullity_all', res['nullity_all'])
        print('R_bad count', len(badR), badR[:30])
        print('N_bad', res['N_bad'][:30])
        print('admissible t in (D,2D]:', len(admt))
        print('F_bad', badF[:20], 'count', len(badF))
        print('B_bad', badB[:20], 'count', len(badB))
    return res, rows


def witness_for_rows(S, D, K):
    rows = c.rows_all(S, D)
    rs = [rows[k] for k in K]
    ns = c.nullspace(rs, len(S))
    for v in ns:
        if not is_true_constant(v, S):
            return v
    return None


if __name__ == '__main__':
    S = json.loads(sys.argv[1])
    analyze(S)
