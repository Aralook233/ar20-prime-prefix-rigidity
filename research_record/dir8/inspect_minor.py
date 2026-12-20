"""Inspect Boolean ANF of a chosen d x d minor of M(H) for even h.

Usage: inspect_minor.py h N  r0,r1,...  c0,c1,...
"""
import sys, itertools
import sympy as sp
from numeric_minor_cover import aval, M_numeric, bitmask_row, det_parity

def zero_positions(N):
    return [n for n in range(N+1) if aval(n)==0]

def anf(truth, d):
    # truth: list of length 2^d indexed by mask (variables x_0..x_{d-1} allowed exponents h1..hd?)
    # returns dict monomial_mask -> coeff, using mobius transform
    f = truth[:]
    for i in range(d):
        for m in range(1<<d):
            if (m>>i)&1:
                f[m] ^= f[m ^ (1<<i)]
    return {m: f[m] for m in range(1<<d) if f[m]}

def mono_str(m, d):
    if m == 0: return '1'
    return '*'.join('h%d'%(i+1) for i in range(d) if (m>>i)&1)

if __name__ == '__main__':
    h = int(sys.argv[1]); N = int(sys.argv[2])
    rs = tuple(int(x) for x in sys.argv[3].split(','))
    cs = tuple(int(x) for x in sys.argv[4].split(','))
    d = h//2
    zp = zero_positions(N)
    print('zero positions:', zp)
    print('selected n:', [zp[r] for r in rs], 'columns(free g indices):', cs, flush=True)
    pts = list(range(1<<d))
    Ms = {H: M_numeric(h,N,H) for H in pts}
    truth = []
    for H in pts:
        mat = [bitmask_row([Ms[H][r][c] for c in cs]) for r in rs]
        truth.append(det_parity(mat))
    print('truth table', truth)
    print('all nonzero:', all(truth))
    a = anf(truth, d)
    print('ANF terms:', len(a))
    terms = sorted(a)
    for m in terms[:200]:
        print('  ', mono_str(m,d))
    # print degrees
    print('degrees:', sorted(set(bin(m).count('1') for m in terms)))
