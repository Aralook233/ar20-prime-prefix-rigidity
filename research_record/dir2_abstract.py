"""Abstract test: does the low-side affine system become inconsistent for
ARBITRARY symmetric H (not necessarily a divisor of the actual prime poly),
using only the fixed low-degree prime pattern of A?

A_low[e] = 1 iff 2e+3 is prime (for e <= K).
Given symmetric H with H_0=1, H_h=1, define a_i = (A_low / H) formal series
coeffs.  Build the low-side equations (A0*G).coeff e = 0 for composite
2e+3 (A_low[e]=0) for t <= e <= K, for each t <= h//2.  Check consistency.
"""
import sys, itertools, random
import sympy as sp

K = 200
primes = set(int(p) for p in sp.primerange(3, 2 * K + 4))
Alow = [1 if (2 * e + 3) in primes else 0 for e in range(K + 1)]

def formal_div(H, h, K):
    a = [0] * (K + 1)
    for e in range(K + 1):
        s = Alow[e] if e < len(Alow) else 0
        for j in range(1, min(e, h) + 1):
            if (H >> j) & 1:
                s ^= a[e - j]
        a[e] = s
    return a

def solve_case(h, t, H, K=K, a=None):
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
                return ("INCONS", e, rank, nvars)
    return ("CONS", None, rank, nvars)

def enumerate_h(h, limit=None):
    free = h // 2  # coefficients h_1..h_{h//2} free; symmetric rest
    cnt = 0; incons = 0; cons_list = []
    for mask in range(1 << free):
        H = 1 | (1 << h)
        for i in range(1, free + 1):
            if (mask >> (i - 1)) & 1:
                H |= 1 << i
                if i != h - i:
                    H |= 1 << (h - i)
        a = formal_div(H, h, K)
        for t in range(1, h // 2 + 1):
            status, e, rank, nv = solve_case(h, t, H, K, a)
            cnt += 1
            if status == "CONS":
                cons_list.append((h, t, H, rank, nv))
            else:
                incons += 1
        if limit and cnt > limit:
            break
    return cnt, incons, cons_list

if __name__ == "__main__":
    print("Alow[:25] =", Alow[:25])
    total = 0; consistent = []
    for h in range(2, 21):
        cnt, inc, cons = enumerate_h(h)
        total += cnt; consistent += cons
        print("h=%d: cases %d inconsistent %d consistent %d" % (h, cnt, inc, len(cons)))
        if cons:
            for x in cons[:10]:
                print("   CONSISTENT h=%d t=%d H=%s rank=%d nvars=%d" % (x[0], x[1], bin(x[2]), x[3], x[4]))
    print("TOTAL", total, "consistent", len(consistent))

