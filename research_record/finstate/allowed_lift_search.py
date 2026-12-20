"""Allowed lifts of the S30 residue multiset: find failing and passing lifts.

Only residues 0,1,2,4 are exceptional: they are allowed only at their low
representatives r_q.  All other residues in S30 may be lifted by +1155.
Residue 55 is fixed at 1210 so D=1210.  This searches allowed sets with
identical residue-count vector and D,n but different N.
"""
import sys, os, random, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto
from random_lift_search import RES, check_bad


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    fixed_low = {0, 1, 2, 4}
    assert all(x in S30 for x in fixed_low)
    liftable = [x for x in S30 if x not in fixed_low and x != 55]
    rng = random.Random(20261220)
    first_fail = None
    dist = collections.Counter()
    t0 = time.time()
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 500):
        S = sorted(list(fixed_low) + [x + (1155 if rng.random() < 0.5 else 0) for x in liftable] + [1210])
        b = check_bad(S, 1210)
        dist[len(b)] += 1
        if b:
            print('FAILING ALLOWED LIFT iteration', it, 'badcount', len(b), 'bad', b[:20], flush=True)
            print('S', S, flush=True)
            first_fail = S
            break
        if it % 20 == 0:
            print('it', it, 'dist', sorted(dist.items())[:10], 'time', round(time.time() - t0, 1), flush=True)
    print('done dist', sorted(dist.items())[:20], 'time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
