"""Boolean/algebraic analysis of fixed row minors D_R(H).

For a fixed m-row set R, D_R(H) = det of the m x m matrix on columns 1..m
(row n, column j: coefficient of x_j in row[n]) = 1 iff R is a basis for H.
(Since H_0=1, a rank-m R has kernel <H>, and dropping column 0 is
nonsingular.)

We compute the truth table of D_R over all H (H = mask in 0..2^m-1), its
algebraic normal form degree, and try to factor it in the Boolean ring as a
product of AFFINE LINEAR forms (i.e. D_R !=0 iff all factors !=0).
"""
import sys, json, random, time, itertools
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def tt_for_basis(perH, R, m):
    tt = 0
    for i, rows in enumerate(perH):
        basis = {}
        rk = 0
        for n in R:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                b = basis.get(p)
                if b is None:
                    basis[p] = x
                    rk += 1
                    break
                x ^= b
        if rk == m:
            tt |= 1 << i
    return tt

def anf(tt, m):
    n = 1 << m
    a = [(tt >> i) & 1 for i in range(n)]
    for i in range(m):
        step = 1 << i
        for x in range(n):
            if x & step:
                a[x] ^= a[x ^ step]
    return a

def anf_degree(tt, m):
    a = anf(tt, m)
    deg = 0
    for x, c in enumerate(a):
        if c:
            deg = max(deg, x.bit_count())
    return deg

def affine_hyperplane_mask(lc, m):
    """bitmask over H=0..2^m-1 where parity(lc & (1|(H<<1))) == 1.
    lc: bit0 = constant, bit(i+1)=coeff of H_i (i=0..m-1)."""
    n = 1 << m
    mask = 0
    for x in range(n):
        v = lc & 1
        y = (lc >> 1) & x
        v ^= y.bit_count() & 1
        if v:
            mask |= 1 << x
    return mask

def factor_linear(tt, m):
    """Greedy hyperplane-cover factorization in the Boolean ring.

    A Boolean factor l (affine linear) with l=0 on a hyperplane hyp means
    tt = l * g pointwise where g = tt on complement, arbitrary on hyp.  We
    choose g = tt | hyp (i.e. 1 on hyp) so zeros(g) = zeros(tt) \\ hyp.
    Returns (factors, residual): tt = (AND of factors) * residual pointwise;
    a factor is returned as its 0-hyperplane form lc; the actual factor is
    (1 + lc) (it is 1 off hyp, 0 on hyp).
    """
    n = 1 << m
    full = (1 << n) - 1
    cur = tt
    factors = []
    # affine forms lc: 1..2^(m+1)-1 ; hyp = {lc=1}
    forms = [lc for lc in range(1, 1 << (m + 1))]
    hypmasks = {lc: affine_hyperplane_mask(lc, m) for lc in forms}
    while cur != full:
        found = None
        for lc in forms:
            hyp = hypmasks[lc]
            if cur & hyp == 0:
                found = lc
                break
        if found is None:
            break
        factors.append(found)
        cur |= hypmasks[found]
    return factors, cur

def describe(lc, m):
    # factor is 1 + lc: equals 1 where lc=0, vanishes where lc=1
    terms = ['1']
    if not (lc & 1):
        terms.append('1')  # lc has constant 0 -> 1+lc has constant 1
    # print both forms
    l = []
    if lc & 1:
        l.append('1')
    for i in range(m):
        if (lc >> (i + 1)) & 1:
            l.append(f'H{i+1}')
    base = ' + '.join(l) if l else '0'
    return f'1+({base})'

if __name__ == '__main__':
    specs = sys.argv[1:] or ['12:56']
    for spec in specs:
        h, N = map(int, spec.split(':'))
        m = h // 2
        a = a_seq(N + 1)
        Z = [n for n in range(N + 1) if a[n] == 0]
        allH = list(all_H(h))
        perH = [rows_for(h, H, N, a) for H in allH]
        nH = len(allH)
        # greedy bases + their frequencies
        freq = {}
        for rows in perH:
            basis = {}; R = []
            for n in Z:
                x = rows[n]
                while x:
                    p = x.bit_length() - 1
                    b = basis.get(p)
                    if b is None:
                        basis[p] = x; R.append(n); break
                    x ^= b
            freq[tuple(R)] = freq.get(tuple(R), 0) + 1
        cand = sorted(freq, key=lambda k: -freq[k])
        print(f"=== h={h} N={N} m={m} Hcount={nH} z={len(Z)} distinct greedy bases={len(freq)}")
        full = (1 << nH) - 1
        for R in cand[:12]:
            tt = tt_for_basis(perH, R, m)
            deg = anf_degree(tt, m)
            facs, cur = factor_linear(tt, m)
            print(f" R={list(R)} freq={freq[R]} coverage={tt.bit_count()} ANFdeg={deg} "
                  f"n_hyperplane_factors={len(facs)} residual_weight={cur.bit_count()} "
                  f"residual_is_one={cur == full}")
            if cur != full:
                print(f"     residual ANFdeg={anf_degree(cur, m)}")
        # random bases
        rng = random.Random(1)
        for _ in range(5):
            R = tuple(sorted(rng.sample(Z, m)))
            tt = tt_for_basis(perH, R, m)
            if tt == 0:
                print(f" random R={list(R)} coverage=0")
                continue
            deg = anf_degree(tt, m)
            facs, cur = factor_linear(tt, m)
            print(f" random R={list(R)} coverage={tt.bit_count()} ANFdeg={deg} "
                  f"n_hyperplane_factors={len(facs)} residual_weight={cur.bit_count()} "
                  f"residual_is_one={cur == full}")
