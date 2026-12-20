"""Inspect the known N failure S30 at t=68, and test translated variants."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, admissible_t
def nullspace(rows, ncols):
    """Corrected nullspace (dir18/gf2.py); dir15's copy had a wrong reduction order."""
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in basis:
                r ^= basis[p]
            else:
                basis[p] = r
                break
    piv = sorted(basis)
    for i, p in enumerate(piv):
        for q in piv:
            if q > p and ((basis[q] >> p) & 1):
                basis[q] ^= basis[p]
    free = [j for j in range(ncols) if j not in basis]
    out = []
    for f in free:
        v = 1 << f
        for p in piv:
            if (basis[p] >> f) & 1:
                v |= 1 << p
        out.append(v)
    return out


def Res(D, t):
    return [k for k in range(1, D + 1)
            if any((k - (t - RQ[q])) % q == 0 for q in QS)]


def analyze(S, D, t, label):
    rows = rows_all(S, D)
    R = Res(D, t)
    ns = nullspace([rows[k] for k in R], len(S))
    print(label, 'n', len(S), 'D', D, 't', t, 'admissible', admissible_t(t), '|Res|', len(R),
          'rank', len(S) - len(ns), 'nullity', len(ns))
    for i, w in enumerate(ns):
        supp = [S[j] for j in range(len(S)) if (w >> j) & 1]
        T = [k for k in range(1, D + 1) if bin(rows[k] & w).count('1') & 1]
        print(' ns', i, 'weight', len(supp), 'support', supp[:60], 'const', w == 0 or w == (1 << len(S)) - 1)
        print('   |T|', len(T), 'T', T[:120])
        for q in QS:
            miss = [r for r in range(1, q) if not any(k % q == r for k in T)]
            print('   q', q, 'missed nonzero residues', miss, 'hit', sorted(set(k % q for k in T)))


def S_m(m, pr):
    return [(pr[i] - 3) // 2 for i in range(1, m)]


def primes_upto(N):
    s = bytearray(b'\x01') * (N + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
    return [i for i in range(N + 1) if s[i]]


if __name__ == '__main__':
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    print('S30', S30, 'D', max(S30))
    analyze(S30, 55, 68, 'S30')
    # lift by one full period
    for shift in [1155, 2310]:
        S2 = [x + shift for x in S30]
        D2 = max(S2)
        # test all admissible a mod1155 (D2>1155)
        rows = rows_all(S2, D2)
        bad = []
        for a in range(1155):
            if not all(a % q != RQ[q] for q in QS):
                continue
            R = [k for k in range(1, D2 + 1) if any((k - (a - RQ[q])) % q == 0 for q in QS)]
            if rank_sub(rows, R) != len(S2) - 1:
                bad.append(a)
        print('S30+%d D=%d bad admissible residues:' % (shift, D2), bad[:20], 'count', len(bad))
