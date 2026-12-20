"""Explicit witnesses for critical-bit flips (candidate arithmetic lemmas fail)."""
import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir12')
from core import *

def rowspace(h, H, N, b):
    return quotient_rows(h, H, N, b)

def nullspace(h, H, N, b, pat=None):
    """kernel of equations at zero positions of pat (default b), variables x_0..x_m."""
    if pat is None: pat = b
    rows = rowspace(h, H, N, pat)
    m = h // 2
    eqs = [rows[n] for n in range(N + 1) if pat[n] == 0]
    # elimination: reduced row echelon style, store pivots
    basis = {}
    for x in eqs:
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    # back-substitute to reduced form
    for p in sorted(basis):
        for q in list(basis):
            if q != p and ((basis[q] >> p) & 1):
                basis[q] ^= basis[p]
    piv = set(basis)
    free = [j for j in range(m + 1) if j not in piv]
    sols = []
    for f in free:
        x = 1 << f
        for p, r in basis.items():
            # r has pivot p and other free coeffs; equation x_p + sum_free = 0
            if (r & x).bit_count() & 1:
                x |= 1 << p
        sols.append(x)
    return sols, basis

def poly_from_bits(x, h):
    return x

if __name__ == '__main__':
    Nabs = 200
    a = a_seq(Nabs)
    # cases: (h, flip position, H witness from flipscan)
    cases = [(22, 42, 0x527f25), (22, 43, 0x405d01), (22, 44, 0x405d01),
             (24, 42, 0x1ae6ceb), (24, 43, 0x1c19307),
             (26, 43, 0x7c6ab1f),
             (28, 45, 0x1d51b157), (28, 46, 0x19ea0af3), (28, 56, 0x1169b2d1),
             (16, 30, None), (16, 31, None), (16, 32, None)]
    for (h, p, H) in cases:
        m = h // 2
        N = 2 * h
        b = a[:N + 1]
        b[p] ^= 1
        if H is None:
            # find a bad H for this pattern
            found = None
            for cand in all_H(h):
                sols, _ = nullspace(h, cand, N, b)
                if len(sols) > 1:
                    found = (cand, sols); break
            if found is None:
                print('h',h,'p',p,'no bad H?'); continue
            H, sols = found
        else:
            sols, _ = nullspace(h, H, N, b)
        print('='*70)
        print('h', h, 'flip n=', p, ' 2n+3:', 2*p+3, 'old a= %d new b=%d' % (a[p], b[p]),
              'H=', hex(H), 'nullity=', len(sols))
        # first failure of each non-H solution
        for v in sols:
            # G coefficients g_i, i=0..h
            g = [0] * (h + 1)
            for i in range(m + 1):
                bit = (v >> i) & 1
                if bit:
                    g[i] ^= 1
                    if h - i != i:
                        g[h - i] ^= 1
            G = sum(bit << i for i, bit in enumerate(g))
            if G == 0 or G == H: continue
            # compute W of (H,G) under pattern b: first n with b[n]=0 and E_n=1
            rows = rowspace(h, H, N, b)
            first = None
            for n in range(N + 1):
                if b[n] == 0 and ((rows[n] & v).bit_count() & 1):
                    first = n; break
            print('   G=', hex(G), 'G==H?', G==H, 'first violation n=', first,
                  ' 2n+3=', None if first is None else 2*first+3)
        print('   last bits b[2h-2..2h] =', [b[N-2], b[N-1], b[N]],
              ' -> integers', [4*h-1, 4*h+1, 4*h+3])
