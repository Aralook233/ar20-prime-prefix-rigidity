"""Reflection pair staying inside the residue-allowed class.

For D=1210 use the reflection c-p with c=2307 = 1210+1097 = 1152 mod 1155.
It maps the allowed interval A cap [1097,1210] to itself (max stays 1210)
because c == 2*r_q (mod q) for all q in Q.  Hence S and T(S) are both
allowed, have same n,D, and are row-isomorphic; compare after adding the
same allowed x.
"""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import QS, RQ
from reflection_transition_search import rankvec


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def main():
    lo, hi, c = 1097, 1210, 2307
    A = [x for x in range(lo, hi + 1) if allowed(x)]
    print('allowed points in interval', len(A), A[:10], '...', A[-5:])
    assert all(allowed(c - x) for x in A)
    rng = random.Random(4242)
    xs = [x for x in range(1211, 1300) if allowed(x)][:10]
    t0 = time.time()
    for trial in range(40):
        k = rng.choice([15, 20, 25, 30, 35])
        inner = [x for x in A if x not in (lo, hi)]
        S = sorted([lo, hi] + rng.sample(inner, min(k, len(inner))))
        rv = rankvec(S, 1210)
        nb = sum(1 for d in rv if d)
        if trial < 8:
            print('trial', trial, 'n', len(S), 'bad', nb, 'maxdef', max(rv), 'time', round(time.time() - t0, 1), flush=True)
        if not nb:
            continue
        T = sorted(c - x for x in S)
        assert all(allowed(x) for x in T) and max(T) == 1210 and len(T) == len(S)
        rvT = rankvec(T, 1210)
        assert rvT == rv, (rvT, rv)
        for x in xs:
            v = rankvec(sorted(S + [x]), x)
            vT = rankvec(sorted(T + [x]), x)
            if v != vT:
                print('HIT trial', trial, 'n', len(S), 'bad count', nb, 'x', x)
                print(' S', S)
                print(' T', T)
                print(' bad after S', [(a, d) for a, d in zip([a for a in range(1155) if all(a % q != RQ[q] for q in QS)], v) if d][:20])
                print(' bad after T', [(a, d) for a, d in zip([a for a in range(1155) if all(a % q != RQ[q] for q in QS)], vT) if d][:20])
                print(' diff positions', sum(1 for i in range(480) if v[i] != vT[i]))
                return
        if trial < 8:
            print('  no transition diff on', len(xs), 'x values; first bad counts', sum(1 for d in v if d))
    print('no hit')


if __name__ == '__main__':
    main()
