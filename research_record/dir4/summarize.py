import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import *

ps_all = prime_list(120)
for m in list(range(10, 46)) + [50, 60, 70, 80, 100, 120]:
    # primeSet m = Nat.nth Prime on Ico 1 m = first m-1 odd primes
    ps = ps_all[1:m]
    A = A_for_primes(ps)
    L = (ps[-1] - 3) // 2
    assert deg(A) == L
    Ar = reverse_n(A, L + 1)
    H = gcd(A, Ar)
    h = deg(H)
    A0 = div_exact(A, H)
    D = deg(A0)
    c = bits(A0)
    # a_n = 1 iff n is in exponents
    a_exp = set((p - 3) // 2 for p in ps)
    zeros_comp = sum(1 for n in range(D + 1) if n not in a_exp and n not in c)
    ones_prime = sum(1 for n in range(D + 1) if n in a_exp and n in c)
    ones_comp = sum(1 for n in range(D + 1) if n not in a_exp and n in c)
    zeros_prime = sum(1 for n in range(D + 1) if n in a_exp and n not in c)
    T = order_x(H) if h <= 12 else '?'
    print(f"m={m:3d} p={ps[-1]:4d} L={L:4d} h={h:2d} D={D:4d} wt(A0)={len(c):4d} T={T} "
          f"c@comp1={ones_comp:4d} c@prime1={ones_prime:4d} c@prime0={zeros_prime:4d}")
    if m in (10, 15, 24):
        print("   Hbits=", hex(H), "Hexp=", bits(H))
        print("   A0bits=", hex(A0))
        print("   c first 80 bits=", ''.join('1' if i in c else '0' for i in range(min(D+1, 80))))
