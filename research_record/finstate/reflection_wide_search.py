"""Wide allowed reflection pair (c=2307, D=1700): passing states and transitions."""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import QS, RQ
from reflection_transition_search import rankvec


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def main():
    c, D = 2307, 1700
    lo = c - D
    A = [x for x in range(lo, D + 1) if allowed(x)]
    assert allowed(lo) and allowed(D)
    xs = [x for x in range(D + 1, D + 100) if allowed(x)][:5]
    rng = random.Random(4321)
    t0 = time.time()
    for trial in range(8):
        n = rng.choice([80, 100, 120, 140])
        S = sorted(set([lo, D] + rng.sample(A, n)))
        T = sorted(c - x for x in S)
        rv = rankvec(S, D)
        bad = sum(1 for d in rv if d)
        print('trial', trial, 'n', len(S), 'bad before', bad, 'time', round(time.time() - t0, 1), flush=True)
        if bad:
            continue
        for x in xs[:3]:
            v = rankvec(sorted(S + [x]), x)
            vT = rankvec(sorted(T + [x]), x)
            print(' x', x, 'bad after', sum(1 for d in v if d), sum(1 for d in vT if d), 'equal', v == vT, flush=True)
            if v != vT:
                print('HIT S', S)
                print('T', T)
                return
    print('no hit, time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
