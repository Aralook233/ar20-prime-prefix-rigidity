"""Rank of the composite-position parity checks on the proper G-space."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import *


def rank_cols(rows, ncols):
    """Rank of binary matrix given as list of integer row bitmasks."""
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv:
                r ^= piv[p]
            else:
                piv[p] = r
                break
    return len(piv)


def main():
    ps_all = prime_list(160)
    for m in range(10, 121):
        ps = ps_all[1:m]
        A = A_for_primes(ps)
        p = ps[-1]
        L = (p - 3) // 2
        H = gcd(A, reverse_n(A, L + 1))
        h = deg(H)
        if h <= 1 or h > 12:
            continue
        A0 = div_exact(A, H)
        # independent g positions: i=1..h-1 paired with h-i (one bit per orbit)
        inds = []
        for i in range(1, h):
            j = h - i
            if i < j or i == j:
                inds.append(i)
        k = len(inds)
        # column c is E=A0 * (X^i + X^(h-i)) (or X^(h/2))
        cols = []
        for i in inds:
            G = (1 << i)
            if i != h - i:
                G ^= 1 << (h - i)
            cols.append(mul(A0, G))
        prime_pos = set((q - 3) // 2 for q in ps)
        rows = []
        ncomp = 0
        for n in range(L):
            if n in prime_pos:
                continue
            ncomp += 1
            row = 0
            for c, E in enumerate(cols):
                if (E >> n) & 1:
                    row ^= 1 << c
            if row:
                rows.append(row)
        rk = rank_cols(rows, k)
        print(f"m={m:3d} h={h:2d} k={k} #comp={ncomp} rank={rk} nullity={k-rk}")


if __name__ == '__main__':
    main()
