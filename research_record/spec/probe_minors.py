"""Determinants/ranks of natural square submatrices of the Toeplitz+Hankel L."""
import sys
from fractions import Fraction

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def det2(rows, n):
    """determinant over F2 of an n x n bit matrix given as row ints."""
    a = rows[:]
    for i in range(n):
        piv = None
        for j in range(i, n):
            if (a[j] >> i) & 1:
                piv = j
                break
        if piv is None:
            return 0
        a[i], a[piv] = a[piv], a[i]
        for j in range(i + 1, n):
            if (a[j] >> i) & 1:
                a[j] ^= a[i]
    return 1


def L_entry(A, D, k, p):
    v = 0
    if 0 <= p - k and ((A >> (p - k)) & 1):
        v ^= 1
    if p + k <= D and ((A >> (p + k)) & 1):
        v ^= 1
    return v


print(" m   D   h  detL[1..D]  rankL[1..D]  detL[S,S]  n  nullM")
for m in range(8, 24):
    S = S_of_m(m)
    D = max(S)
    A = poly_from_set(S)
    h = pdeg(pgcd(A, prev(A, D)))
    # submatrix rows=cols=1..D
    rows = []
    for k in range(1, D + 1):
        r = 0
        for p in range(1, D + 1):
            if L_entry(A, D, k, p):
                r |= 1 << (p - 1)
        rows.append(r)
    dt = det2(rows, D)
    rk = rank(rows)
    # submatrix rows=cols=S
    rowsS = []
    for k in S:
        r = 0
        for j, p in enumerate(S):
            if L_entry(A, D, k, p):
                r |= 1 << j
        rowsS.append(r)
    dtS = det2(rowsS, len(S))
    _, rowsM = matrix_M(S)
    nm = nullity(rowsM, len(S))
    print("%2d %3d %3d %10d %11d %10d %3d %6d" % (m, D, h, dt, rk, dtS, len(S), nm))
