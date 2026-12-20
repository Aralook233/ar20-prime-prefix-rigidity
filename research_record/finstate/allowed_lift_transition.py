"""Do allowed lifts with the same residue counts have the same transition?

Allowed lifts of the full S30 residue multiset all pass N.  Add the same
allowed x and see whether the resulting N failure pattern depends on the lift.
"""
import sys, os, random, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import QS, RQ
from random_lift_search import check_bad
from analyze_s30_fail import S_m, primes_upto


def al(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    low = [0, 1, 2, 4]
    pool = [x for x in S30 if x not in low and x != 55]
    rng = random.Random(8080)
    xs = [x for x in range(1211, 1250) if al(x)]
    print('test x', xs[:10])
    x = xs[0]
    dist = collections.Counter()
    t0 = time.time()
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 30):
        S = sorted(low + [r + (1155 if rng.random() < .5 else 0) for r in pool] + [1210])
        bbefore = check_bad(S, 1210)
        Sx = sorted(S + [x])
        bafter = check_bad(Sx, x)
        dist[(len(bbefore), len(bafter))] += 1
        print('it', it, 'before', len(bbefore), 'after', len(bafter), 'after bad', bafter[:8], flush=True)
    print('dist', sorted(dist.items()), 'time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
