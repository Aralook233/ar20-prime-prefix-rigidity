"""Beam B no-go summary: g=1 cases, admissible g-divisible H, weight-2 examples."""
from gf2 import S_of_m, prime_list, rank_rows
from lib18 import *

pr = prime_list()

print("=== actual prefixes m=30..200 with g=1 ===")
g1 = []
mindim = (10**9, None)
for m in range(30, 201):
    S = S_of_m(m); D = max(S); n = len(S)
    h = (pr[m]-pr[m-1])//2; t = D+h
    E = set(t-q for q in S if 1 <= t-q <= D)
    A = A_of_S(S); Ar = polyrev(A, D); dg = polygcd(A, Ar).bit_length()-1
    if dg == 0: g1.append(m)
    if len(E)-dg < mindim[0]: mindim = (len(E)-dg, m)
print("count", len(g1), "of 171")
print(g1)
print("min over m of |E|-deg g (lower bound on dim of g-divisible admissible H space):", mindim)
print()
print("=== weight-2 basis H_k=x^(D-k)+x^(D+k) with k in E and g|H_k ===")
for m in [30, 34, 35, 50, 60]:
    S = S_of_m(m); D = max(S); h = (pr[m]-pr[m-1])//2; t = D+h
    E = sorted(set(t-q for q in S if 1 <= t-q <= D))
    A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar)
    ok = [k for k in E if polydivmod((1 << (D-k)) ^ (1 << (D+k)), g)[1] == 0]
    print(f"m={m} D={D} deg g={g.bit_length()-1} |E|={len(E)} count={len(ok)} first={ok[:8]}")
print()
print("=== m=32: g=1, every admissible H is in image of full operator L ===")
m = 32; S = S_of_m(m); D = max(S); n = len(S); h = (pr[m]-pr[m-1])//2; t = D+h
E = sorted(set(t-q for q in S if 1 <= t-q <= D))
A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar)
print("D", D, "n", n, "h", h, "g", g, "|E|", len(E))
print("E", E)
k = E[0]
H = (1 << (D-k)) | (1 << (D+k))
print("take k", k, "H support", [D-k, D+k], "g|H", polydivmod(H, g)[1] == 0)
print("(H is admissible by construction, H_D=0, symmetric.)")
