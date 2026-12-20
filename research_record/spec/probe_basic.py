"""Basic data for the d_k Toeplitz+Hankel matrix and several spectral quantities."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *

NM = 22


def tau_vec(v, N):
    """coefficient vector of V(x^-1) mod (x^N-1): index i -> -i mod N."""
    r = 0
    for i in range(N):
        if (v >> i) & 1:
            r |= 1 << ((-i) % N)
    return r


def cyclic_map_rows(A, N, D):
    """rows of the F2-linear map v (N coeffs) |-> A*tau(V)+tau(A)*V mod x^N-1.

    tau is x -> x^-1 in R_N.  A is embedded in R_N.  Returns list of row bit
    masks (row j = j-th output coefficient as a linear form in v)."""
    At = tau_vec(A, N)
    # output w = A*tau(V) + At*V in R_N.  Build columns: for each basis V=e_i.
    # Then transpose to rows.
    cols = []
    for i in range(N):
        V = 1 << i
        tV = tau_vec(V, N)
        w = 0
        # multiply A * tV  mod x^N-1
        for k in range(N):
            if (tV >> k) & 1:
                w ^= rot(A, k, N)
        for k in range(N):
            if (V >> k) & 1:
                w ^= rot(At, k, N)
        cols.append(w)
    rows = [0] * N
    for i, c in enumerate(cols):
        for j in range(N):
            if (c >> j) & 1:
                rows[j] |= 1 << i
    return rows


def rot(p, k, N):
    """x^k p mod (x^N-1), for p a bit mask of length N."""
    k %= N
    mask = (1 << N) - 1
    return ((p << k) | (p >> (N - k))) & mask


def main():
    print("m  n  D  h  null  d_n  isSpan  | N=2D+1: gcdA_xN  cycN  dim(WN&P_D)  floor(h/2)+1")
    for m in range(8, NM + 1):
        S = S_of_m(m)
        D, rows = matrix_M(S)
        n = len(S)
        A = poly_from_set(S)
        h = pdeg(pgcd(A, prev(A, D)))
        nk = nullity(rows, n)
        d_n = pdeg(pgcd(A, (1 << n) | 1))  # x^n - 1 = x^n + 1
        ok, nb = kernel_span_is_one(S, rows)
        N = 2 * D + 1
        xN1 = (1 << N) | 1
        gAN = pdeg(pgcd(A, xN1))
        crows = cyclic_map_rows(A, N, D)
        cycN = nullity(crows, N)
        # W_N basis
        wb = nullspace_basis(crows, N)
        # intersection with P_D: projection onto coords > D
        proj = []
        for w in wb:
            proj.append(w >> (D + 1))
        dimint = len(wb) - rank(proj)
        print("%2d %2d %2d %2d %5d %4d %6s  | %9d %6d %8d %8d" % (
            m, n, D, h, nk, d_n, str(ok), gAN, cycN, dimint, h // 2 + 1))
        if m == 8:
            for v in nb:
                print("   m=8 kernel vector (S-index bits):", bin(v), "support", [S[i] for i in range(n) if (v >> i) & 1])
            print("   m=8 S:", S)


if __name__ == '__main__':
    main()
