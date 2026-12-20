"""Coefficient-propagation audit for actual AR20 H.

For a minimal counterexample h is even and gcd(H,G)=1.  A proper G is
X^t G0 with G0 symmetric about d=h-2t, constant/top coefficient 1.  At every
shifted composite position the coefficient of A0*G0 gives a linear equation.
This script adds those equations in increasing coefficient order and reports
how quickly each endpoint-surviving t becomes inconsistent.
"""
import sys, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import *

PS = prime_list(1000)
MAXM = 600
apoly = 0
records = []
t0 = time.time()
for m in range(9, MAXM + 1):
    # add the next odd prime p = PS[m-1] when increasing m
    p = PS[m-1]
    apoly ^= 1 << ((p - 3) // 2)
    if m < 10:
        continue
    L = (p - 3) // 2
    A = apoly
    Ar = reverse_n(A, L + 1)
    H = gcd(A, Ar)
    h = deg(H)
    if h == 0 or h & 1:
        continue
    A0 = div_exact(A, H)
    D = deg(A0)
    cset = set(bits(A0))
    # prime exponents a_k=1 iff exponent present in A (for shifted test use is_prime directly)
    ts = [t for t in range(1, h // 2 + 1)
          if is_prime(2 * t + 3) and is_prime(p - 2 * t)]
    for t in ts:
        d = h - 2 * t
        if d == 0:
            # G0=1, G=X^t, F=A0.  Earliest shifted-composite coefficient of A0.
            bad = next((k for k in range(1, D + 1)
                        if (not is_prime(2 * (k + t) + 3)) and (k in cset)), None)
            records.append((m, h, p, t, d, bad, D, 0))
            if bad is None:
                print("UNEXPECTED SURVIVOR", (m, h, p, t, d, bad, D, 0))
            continue
        nv = d // 2
        basis = {}
        first_bad = None
        n_eq = 0
        max_k = D + d
        for k in range(1, max_k + 1):
            if is_prime(2 * (k + t) + 3):
                continue
            # variable part and fixed part
            fixed = 0
            row = 0
            # i=0 gives c_k if k<=D
            if k <= D and (k in cset):
                fixed ^= 1
            # i=d gives c_{k-d}
            if k >= d and ((k - d) in cset):
                fixed ^= 1
            # 1 <= i <= d-1
            lo = max(1, k - D)
            hi = min(d - 1, k)
            for i in range(lo, hi + 1):
                if (k - i) not in cset:
                    continue
                j = min(i, d - i)
                # j is in 1..d/2
                row ^= 1 << (j - 1)
            aug = row | (fixed << nv)
            n_eq += 1
            # incremental GF2 elimination, highest pivot first
            while aug:
                piv = aug.bit_length() - 1
                if piv == nv:
                    first_bad = k
                    break
                if piv in basis:
                    aug ^= basis[piv]
                else:
                    basis[piv] = aug
                    break
            if first_bad is not None:
                break
        rec = (m, h, p, t, d, first_bad, n_eq, nv)
        records.append(rec)
        if first_bad is None:
            # should never occur for actual m in this range (finite check)
            print("UNEXPECTED SURVIVOR", rec)

print("elapsed", round(time.time() - t0, 2), "s; endpoint survivors audited", len(records))
from collections import Counter
hist = Counter(r[5] for r in records)
print("first-bad-k histogram (None means no contradiction yet):")
print(sorted(((('None' if k is None else k), v) for k, v in hist.items()), key=lambda z: (z[0] == 'None', z[0] if z[0] != 'None' else 0)))
for r in records[:20]:
    print("m,h,p,t,d,firstbad,neq,nv=", r)
print("largest firstbad:", sorted([r for r in records if r[5] is not None], key=lambda r: r[5], reverse=True)[:20])
