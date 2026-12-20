"""A clean non-Markov collision: S and its reflection D-S.

For any S with max D, the row vectors of D-S are the coordinate-permuted
row vectors of S, so every per-residue rank and the whole N truth are the
same.  After adding the same x>D the two rank vectors generally differ.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto


def rankvec(S, D):
    rows = rows_all(S, D)
    n1 = len(S) - 1
    out = []
    for a in range(1155):
        if a % 3 == 0 or a % 5 == 1 or a % 7 == 2 or a % 11 == 4:
            continue
        K = [k for k in range(1, D + 1)
             if any((k - (a - RQ[q])) % q == 0 for q in QS)]
        out.append(n1 - rank_sub(rows, K))
    return out


def badcount(S, D):
    return sum(1 for d in rankvec(S, D) if d)


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    D = 1210
    S = sorted([x + 1155 for x in S30] + [0])  # D = 1210, and 0 in S
    Sr = sorted(D - x for x in S)
    print('S', S)
    print('S reflected around D', Sr)
    rv = rankvec(S, D)
    rvr = rankvec(Sr, D)
    print('n', len(S), len(Sr), 'D', max(S), max(Sr))
    print('same rank vector?', rv == rvr, 'nonzero entries', sum(1 for d in rv if d), 'max def', max(rv))
    for x in [1211, 1212, 1213, 1214, 1216, 1217, 1218, 1219, 1220, 1221]:
        if any(x > RQ[q] and (x - RQ[q]) % q == 0 for q in QS):
            continue
        Sx = sorted(S + [x]); Srx = sorted(Sr + [x])
        v = rankvec(Sx, x); vr = rankvec(Srx, x)
        bad = badcount(Sx, x); badr = badcount(Srx, x)
        print('x', x, 'new vectors equal?', v == vr, 'N-bad counts', bad, badr,
              'diff positions', sum(1 for i in range(480) if v[i] != vr[i]))


if __name__ == '__main__':
    main()
