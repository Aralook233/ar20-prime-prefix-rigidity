"""Purely algebraic mod-3 test: A_0=1, A_e=0 for positive multiples of 3,
OTHER coefficients of A completely arbitrary (random).  H arbitrary symmetric,
G symmetric.  Impose only (A0*G)_{3j}=0.  Is it always inconsistent?"""
import random

K = 90

def formal_div_bits(abits, H, h):
    a = [0] * (K + 1)
    for e in range(K + 1):
        s = abits[e]
        for j in range(1, min(e, h) + 1):
            if (H >> j) & 1:
                s ^= a[e - j]
        a[e] = s
    return a

def first_incons(abits, h, t, H, a, kmax=K):
    gc = {}
    for s in range(t, h - t + 1):
        ss = s if s <= h // 2 else h - s
        gc[s] = (0, 1) if ss == t else (1 << (ss - (t + 1)), 0)
    piv = {}
    for e in range(3, kmax + 1, 3):
        if e < t:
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

rng = random.Random(2024)
tot = 0; cons = 0; examples = []
for trial in range(200):
    abits = [0] * (K + 1); abits[0] = 1
    for e in range(1, K + 1):
        if e % 3 != 0:
            abits[e] = rng.getrandbits(1)
    for h in range(2, 13):
        for _ in range(10):
            H = 1 | (1 << h)
            for i in range(1, h // 2 + 1):
                if rng.getrandbits(1):
                    H |= 1 << i
                    if i != h - i:
                        H |= 1 << (h - i)
            a = formal_div_bits(abits, H, h)
            for t in range(1, h // 2 + 1):
                tot += 1
                if first_incons(abits, h, t, H, a) is None:
                    cons += 1
                    if len(examples) < 10:
                        examples.append((abits[:], h, t, H))
print("total", tot, "consistent", cons)
for ex in examples:
    ab, h, t, H = ex
    print("CONSISTENT h", h, "t", t, "H", bin(H), "A nonzero", [i for i, b in enumerate(ab) if b][:40])
