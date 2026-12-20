"""Certify the allowed-class reflection transition counterexample.

S and T=2307-S are both residue-allowed sets with max 1210, n=32.
T is a coordinate permutation (p -> 2307-p) of S and every distance row
d_k is carried to d_k, so ALL linear-algebraic row data (hence every
per-residue rank vector and N itself) is identical.  Adding the same
allowed x=1217 gives different per-residue rank vectors/N status.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ

S = [1097, 1100, 1103, 1109, 1114, 1117, 1118, 1120, 1123, 1135, 1138, 1142, 1144,
     1145, 1153, 1154, 1160, 1168, 1169, 1172, 1175, 1177, 1180, 1183, 1184, 1187,
     1198, 1204, 1205, 1207, 1208, 1210]
C = 2307
D = 1210
X = 1217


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
    T = sorted(C - x for x in S)
    assert max(S) == max(T) == D and len(S) == len(T) == 32
    assert all(allowed(x) for x in S + T + [X])
    rv = rankvec(S, D); rvT = rankvec(T, D)
    assert rv == rvT
    # check the row isomorphism explicitly: d_k^T(C-p) = d_k^S(p)
    rs = rows_all(S, D); rt = rows_all(T, D)
    posT = {p: i for i, p in enumerate(T)}
    for k in range(1, D + 1):
        for i, p in enumerate(S):
            j = posT[C - p]
            assert ((rs[k] >> i) & 1) == ((rt[k] >> j) & 1)
    rv2 = rankvec(sorted(S + [X]), X)
    rv2T = rankvec(sorted(T + [X]), X)
    RESL = RES()
    bad = [(a, d) for a, d in zip(RESL, rv) if d]
    bad2 = [(a, d) for a, d in zip(RESL, rv2) if d]
    bad2T = [(a, d) for a, d in zip(RESL, rv2T) if d]
    print('S', S)
    print('T=2307-S', T)
    print('n', len(S), 'D', max(S), 'allowed all:', all(allowed(x) for x in S + T))
    print('row isomorphism under p->2307-p: all 1210 distance rows agree')
    print('rank vectors equal before:', rv == rvT, 'bad classes before:', bad)
    print('bad classes after adding x=1217 to S:', bad2)
    print('bad classes after adding x=1217 to T:', bad2T)
    print('rank vectors equal after x:', rv2 == rv2T)
    out = dict(S=S, T=T, C=C, D=D, x=X, n=len(S),
               row_isomorphism_checked=True,
               rankvector_equal_before=rv == rvT,
               bad_before=bad, bad_after_S=bad2, bad_after_T=bad2T,
               transition_equal=rv2 == rv2T, all_elements_allowed=True)
    with open(os.path.join(HERE, 'reflection_allowed_certificate.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print('saved reflection_allowed_certificate.json')


if __name__ == '__main__':
    main()
