"""Search allowed sets with identical residue counts and D=1210 for differing N.

Choose a random subset R of the allowed residues 5..55 (all these may be
lifted to r+1155 and remain allowed), always include 55 at 1210.  Sample
independently lifted sets with that same residue count vector (one per
residue).  Stop once both an N-passing and an N-failing lift are found.
"""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import QS, RQ
from random_lift_search import check_bad
from analyze_s30_fail import primes_upto

S30 = [0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35, 38, 40, 43, 47, 49, 50, 52, 53, 55]


def main():
    rng = random.Random(31415)
    t0 = time.time()
    for trial in range(100):
        pool = [x for x in S30 if x not in (0, 1, 2, 4, 55)]
        R = sorted(rng.sample(pool, rng.choice([10, 12, 16, 20, 24])) + [55])
        seen = {}
        for it in range(60):
            S = sorted([r + (1155 if (r != 55 and rng.random() < 0.5) else 0) for r in R])
            b = check_bad(S, 1210)
            ok = not b
            seen.setdefault(ok, (S, len(b), b[:10]))
            if len(seen) == 2:
                print('FOUND trial', trial, 'R', R)
                print('PASS', seen[True])
                print('FAIL', seen[False])
                print('time', round(time.time() - t0, 1))
                return
            if it % 20 == 0:
                pass
        if trial < 5:
            print('trial', trial, 'Rsize', len(R), 'outcomes', list(seen.keys()), 'time', round(time.time() - t0, 1), flush=True)
    print('none found; time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
