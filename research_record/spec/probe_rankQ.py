"""Rank of the integer 0/1 matrix M over Q versus over F2 (exact Fractions)."""
import sys
from fractions import Fraction

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def rank_Q(rows, ncols):
    # rows: list of lists of ints
    a = [[Fraction(x) for x in r] for r in rows]
    rank = 0
    nrows = len(a)
    for col in range(ncols):
        piv = None
        for i in range(rank, nrows):
            if a[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        pv = a[rank][col]
        for i in range(nrows):
            if i != rank and a[i][col] != 0:
                f = a[i][col] / pv
                for j in range(col, ncols):
                    a[i][j] -= f * a[rank][j]
        rank += 1
    return rank


def M_int(S):
    Sset = set(S)
    D = max(S)
    rows = []
    for k in range(1, D + 1):
        r = [0] * len(S)
        for i, p in enumerate(S):
            r[i] = (1 if (p - k) in Sset else 0) + (1 if (p + k) in Sset else 0)
        rows.append(r)
    return rows


if __name__ == '__main__':
    print(" m   n   D  nullF2 rankQ nullQ")
    for m in range(8, 21):
        S = S_of_m(m)
        n = len(S)
        D = max(S)
        _, rows = matrix_M(S)
        rQ = rank_Q(M_int(S), n)
        print("%2d %3d %3d %6d %5d %5d" % (m, n, D, nullity(rows, n), rQ, n - rQ))
