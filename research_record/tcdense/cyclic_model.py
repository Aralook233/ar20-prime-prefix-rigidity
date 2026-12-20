"""The natural residue-class / cyclic quotient of the dense endpoint.

M = 3*5*7*11 = 1155.  R = allowed residues mod M (|R| = 480),
F = forbidden residues (|F| = 675).  For a target residue T in R
(any true prime exponent t>55 has T=t mod M in R), the cyclic model has
variables w on R and imposes, for every k in Z/M with T-k in F,

    sum_{p in R} w_p ( [p+k in R] + [p-k in R] ) = 0       (over F2).

This is what one gets by replacing the truncated window [0,t) with the
cyclic group Z/M and remembering only residues.  We compute the rank of
this 480-column matrix for every T in R and identify its kernel.

Result: EVERY T in R gives rank 240, nullity 240.  The kernel is exactly
the space of functions on R invariant under the reflection

    rho(r) = 1152 - r   (mod 1155)      (= -3-r),

which preserves R and has 240 pairs and no fixed points.  Hence every
w satisfying the cyclic model satisfies w(r)=w(rho(r)); the cyclic quotient
is far from forcing w constant.  The finite-window boundary is essential.
"""
import sys

M = 3*5*7*11
Q = (3,5,7,11)
RQ = {q: (q-3)//2 for q in Q}

def ok(x):
    return all(x % q != RQ[q] for q in Q)

R = [x for x in range(M) if ok(x)]
IDX = {x:i for i,x in enumerate(R)}
RHO = lambda r: (1152 - r) % M

def rank(rows):
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length()-1
            if p in piv: r ^= piv[p]
            else:
                piv[p] = r; break
    return len(piv)

def rows_for_T(T):
    rows = []
    for k in range(1, M):
        if ok((T-k) % M):       # k not in B_res
            continue
        r = 0
        for p in R:
            j = IDX.get((p+k) % M)
            if j is not None: r ^= 1 << j
            j = IDX.get((p-k) % M)
            if j is not None: r ^= 1 << j
        rows.append(r)
    return rows

def invariant_basis():
    seen = set(); out = []
    for r in R:
        if r in seen: continue
        s = RHO(r); seen.add(r); seen.add(s)
        if s == r: out.append(1 << IDX[r])
        else: out.append((1 << IDX[r]) ^ (1 << IDX[s]))
    return out

if __name__ == '__main__':
    print('M', M, '|R|', len(R), '|F|', M-len(R))
    print('rho(r)=1152-r mod M preserves R:', all(ok(RHO(r)) for r in R))
    print('rho fixed points in R:', sum(1 for r in R if RHO(r)==r))
    inv = invariant_basis()
    print('dim of rho-invariant subspace:', len(inv))
    from collections import Counter
    rk = {}
    for T in R:
        rk[T] = rank(rows_for_T(T))
    print('rank distribution over all 480 admissible T:', Counter(rk.values()))
    T = 62
    rr = rows_for_T(T)
    print('T=62: #rows', len(rr), 'rank', rank(rr))
    print('rank(rows + invariant basis):', rank(rr + inv))
    print('=> invariant subspace is exactly the kernel; nullity', len(R)-rank(rr))
    # full cyclic rows (all k=1..M-1) for comparison
    allrows = []
    for k in range(1, M):
        r = 0
        for p in R:
            j = IDX.get((p+k) % M)
            if j is not None: r ^= 1 << j
            j = IDX.get((p-k) % M)
            if j is not None: r ^= 1 << j
        allrows.append(r)
    print('full cyclic row rank:', rank(allrows), 'nullity', len(R)-rank(allrows))
