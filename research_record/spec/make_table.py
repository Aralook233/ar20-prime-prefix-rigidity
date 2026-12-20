"""Assemble the main table of actual m and the candidate spectral quantities."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *
from cyc_analyze import analyze

print(" m  n  D   h | nullM | fl(h/2)+1 | degG_n | degG_2D+1 | dimCyc_2D+1 | zeroCosets_2D+1")
for m in range(8, 21):
    S = S_of_m(m)
    n = len(S)
    D = max(S)
    A = poly_from_set(S)
    _, rows = matrix_M(S)
    nm = nullity(rows, n)
    h = pdeg(pgcd(A, prev(A, D)))
    dn = pdeg(pgcd(A, (1 << n) | 1))
    N = 2 * D + 1
    info = analyze(N, A)
    print("%2d %2d %2d %3d | %5d | %9d | %6d | %9d | %11d | %16d" % (
        m, n, D, h, nm, h // 2 + 1, dn, info['deg_gcd'], info['dim'], info['nzero_cosets']))
