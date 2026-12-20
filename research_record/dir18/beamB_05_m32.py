"""m=32 explicit example: weight-2 admissible H has a preimage V not supported on S."""
from gf2 import S_of_m, prime_list
from lib18 import *

def solve_images(S, D, target):
    A = A_of_S(S); Ar = polyrev(A, D)
    cols = [polymul(A, 1 << (D-p)) ^ polymul(Ar, 1 << p) for p in range(D+1)]
    mask = (1 << (D+1)) - 1
    rows = []
    for j in range(2*D+1):
        r = 0
        for p in range(D+1):
            if (cols[p] >> j) & 1: r |= 1 << p
        if (target >> j) & 1: r |= 1 << (D+1)
        rows.append(r)
    basis = {}
    for r in rows:
        while r & mask:
            low = (r & mask).bit_length() - 1
            if low in basis: r ^= basis[low]
            else:
                basis[low] = r; break
        else:
            if (r >> (D+1)) & 1: return None
    for low in sorted(basis):
        for hi in basis:
            if hi > low and ((basis[hi] >> low) & 1): basis[hi] ^= basis[low]
    sol = 0
    for low in basis:
        if (basis[low] >> (D+1)) & 1: sol |= 1 << low
    out = 0
    for p in range(D+1):
        if (sol >> p) & 1: out ^= cols[p]
    assert out == target
    return sol

pr = prime_list(); m = 32
S = S_of_m(m); D = max(S); n = len(S); h = (pr[m]-pr[m-1])//2; t = D+h
E = sorted(set(t-q for q in S if 1 <= t-q <= D))
A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar)
print("m=32 D", D, "n", n, "h", h, "deg g", g.bit_length()-1, "|E|", len(E))
k = E[0]
H = (1 << (D-k)) | (1 << (D+k))
print("k", k, "H=x^(D-k)+x^(D+k) support", [D-k, D+k], "wt", H.bit_count(),
      "g|H", polydivmod(H, g)[1] == 0)
sol = solve_images(S, D, H)
print("preimage V exists:", sol is not None)
outp = [p for p in range(D+1) if sol>>p & 1 and p not in set(S)]
inp = [p for p in S if sol>>p & 1]
print("V weight", sol.bit_count(), "inside S", len(inp), "outside S", len(outp))
print("outside support", outp)
print("solution mod constant kernel (unique here since g=1): any preimage violates support S")
