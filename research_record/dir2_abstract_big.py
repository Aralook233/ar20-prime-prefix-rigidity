"""Random symmetric H of larger degree: is the low-side system still
inconsistent using only the fixed low prime-pattern coefficients of A?

Also compute the first inconsistent exponent e* (searching e up to K).
"""
import sys, random
from dir2_abstract import formal_div, solve_case, Alow, K as K0

def random_H(h, rng):
    H = 1 | (1 << h)
    for i in range(1, h // 2 + 1):
        if rng.getrandbits(1):
            H |= 1 << i
            if i != h - i:
                H |= 1 << (h - i)
    return H

def first_incons(h, t, H, K, a=None):
    if a is None:
        a = formal_div(H, h, K)
    nvars = h // 2 - t
    gc = {}
    for s in range(t, h - t + 1):
        ss = s if s <= h // 2 else h - s
        gc[s] = (0, 1) if ss == t else (1 << (ss - (t + 1)), 0)
    piv = {}; rank = 0
    for e in range(t, K + 1):
        if Alow[e]:
            continue
        mask = 0; cst = 0
        lo = max(0, e - (h - t)); hi = min(e, e - t)
        for i in range(lo, hi + 1):
            if a[i]:
                mm, cc = gc[e - i]
                mask ^= mm; cst ^= cc
        mm, rr = mask, cst
        while mm:
            p = mm.bit_length() - 1
            if p in piv:
                pm, pr = piv[p]; mm ^= pm; rr ^= pr
            else:
                piv[p] = (mm, rr); rank += 1; break
        else:
            if rr:
                return e, rank, nvars
    return None

if __name__ == "__main__":
    hmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    K = max(3 * hmax + 20, 120)
    random.seed(12345)
    rng = random.Random(1)
    for h in list(range(21, hmax + 1)):
        maxe = 0; anycons = []
        for trial in range(20 if h > 40 else 60):
            H = random_H(h, rng)
            a = formal_div(H, h, K)
            for t in range(1, h // 2 + 1):
                res = first_incons(h, t, H, K, a)
                if res is None:
                    anycons.append((h, t, H))
                else:
                    maxe = max(maxe, res[0])
        print("h=%d samples60 max_e*=%d consistent_cases=%d K=%d" % (h, maxe, len(anycons), K), flush=True)
        for x in anycons[:5]:
            print("    CONS h=%d t=%d H=%s" % (x[0], x[1], bin(x[2])))

