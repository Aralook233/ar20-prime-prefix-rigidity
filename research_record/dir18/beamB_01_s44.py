from gf2 import S_of_m, prime_list, rank_rows
from lib18 import *

S44 = [0,1,2,4,5,7,8,13,14,17,19,20,22,25,28,29,32,34,35,38,40,47,49,50,52,53,
       55,62,64,67,68,73,74,77,80,82,83,85,88,89,94,95,97,98]
D = 98; t = 115
A = A_of_S(S44); Ar = polyrev(A, D); g = polygcd(A, Ar); hg = g.bit_length()-1
print("S44 n", len(S44), "D", D, "gdeg", hg)
print("g", bin(g))
w = [49,50,52,53]
V = sum(1 << p for p in w)
Vr = polyrev(V, D)
H = polymul(A, Vr) ^ polymul(Ar, V)
print("H deg", H.bit_length()-1, "H wt", bin(H).count('1'), "g|H", polydivmod(H, g)[1]==0)
# H support
pos=[i for i in range(H.bit_length()) if H>>i&1]
print("H supp", pos)
print("D +- T:", sorted(set([D+ (k if k<D else 0) for k in []])))
print("T=supp F positive", [k for k in range(1,D+1) if H>>(D+k)&1])
# check w orthogonal B
posd = {q:i for i,q in enumerate(S44)}
print("F_w coeffs positive", [k for k in range(1,D+1) if H>>(D+k)&1])
# all T and E
E = sorted(set(t-q for q in S44 if 1<=t-q<=D))
print("E size", len(E))
print("T subset E?", set(k for k in range(1,D+1) if H>>(D+k)&1) <= set(E))
print("T", [k for k in range(1,D+1) if H>>(D+k)&1])
print("E", E)
