"""Coset data for actual m, N = 2D+1 (the first odd N > 2D)."""
import sys

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *
from cyc_analyze import analyze, cyclic_nullity_direct

print(" m   D   N  nullM  degGcd  #cos  #self  #zeroCos  #zeros  pairsBothZero  dimCyc")
for m in range(8, 21):
    S = S_of_m(m)
    D = max(S)
    A = poly_from_set(S)
    _, rows = matrix_M(S)
    nm = nullity(rows, len(S))
    N = 2 * D + 1
    info = analyze(N, A)
    print("%2d %3d %3d %5d %7d %5d %6d %8d %7d %10d %7d" % (
        m, D, N, nm, info['deg_gcd'], info['nfactors'], info['self'],
        info['nzero_cosets'], sum(
            (1 if P['zero'] else 0) if P['self'] else sum(P['zero']) for P in info['pairs']),
        info['pairs_both_zero'], info['dim']))
