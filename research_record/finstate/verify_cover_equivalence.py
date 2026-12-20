"""Check the exact cover reformulation of the all-residue statement R(S).

R(S) := for every admissible a mod 1155, rows {d_k: k<=D, k==a-r_q mod q
for some q} span E_S.  For D>1155 this is N(S) (every class is realized).

Claim: R(S) fails iff there is nonconstant w:S->F2 such that for EVERY
q in {3,5,7,11}, the set U_q(w)={k mod q : k>=1, <w,d_k>=1} misses at
least one nonzero residue.
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir18'))
from gf2 import nullspace
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto

RES = [a for a in range(1155) if all(a % q != RQ[q] for q in QS)]


def R_holds_by_rank(S, D):
    rows = rows_all(S, D); n1 = len(S) - 1
    for a in RES:
        K = [k for k in range(1, D + 1)
             if any((k - (a - RQ[q])) % q == 0 for q in QS)]
        if rank_sub(rows, K) != n1:
            return False, a
    return True, None


def R_holds_by_cover(S, D):
    rows = rows_all(S, D); n = len(S)
    for w in range(1, (1 << n) - 1):       # nonconstant
        T = [k for k in range(1, D + 1) if bin(rows[k] & w).count('1') & 1]
        ok = False
        for q in QS:
            U = set(k % q for k in T)
            if all(r in U for r in range(1, q)):
                ok = True
                break
        if not ok:
            return False, w, T
    return True, None, None


def main():
    pr = primes_upto(4000)
    tests = []
    S30 = S_m(30, pr)
    tests.append(('S30', S30))
    rng = random.Random(1203)
    allowed_small = [x for x in range(0, 90) if all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)]
    for _ in range(12):
        k = rng.choice([5, 8, 10, 12])
        S = sorted(rng.sample(allowed_small, k))
        if 0 not in S:
            S[0] = 0
        S = sorted(set(S))
        if max(S) == 0:
            continue
        tests.append(('random', S))
    for name, S in tests:
        D = max(S)
        r1, a = R_holds_by_rank(S, D)
        if len(S) <= 13:
            r2, w, T = R_holds_by_cover(S, D)
            ok = (r1 == r2)
            print(name, 'n', len(S), 'D', D, 'rank-verdict', r1, 'cover-verdict', r2, 'AGREE', ok,
                  ('bad-a=%s' % a if not r1 else ''))
            if not ok:
                print('MISMATCH', S, a, w, T)
        else:
            # For n=29 enumerate the actual nullspace witnesses and check cover criterion.
            print(name, 'n', len(S), 'D', D, 'rank-verdict', r1, 'bad-a', a)
            if not r1:
                rows = rows_all(S, D)
                K = [k for k in range(1, D + 1)
                     if any((k - (a - RQ[q])) % q == 0 for q in QS)]
                ns = nullspace([rows[k] for k in K], len(S))
                for w in ns:
                    T = [k for k in range(1, D + 1) if bin(rows[k] & w).count('1') & 1]
                    U = {q: sorted(set(k % q for k in T)) for q in QS}
                    missing = {q: [r for r in range(1, q) if r not in U[q]] for q in QS}
                    print('  dual w nontrivial?', w != 0, 'T size', len(T), 'missing nonzero residues', missing)


if __name__ == '__main__':
    main()
