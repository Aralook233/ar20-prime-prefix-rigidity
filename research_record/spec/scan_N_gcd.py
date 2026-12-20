"""Scan deg gcd(A, x^N-1) (number of Nth roots of unity that are roots of A)
against the true nullity of M, for odd N from 1 to 4D+1."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *

print(" m   D nullM   N in [2D+1,4D+1] with deg gcd == nullM   (first 20)  ; works with N=2D+1?")
for m in range(8, 21):
    S = S_of_m(m)
    D = max(S)
    A = poly_from_set(S)
    _, rows = matrix_M(S)
    nm = nullity(rows, len(S))
    works = []
    for N in range(2 * D + 1, 4 * D + 2, 2):
        if pdeg(pgcd(A, (1 << N) | 1)) == nm:
            works.append(N)
    print("%2d %3d %5d   %s   ; %s" % (m, D, nm, works[:20], (2 * D + 1) in works))
