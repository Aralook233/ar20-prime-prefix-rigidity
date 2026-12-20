from folded_core import *
from functools import lru_cache


@lru_cache(maxsize=None)
def irreducible(p):
    d = deg(p)
    if d <= 0:
        return False
    if d == 1:
        return True
    # enough to rule out monic divisors of degree <= d//2
    for e in range(1, d // 2 + 1):
        for q in range(1 << e, 1 << (e + 1)):
            if q & 1 and pdivmod(p, q)[1] == 0:
                return False
    return True


def factor(p):
    if p == 1:
        return []
    for e in range(1, deg(p) + 1):
        for q in range(1 << e, 1 << (e + 1)):
            if q & 1 and irreducible(q) and pdivmod(p, q)[1] == 0:
                out = []
                while pdivmod(p, q)[1] == 0:
                    out.append(q)
                    p = pdivmod(p, q)[0]
                return out + factor(p)
    return [p]


for label, ps in [
    ("h22-1", [0xa23, 0x513]),
    ("h22-2", [0x8c1, 0x7dd]),
    ("h28", [0x41ce, 0x2349]),
    ("h18", [0x35f, 0x184, 0x2ca, 0xc3]),
]:
    for p in ps:
        fs = factor(p)
        print(label, hex(p), "deg", deg(p), "factors", [hex(f) for f in fs],
              "degs", [deg(f) for f in fs])
