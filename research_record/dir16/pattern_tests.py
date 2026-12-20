"""Test simple structured candidate row sets against ALL H (h=20..30).

For each candidate R subset Z we report the number of H for which R spans
(rank m); 'all' would be a uniform row certificate.
"""
import sys, json, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def rank_mask(rows, R, m):
    basis = {}
    rk = 0
    for n in R:
        x = rows[n]
        while x:
            p = x.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = x; rk += 1; break
            x ^= b
    return rk == m

def isprime(x):
    if x < 2: return False
    i = 2
    while i * i <= x:
        if x % i == 0: return False
        i += 1
    return True

def factor_le(x, Q):
    for p in [3,5,7,11,13,17,19,23,29,31]:
        if p > Q: break
        if x % p == 0: return True
    return False

for spec in (sys.argv[1:] or ['20:56']):
    h, N = map(int, spec.split(':'))
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    allH = list(all_H(h))
    perH = [rows_for(h, H, N, a) for H in allH]
    nH = len(allH)
    print(f"=== h={h} N={N} m={m} z={len(Z)} Hcount={nH}", flush=True)
    cands = {}
    cands['first_m'] = Z[:m]
    cands['last_m'] = Z[-m:]
    cands['mod3'] = [n for n in Z if n % 3 == 0]
    cands['mod3_excl'] = [n for n in Z if n % 3 != 0]
    cands['Q11'] = [n for n in Z if factor_le(2*n+3, 11)]
    cands['Q7'] = [n for n in Z if factor_le(2*n+3, 7)]
    cands['n<=h'] = [n for n in Z if n <= h]
    cands['n>h'] = [n for n in Z if n > h]
    cands['even_n'] = [n for n in Z if n % 2 == 0]
    cands['odd_n'] = [n for n in Z if n % 2 == 1]
    for name, R in cands.items():
        good = 0
        for rows in perH:
            if rank_mask(rows, R, m):
                good += 1
        print(f"  {name:10s} size={len(R):2d} spans {good}/{nH}"
              + ("  <-- UNIFORM" if good == nH else ""), flush=True)
