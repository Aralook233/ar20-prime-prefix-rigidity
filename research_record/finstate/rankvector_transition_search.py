"""Is the full vector of per-residue row ranks a finite transition state?

Generate random lifts (same n=29, D=1210, same residue-count vector).
Hash their rank vector over all 480 admissible residue classes.  For a
collision (same rank vector), add the same allowed x and compare the new
rank vectors / N truth.
"""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto
from random_lift_search import RES, check_bad


def rankvec(S, D, aa=RES):
    rows = rows_all(S, D)
    n1 = len(S) - 1
    return tuple(n1 - rank_sub(rows, [k for k in range(1, D + 1)
                                      if any((k - (a - RQ[q])) % q == 0 for q in QS)])
                 for a in aa)


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    base = [x for x in S30 if x != 55]
    rng = random.Random(713)
    n_trials = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    seen = {}
    t0 = time.time()
    sets = []
    for it in range(n_trials):
        S = sorted([base[i] + (1155 if rng.random() < 0.5 else 0) for i in range(len(base))] + [1210])
        rv = rankvec(S, 1210)
        sets.append((S, rv))
        if rv in seen:
            i0 = seen[rv]
            S0, rv0 = sets[i0]
            print('COLLISION iterations', i0, it, 'distinct rank vectors so far', len(seen), 'time', round(time.time() - t0, 1), flush=True)
            print('S0', S0, flush=True)
            print('S1', S, flush=True)
            # try several allowed x > 1210
            xs = [x for x in range(1211, 1260) if all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)]
            for x in xs:
                S0b = sorted(S0 + [x]); S1b = sorted(S + [x])
                rv0b = rankvec(S0b, x); rv1b = rankvec(S1b, x)
                if rv0b != rv1b:
                    print('TRANSITION DIFFERS at x', x, 'same?', rv0b == rv1b, flush=True)
                    print('N0', len(check_bad(S0b, x)), 'N1', len(check_bad(S1b, x)), flush=True)
                    print('bad0', check_bad(S0b, x)[:20], flush=True)
                    print('bad1', check_bad(S1b, x)[:20], flush=True)
                    return
            print('no transition difference for tested x', flush=True)
            return
        seen[rv] = it
        if it % 10 == 0:
            print('it', it, 'distinct', len(seen), 'time', round(time.time() - t0, 1), flush=True)
    print('no collision in', n_trials, 'distinct', len(seen), 'time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
