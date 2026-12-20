"""Same abstract setup as dir2_abstract, but randomize A_e at prime positions
(keep A_e=0 at composite positions).  Does inconsistency persist?"""
import random, sympy as sp

K = 80
primeset = set(int(p) for p in sp.primerange(3, 2 * K + 4))
isprime = [(2 * e + 3) in primeset for e in range(K + 1)]

def formal_div_bits(abits, H, h):
    a = [0] * (K + 1)
    for e in range(K + 1):
        s = abits[e]
        for j in range(1, min(e, h) + 1):
            if (H >> j) & 1:
                s ^= a[e - j]
        a[e] = s
    return a

def first_incons(abits, h, t, H, a):
    gc = {}
    for s in range(t, h - t + 1):
        ss = s if s <= h // 2 else h - s
        gc[s] = (0, 1) if ss == t else (1 << (ss - (t + 1)), 0)
    piv = {}; rank = 0
    for e in range(t, K + 1):
        if abits[e]:
            continue
        mask = 0; cst = 0
        lo = max(0, e - (h - t)); hi = min(e, e - t)
        for i in range(lo, hi + 1):
            if a[i]:
                mm, cc = gc[e - i]; mask ^= mm; cst ^= cc
        mm, rr = mask, cst
        while mm:
            p = mm.bit_length() - 1
            if p in piv:
                pm, pr = piv[p]; mm ^= pm; rr ^= pr
            else:
                piv[p] = (mm, rr); rank += 1; break
        else:
            if rr:
                return e
    return None

rng = random.Random(7)
for trial in range(5):
    abits = [1 if isprime[e] else 0 for e in range(K + 1)]
    # randomize prime-position bits except e=0 fixed 1
    for e in range(1, K + 1):
        if isprime[e] and rng.getrandbits(1):
            abits[e] ^= 1
    for h in range(2, 13):
        free = h // 2
        cnt = 0; cons = 0; cons_ex = None
        for mask in range(1 << free):
            H = 1 | (1 << h)
            for i in range(1, free + 1):
                if (mask >> (i - 1)) & 1:
                    H |= 1 << i
                    if i != h - i:
                        H |= 1 << (h - i)
            a = formal_div_bits(abits, H, h)
            for t in range(1, h // 2 + 1):
                cnt += 1
                if first_incons(abits, h, t, H, a) is None:
                    cons += 1
                    if cons_ex is None:
                        cons_ex = (h, t, bin(H))
        print("trial", trial, "h", h, "cases", cnt, "consistent", cons, cons_ex)
