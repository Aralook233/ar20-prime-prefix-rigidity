"""Test the periodicity+evenness relaxation of the recurrence-filter problem.

For each period T we look for a nonzero even T-periodic block R with R[0]=0
such that E=A_m * (R/(1+X^T)) has zero coefficients at all composite
positions n<=N.  This forgets the requirements R=G Q with Q=(X^T+1)/H and
Q | R, so a null vector here is only an obstruction to an overly broad proof.
"""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import prime_list


def solve_null(rows, nvars):
    """Return pivot rows / nullity for homogeneous system (integer bitmasks)."""
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv:
                r ^= piv[p]
            else:
                piv[p] = r
                break
    return nvars - len(piv), piv


def rank_rows(rows, nvars):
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


ps = prime_list(200)
# m is AR20 parameter; use first m-1 odd primes
for m in (10, 11, 15, 24, 30, 31, 34, 42, 60, 100):
    pm = ps[m - 1]
    L = (pm - 3) // 2
    isone = set((p - 3) // 2 for p in ps[1:m])
    print(f"m={m} pm={pm} L={L}")
    for T in range(1, min(33, L + 2)):
        # variables v[1],...,v[floor(T/2)]; v[T-k]=v[k]; v0=0
        nv = T // 2
        if nv == 0:
            continue
        # equations for composite n with 0<=n<=L (E_n at n=0 is zero anyway)
        rows = []
        for n in range(L + 1):
            if n in isone:
                continue
            row = 0
            # e_n = sum_{j=1..n, j in isone} v[(n-j) mod T]
            for j in isone:
                if j > n:
                    continue
                k = (n - j) % T
                if k == 0:
                    continue
                idx = min(k, T - k) - 1
                assert 0 <= idx < nv
                row ^= 1 << idx
            if row:
                rows.append(row)
        null = nv - rank_rows(rows, nv)
        if null:
            print(f"   T={T:2d}: nonzero even relaxation, nullity={null}")
