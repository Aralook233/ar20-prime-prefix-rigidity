"""Recompute and save the reflection transition counterexample.

S and Sr=D-S (D=1210) are coordinate-permutation isomorphic at the level
of ALL distance rows d_k.  They have the same n,D and the same vector of
ranks for all 480 admissible residue classes.  After adding the same
allowed x=1223, S still has one N-failing residue class while Sr has none.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ

S = [0, 98, 104, 157, 215, 242, 262, 278, 302, 304, 463, 469, 493, 512, 599, 647,
     655, 718, 728, 745, 760, 838, 854, 880, 890, 932, 967, 1105, 1147, 1210]
D = 1210
X = 1223


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def RES():
    return [a for a in range(1155) if all(a % q != RQ[q] for q in QS)]


def rankvec(S, D):
    rows = rows_all(S, D)
    n1 = len(S) - 1
    out = []
    for a in RES():
        K = [k for k in range(1, D + 1)
             if any((k - (a - RQ[q])) % q == 0 for q in QS)]
        out.append(n1 - rank_sub(rows, K))
    return out


def main():
    Sr = sorted(D - p for p in S)
    assert D == max(S) == max(Sr) and len(S) == len(Sr) == 30
    assert all(allowed(p) for p in S + Sr + [X])
    rv = rankvec(S, D)
    rvr = rankvec(Sr, D)
    bad = [(a, d) for a, d in zip(RES(), rv) if d]
    badr = [(a, d) for a, d in zip(RES(), rvr) if d]
    assert rv == rvr
    # Direct reflection isomorphism of every distance row.
    rows = rows_all(S, D)
    rowsr = rows_all(Sr, D)
    for k in range(1, D + 1):
        for i, p in enumerate(S):
            j = Sr.index(D - p)
            assert ((rows[k] >> i) & 1) == ((rowsr[k] >> j) & 1)
    rv2 = rankvec(sorted(S + [X]), X)
    rv2r = rankvec(sorted(Sr + [X]), X)
    bad2 = [(a, d) for a, d in zip(RES(), rv2) if d]
    bad2r = [(a, d) for a, d in zip(RES(), rv2r) if d]
    print('D', D, 'n', len(S), 'x', X, 'x allowed', allowed(X))
    print('S', S)
    print('Sr', Sr)
    print('rank vectors over 480 admissible classes equal before:', rv == rvr)
    print('bad classes before S:', bad)
    print('bad classes before Sr:', badr)
    print('bad classes after adding x to S:', bad2)
    print('bad classes after adding x to Sr:', bad2r)
    print('transition vectors equal after x:', rv2 == rv2r)
    out = dict(D=D, x=X, S=S, Sr=Sr, rankvector_equal_before=rv == rvr,
               bad_before_S=bad, bad_before_Sr=badr, bad_after_S=bad2,
               bad_after_Sr=bad2r, transition_equal=rv2 == rv2r,
               all_elements_allowed=True,
               x_allowed=allowed(X))
    with open(os.path.join(HERE, 'reflection_certificate.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print('saved reflection_certificate.json')


if __name__ == '__main__':
    main()
