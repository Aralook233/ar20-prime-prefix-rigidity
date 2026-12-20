"""Is the low-side obstruction universal over arbitrary A with A_0=1 and
A_e=0 whenever 2e+3 is composite (arbitrary bits at prime positions)?"""
import random, sympy as sp

K = 60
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
    piv = {}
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
                piv[p] = (mm, rr); break
        else:
            if rr:
                return e
    return None

rng = random.Random(99)
tot = 0; cons = 0; exs = []
for trial in range(300):
    abits = [0] * (K + 1); abits[0] = 1
    for e in range(1, K + 1):
        if isprime[e]:
            abits[e] = rng.getrandbits(1)
    for h in [2, 3, 4, 5, 6]:
        free = h // 2
        # random H (or enumerate for small)
        for _ in range(20):
            H = 1 | (1 << h)
            for i in range(1, free + 1):
                if rng.getrandbits(1):
                    H |= 1 << i
                    if i != h - i:
                        H |= 1 << (h - i)
            a = formal_div_bits(abits, H, h)
            for t in range(1, h // 2 + 1):
                tot += 1
                if first_incons(abits, h, t, H, a) is None:
                    cons += 1
                    if len(exs) < 5:
                        exs.append((abits[:], h, t, H))
print("total", tot, "consistent", cons)
for ab, h, t, H in exs:
    print("example h", h, "t", t, "H", bin(H), "A bits", ab[:30])
