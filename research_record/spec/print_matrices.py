"""Print explicit M matrices for m=8,9,10 and kernel bases."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def show(m):
    S = S_of_m(m)
    D, rows = matrix_M(S)
    n = len(S)
    A = poly_from_set(S)
    h = pdeg(pgcd(A, prev(A, D)))
    print("=" * 70)
    print("m=%d  S=%s  D=%d n=%d h=%d A=%s" % (m, S, D, n, h, pstr(A)))
    print("M is %d x %d, columns p=%s, rows k=1..%d :" % (D, n, S, D))
    for j, k in enumerate(range(1, D + 1)):
        ent = [1 if (rows[j] >> i) & 1 else 0 for i in range(n)]
        print("k=%2d : " % k + " ".join("." if x == 0 else "1" for x in ent), "  wt=%d" % sum(ent))
    nb = nullspace_basis(rows, n)
    print("rank=%d nullity=%d" % (rank(rows), len(nb)))
    for v in nb:
        print("  kernel vector support:", [S[i] for i in range(n) if (v >> i) & 1])
    print("  all-ones in kernel:", all(bin(rows[j] & ((1 << n) - 1)).count('1') % 2 == 0 for j in range(D)))
    return S, D, rows, nb


for m in [8, 9, 10, 11]:
    show(m)
