"""Check the identity nullity(L) = floor(deg gcd(A,A*)/2)+1 for random A,
and the formula dim(W_N cap P_D) = floor(h/2)+1 for N=2D+1."""
import sys, random

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *
from probe_basic import cyclic_map_rows


def full_L_nullity(A, D):
    rows = []
    for k in range(D + 1):
        r = 0
        for p in range(D + 1):
            t1 = 1 if (p - k >= 0 and ((A >> (p - k)) & 1)) else 0
            t2 = 1 if (p + k <= D and ((A >> (p + k)) & 1)) else 0
            if t1 ^ t2:
                r ^= 1 << p
        rows.append(r)
    return nullity(rows, D + 1)


rng = random.Random(7)
bad = 0
for D in range(3, 13):
    for _ in range(30):
        A = 1 | (rng.getrandbits(D) << 1)
        h = pdeg(pgcd(A, prev(A, D)))
        nL = full_L_nullity(A, D)
        if nL != h // 2 + 1:
            bad += 1
            print('MISMATCH L', D, pstr(A), h, nL)
print('full-L identity random test: %d mismatches' % bad)

# W_N cap P_D identity for random A, N=2D+1
bad2 = 0
for D in range(3, 10):
    N = 2 * D + 1
    for _ in range(10):
        A = 1 | (rng.getrandbits(D) << 1)
        h = pdeg(pgcd(A, prev(A, D)))
        crows = cyclic_map_rows(A, N, D)
        wb = nullspace_basis(crows, N)
        proj = [w >> (D + 1) for w in wb]
        dimint = len(wb) - rank(proj)
        if dimint != h // 2 + 1:
            bad2 += 1
            print('MISMATCH W', D, pstr(A), h, dimint)
print('W_N cap P_D identity random test: %d mismatches' % bad2)


# validate the two subspaces coincide (not just dimension)
def poly_recip_kernel_basis(A, D):
    """basis of {V deg<=D : A V^* + A^* V=0}: A0 * symmetric G, dim floor(h/2)+1."""
    As = prev(A, D)
    H = pgcd(A, As)
    h = pdeg(H)
    A0 = pdivmod(A, H)[0]
    bas = []
    for i in range(0, (h // 2) + 1):
        G = (1 << i) | (1 << (h - i))
        if i == h - i:
            G = 1 << i
        bas.append(pmul(A0, G))
    return bas

for D in range(3, 10):
    N = 2 * D + 1
    A = 1 | (rng.getrandbits(D) << 1)
    kb = poly_recip_kernel_basis(A, D)
    # membership of W_N cap P_D: take basis from direct intersection
    crows = cyclic_map_rows(A, N, D)
    # solve crows V =0 together with v_{D+1..N-1}=0
    extra = []
    for j in range(D + 1, N):
        extra.append(1 << j)
    inter = nullspace_basis(crows + extra, N)
    # compare spans
    from gf2 import gauss_basis
    assert gauss_basis([x for x in inter if x]) == gauss_basis([pmod(x, 1 << N) for x in kb if pmod(x,1<<N)]), (D, pstr(A), inter, kb)
print('subspace equality W_N cap P_D = {A0 G: G symmetric, deg G<=h}: ok')
