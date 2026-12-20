from folded_core import *


def random_pal(m, rng):
    # H = X^m P(y), random P of degree <= m, with top bit 1 (monic H).
    P = (1 << m) | rng.getrandbits(m) if m else 1
    H = 0
    cur = 1
    for j in range(m + 1):
        if (P >> j) & 1:
            H ^= cur << (m - j)
        cur = pmul(cur, 5)
    return H, P


def random_sym(m, rng):
    # G = X^m Q(y), Q degree <= m.
    Q = rng.getrandbits(m + 1)
    G = 0
    cur = 1
    for j in range(m + 1):
        if (Q >> j) & 1:
            G ^= cur << (m - j)
        cur = pmul(cur, 5)
    return G, Q


import random
rng = random.Random(20261219)
bad = []
for m in range(1, 13):
    for trial in range(500):
        H, P = random_pal(m, rng)
        G, Q = random_sym(m, rng)
        gx = pgcd(H, G)
        gy = pgcd(P, Q)
        # X+1 is folded to y (not to a linear factor X+1), but coprimality is
        # what is being tested.
        if (gx == 1) != (gy == 1):
            bad.append((m, hex(H), hex(G), hex(P), hex(Q), hex(gx), hex(gy)))
            break
    print(m, "bad", bad[-1] if bad and bad[-1][0] == m else None)
print("total mismatches", len(bad))

# Also test the nontrivial implication direction explicitly on all pairs at
# small m (not merely random).
for m in range(1, 5):
    pal = []
    allq = []
    for bits in range(1 << (m + 1)):
        Q = bits
        G = 0
        cur = 1
        for j in range(m + 1):
            if (Q >> j) & 1:
                G ^= cur << (m - j)
            cur = pmul(cur, 5)
        allq.append((Q, G))
    for bits in range(1 << (m + 1)):
        P = bits
        if not ((P >> m) & 1):
            continue
        H = 0
        cur = 1
        for j in range(m + 1):
            if (P >> j) & 1:
                H ^= cur << (m - j)
            cur = pmul(cur, 5)
        pal.append((P, H))
    mismatch = 0
    total = 0
    for P, H in pal:
        for Q, G in allq:
            total += 1
            if (pgcd(H, G) == 1) != (pgcd(P, Q) == 1):
                mismatch += 1
                print("EXHAUSTIVE MISMATCH", m, hex(P), hex(Q), hex(H), hex(G),
                      hex(pgcd(P, Q)), hex(pgcd(H, G)))
                break
        if mismatch:
            break
    print("exhaustive m", m, "total", total, "mismatch", mismatch)
