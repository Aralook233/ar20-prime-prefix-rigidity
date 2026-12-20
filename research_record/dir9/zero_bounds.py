"""Quantitative zero statistics for u = 1/H, H = gcd(A_m, reverse(A_m)).

Only the inverse-kernel sequence u is a homogeneous linear recurrence of
order h with invertible transition.  This script records its period, weight,
zero count and maximal circular zero run for representative observed H.

Run from any directory with:
    py -3.12 zero_bounds.py
"""

import sys
import time

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import A_for_primes, deg, gcd, order_x, prime_list, reverse_n


# (h, first m in dir1/hvals_17000.txt having this h), for h <= 28.
REPRESENTATIVES = [
    (1, 9), (2, 10), (3, 11), (4, 15), (5, 61), (6, 34), (7, 89),
    (8, 60), (9, 67), (10, 24), (11, 779), (12, 800), (13, 189),
    (14, 352), (15, 899), (16, 1199), (17, 7693), (18, 414),
    (19, 4023), (20, 3848), (22, 866), (24, 6330), (28, 15398),
]


def inverse_coeffs(H, T):
    """First T coefficients of 1/H, using H(0)=1."""
    h = deg(H)
    hb = [(H >> i) & 1 for i in range(h + 1)]
    q = [0] * T
    q[0] = 1
    for n in range(1, T):
        s = 0
        for i in range(1, min(h, n) + 1):
            if hb[i]:
                s ^= q[n - i]
        q[n] = s
    return q


def max_circular_zero_run(words):
    run = best = 0
    for x in words + words:
        run = run + 1 if x == 0 else 0
        best = max(best, run)
    return min(best, len(words))


def main():
    primes = prime_list(16000)
    print(" h   m(rep)       T    wt(u)   #zeros  max_zero_run")
    for h, m in REPRESENTATIVES:
        A = A_for_primes(primes[1:m])  # first m-1 odd primes
        H = gcd(A, reverse_n(A, deg(A) + 1))
        assert deg(H) == h, (m, deg(H), h)
        t0 = time.time()
        T = order_x(H)
        q = inverse_coeffs(H, T)
        wt = sum(q)
        zr = max_circular_zero_run(q)
        assert zr == h - 1, (h, m, T, zr)
        print(f"{h:2d} {m:7d} {T:8d} {wt:8d} {T - wt:8d} {zr:12d}")
        print(f"    [elapsed {time.time() - t0:.2f}s]")


if __name__ == "__main__":
    main()
