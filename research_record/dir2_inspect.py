"""Find, for each candidate (m,t), the first exponent e at which the
imposed zero-equations become inconsistent; report the witness row and
which coefficients a_0..a_k of A0 it uses."""
import sys
import sympy as sp
from dir2_system import get_A, deg, star, gcdp, divp, build_rows, solve

ps = list(sp.primerange(3, 30000))

def first_inconsistent(A, A0, D, h, t):
    """Return (e_star, nvars, rows_used, rank_before, culprit) or None if full is consistent."""
    nvars = h // 2 - t
    rows_all, _ = build_rows(A, A0, D, h, t)
    # rebuild with e labels
    def var_of(s):
        if s < t or s > h - t:
            return 0, 0
        if s > h // 2:
            s = h - s
        if s == t:
            return 0, 1
        return 1 << (s - (t + 1)), 0
    dA0 = D - h
    rows = []
    for e in range(t, D - t + 1):
        if (A >> e) & 1:
            continue
        mask = 0; cst = 0
        for i in range(0, min(e, dA0) + 1):
            if (A0 >> i) & 1:
                m_, c_ = var_of(e - i)
                mask ^= m_; cst ^= c_
        rows.append((e, mask, cst))
    piv = {}
    rank = 0
    for idx, (e, mask, rhs) in enumerate(rows):
        m, r = mask, rhs
        touched = []
        while m:
            p = m.bit_length() - 1
            if p in piv:
                pm, pr, pe = piv[p]
                m ^= pm; r ^= pr; touched.append(pe)
            else:
                piv[p] = (m, r, e)
                rank += 1
                break
        else:
            if r:
                return e, nvars, len(rows), rank, touched
    return None

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for m in range(lo, hi + 1):
        A = get_A(m, ps); D = deg(A); H = gcdp(A, star(A, D)); h = deg(H); A0 = divp(A, H)
        for t in range(1, h // 2 + 1):
            if not ((A >> t) & 1 and (A >> (D - t)) & 1):
                continue
            res = first_inconsistent(A, A0, D, h, t)
            if res is None:
                print("m=%d t=%d CONSISTENT?!" % (m, t)); continue
            e, nvars, nr, rank, touched = res
            print("m=%d t=%d h=%d D=%d nvar=%d e*=%d delta=%d (e*-t) rank=%d rows=%d culprit_uses_e=%s"
                  % (m, t, h, D, nvars, e, e - t, rank, nr, sorted(set(touched))))
