"""Full Toeplitz+Hankel operator L (indices 0..D) vs M, and Fourier quantities."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *

print(" m  D  n  h nullM rankL nullL  note")
for m in range(8, 31):
    S = S_of_m(m)
    D, rowsM = matrix_M(S)
    n = len(S)
    A = poly_from_set(S)
    Sset = set(S)
    h = pdeg(pgcd(A, prev(A, D)))
    # full L: rows k=0..D, cols p=0..D
    rowsL = []
    for k in range(0, D + 1):
        r = 0
        for p in range(0, D + 1):
            if ((p - k in Sset) ^ (p + k in Sset)):
                r |= 1 << p
        rowsL.append(r)
    rL = rank(rowsL)
    print("%3d %3d %3d %3d %5d %5d %5d" % (m, D, n, h, nullity(rowsM, n), rL, (D + 1) - rL))
