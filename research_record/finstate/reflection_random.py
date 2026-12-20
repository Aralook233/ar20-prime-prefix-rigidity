"""Random sets containing 0,D: compare S and reflection after same addition."""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import QS, RQ
from reflection_transition_search import rankvec


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def main():
    D = 1210
    A = [x for x in range(1, D) if allowed(x)]
    rng = random.Random(99)
    t0 = time.time()
    xs = [x for x in range(D + 1, D + 45) if allowed(x)]
    for trial in range(25):
        S = sorted([0, D] + rng.sample(A, 28))
        rv = rankvec(S, D)
        nb = sum(1 for d in rv if d)
        print('trial', trial, 'n', len(S), 'badclasses', nb, 'maxdef', max(rv), 'time', round(time.time() - t0, 1), flush=True)
        if not nb:
            continue
        Sr = sorted(D - x for x in S)
        # optional verify equality
        rvr = rankvec(Sr, D)
        print(' reflection vector equal?', rv == rvr)
        for x in xs[:6]:
            v = rankvec(sorted(S + [x]), x)
            vr = rankvec(sorted(Sr + [x]), x)
            if v != vr:
                print('  TRANSITION DIFFERS at x', x, 'bad counts', sum(1 for d in v if d), sum(1 for d in vr if d),
                      'diff', sum(1 for i in range(480) if v[i] != vr[i]))
                print('  S', S)
                print('  Sr', Sr)
                return
            else:
                print('  x', x, 'vectors equal, bad counts', sum(1 for d in v if d))
    print('done no hit')


if __name__ == '__main__':
    main()
