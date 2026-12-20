"""Certificates: (1) Allowed-only monotonicity counterexamples at true prime
exponents; (2) linear-algebra obstruction: C_{S'} has dim>=2 yet the
extension map L: C_{S'} -> F^{B(S,t)} is injective, so the failing witness
cannot be extended to S.  (3) t-completeness is restored by adding B_t."""
from monolib import *

P = sieve(2000000)


def nullspace_basis(rows, n):
    """basis (int bitmasks) of {v: <v,row>=0 for all rows}."""
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv:
                r ^= piv[p]
            else:
                piv[p] = r
                break
    basics = []
    for f in range(n):
        if f in piv:
            continue
        v = 1 << f
        for p in sorted(piv):
            if ((piv[p] ^ (1 << p)) & v).bit_count() & 1:
                v |= (1 << p)
        basics.append(v)
    return basics


def Brows(S, t):
    Dm = S[-1]
    rows = rowdict(S)
    SS = set(S)
    Bk = [k for k in range(1, Dm + 1) if (t - k) not in SS]
    return Bk, [rows.get(k, 0) for k in Bk], rows


def check(t, S, x):
    print('=' * 70)
    print('t', t, '2t+3', 2 * t + 3, 'prime?', bool(P[2 * t + 3]))
    print('S', S, 'n', len(S), 'D', S[-1])
    print('all Allowed?', all(allowed(v) for v in S))
    Bt = [v for v in range(t) if P[2 * v + 3]]
    print('x', x, 'x in S', x in S, 'x composite exponent?', not P[2 * x + 3], 'x in B_t?', x in Bt)
    print('S t-complete?', set(Bt) <= set(S), ' missing true primes:', sorted(set(Bt) - set(S))[:10], '... count', len(set(Bt) - set(S)))
    D = S[-1]
    rows = rowdict(S)
    rS = rankB(S, t, D, rows)
    S2 = [v for v in S if v != x]
    r2 = rankB(S2, t)
    print('Pcond(S,t,maxS): rank', rS, 'target', len(S) - 1, '=>', rS == len(S) - 1)
    print('S\\x =', S2, 'D=', S2[-1], ': rank', r2, 'target', len(S2) - 1, '=>', r2 == len(S2) - 1)
    # obstruction analysis on S' = S\{x}
    Bk2, rb2, rows2 = Brows(S2, t)
    C = nullspace_basis(rb2, len(S2))
    print("dim C_{S'} =", len(C), '(nullspace basis size', len(C), ';  rows', len(rb2), ')')
    # B(S,t) distances
    Bk, rb, _ = Brows(S, t)
    print('|B(S,t)|', len(Bk))
    # L(W')_m = w'(x-m)+w'(x+m)
    idx = {v: i for i, v in enumerate(S2)}
    Lvecs = []
    for v in C:
        out = []
        for m in Bk:
            a = idx.get(x - m, None)
            b = idx.get(x + m, None)
            val = 0
            if a is not None:
                val ^= (v >> a) & 1
            if b is not None:
                val ^= (v >> b) & 1
            out.append(val)
        Lvecs.append(out)
    # rank over F2 of binary vectors in lists
    bas = {}
    for lv in Lvecs:
        m = 0
        for j, bit in enumerate(lv):
            if bit:
                m |= 1 << j
        while m:
            p = m.bit_length() - 1
            if p in bas:
                m ^= bas[p]
            else:
                bas[p] = m
                break
    print('rank L|_{C_{S\'}} =', len(bas), ' dim C =', len(C), ' (injective:' , len(bas) == len(C), ')')
    print('all elements of C_{S\'} (as S\' subsets):')
    for v in C:
        print('   ', [S2[i] for i in range(len(S2)) if (v >> i) & 1])
    # restore t completeness
    Sc = sorted(set(Bt) | set(S))
    rc = rankB(Sc, t, Sc[-1], rowdict(Sc)) if len(Sc) <= 400 else None
    print('t-complete hull S cup B_t: n', len(Sc), 'rank', rc, 'target', len(Sc) - 1,
          '=> Pcond', rc == len(Sc) - 1 if rc is not None else 'n/a')
    if rc is not None:
        Sc2 = [v for v in Sc if v != x]
        r2c = rankB(Sc2, t)
        print('  hull \\ x rank', r2c, 'target', len(Sc2) - 1, '=> Pcond', r2c == len(Sc2) - 1)


if __name__ == '__main__':
    check(88, [14, 38, 62, 83], 83)       # max-deletion counterexample (Allowed only)
    check(145, [38, 52, 119, 122, 133], 122)  # non-max deletion counterexample (Allowed only)
    # audit final-target facts
    D = 2309; c = 2307; t = 2330
    B = [x for x in range(D + 1) if P[2 * x + 3]]
    S = sorted(set(B) | {c - r for r in B if 0 <= c - r <= D and allowed(c - r)} | {D})
    print('=' * 70)
    print('audit S: n', len(S), 'D', S[-1], 't-complete at 2330?', set(x for x in range(t) if P[2 * x + 3]) <= set(S))
    print('audit at 2330 rank', rankB(S, t, S[-1]), 'target', len(S) - 1)
    for d in (2254, 83):
        Q = [v for v in S if v != d]
        print('audit minus', d, 'rank', rankB(Q, t), 'target', len(Q) - 1, '=> Pcond', rankB(Q, t) == len(Q) - 1)
