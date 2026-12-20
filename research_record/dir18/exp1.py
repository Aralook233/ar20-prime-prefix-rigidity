from gf2 import S_of_m, prime_list
from lib18 import *

pr = prime_list()
print("m D t h degg n P_ok  gap")
for m in range(9, 201):
    S = S_of_m(m); D = max(S); n = len(S)
    t = (pr[m] - 3)//2
    h = t - D
    A = A_of_S(S); Ar = polyrev(A, D)
    g = polygcd(A, Ar); degg = g.bit_length() - 1
    ok, rk, _ = P_holds(S, t, D)
    print(m, D, t, h, degg, n, ok, pr[m]-pr[m-1])
