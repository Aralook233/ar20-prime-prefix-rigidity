"""Fast incremental scan of the Direction-2 affine system.

For every m and every candidate valuation t, find:
  nvars, nrows, rank, inconsistent,
  e* = first exponent (in increasing order) where the prefix system is inconsistent,
  delta = e* - t  (the largest low-degree A0 coefficient index used).
"""
import sys, time
from collections import Counter
import sympy as sp

def deg(a):
    return a.bit_length() - 1

def star(a, D):
    return int(bin(a)[2:].zfill(D + 1)[::-1], 2)

def gcdp(a, b):
    while b:
        db = b.bit_length() - 1
        while a and a.bit_length() - 1 >= db:
            a ^= b << (a.bit_length() - 1 - db)
        a, b = b, a
    return a

def divp(a, b):
    q = 0
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q ^= 1 << s
        a ^= b << s
    assert a == 0
    return q

class Case:
    __slots__ = ("m", "D", "h", "t", "nvars", "e_star", "rank", "inc", "nrows")
    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)

def analyze_m(m, A):
    D = deg(A)
    H = gcdp(A, star(A, D))
    h = deg(H)
    A0 = divp(A, H)
    dA0 = D - h
    out = []
    for t in range(1, h // 2 + 1):
        if not ((A >> t) & 1 and (A >> (D - t)) & 1):
            continue
        nvars = h // 2 - t
        # coefficient of G at s as (mask,const)
        # precompute for s in [t,h-t]
        gc = {}
        for s in range(t, h - t + 1):
            ss = s if s <= h // 2 else h - s
            if ss == t:
                gc[s] = (0, 1)
            else:
                gc[s] = (1 << (ss - (t + 1)), 0)
        piv = {}
        rank = 0
        inc = False
        e_star = None
        nrows = 0
        for e in range(t, D - t + 1):
            if (A >> e) & 1:
                continue
            nrows += 1
            mask = 0; cst = 0
            lo = max(0, e - (h - t))     # i >= e-(h-t) so that e-i <= h-t
            hi = min(e, dA0, e - t)      # i <= e-t so that e-i >= t
            # iterate set bits of A0 in [lo,hi]
            for i in range(lo, hi + 1):
                if (A0 >> i) & 1:
                    mm, cc = gc[e - i]
                    mask ^= mm; cst ^= cc
            mm, rr = mask, cst
            while mm:
                p = mm.bit_length() - 1
                if p in piv:
                    pm, pr = piv[p]
                    mm ^= pm; rr ^= pr
                else:
                    piv[p] = (mm, rr)
                    rank += 1
                    break
            else:
                if rr:
                    inc = True; e_star = e; break
        out.append(Case(m=m, D=D, h=h, t=t, nvars=nvars, e_star=e_star, rank=rank,
                        inc=inc, nrows=nrows))
    return out

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    N = hi * 30 + 10000
    ps = list(sp.primerange(3, N))
    # build A for m=9
    A = 0
    for p in ps[:8]:
        A |= 1 << ((p - 3) // 2)
    t0 = time.time()
    ehist = Counter(); deltahist = Counter(); allcases = []
    ncons = 0
    for m in range(9, hi + 1):
        if m > 9:
            A |= 1 << ((ps[m - 2] - 3) // 2)   # add (m-1)-th prime >=3
        if m < lo:
            continue
        cs = analyze_m(m, A)
        for c in cs:
            allcases.append(c)
            if not c.inc:
                ncons += 1
                print("CONSISTENT", c.m, c.t, c.h, c.nvars, c.rank)
            else:
                ehist[c.e_star] += 1
                deltahist[c.e_star - c.t] += 1
        if m % 200 == 0:
            print("done m", m, "time", round(time.time() - t0, 1), "cases", len(allcases),
                  "max e*", max(ehist) if ehist else None, flush=True)
    print("cases", len(allcases), "consistent", ncons)
    print("e* hist", dict(sorted(ehist.items())))
    print("delta hist", dict(sorted(deltahist.items())))
    print("max delta", max(deltahist) if deltahist else None)
    # per m max delta and identify records
    bym = {}
    for c in allcases:
        if c.inc:
            bym.setdefault(c.m, []).append(c.e_star - c.t)
    rec = []
    best = -1
    for m in sorted(bym):
        md = max(bym[m])
        if md > best:
            best = md; rec.append((m, md, bym[m]))
    print("record max delta per m:", rec)
