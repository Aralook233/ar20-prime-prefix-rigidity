"""Dense reflection-allowed pairs: both pass N before, after same x differ?"""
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
    xs = [x for x in range(1211, 1300) if allowed(x)][:8]
    rng = random.Random(9898)
    t0 = time.time()
    for trial in range(30):
        k = rng.choice([38, 42, 45, 48, 50, 52])
        S = sorted(set([lo, hi] + rng.sample(A, min(k, len(A)))))
        T = sorted(c - x for x in S)
        rv = rankvec(S, 1210)
        if any(rv):
            print('trial', trial, 'n', len(S), 'not pass', sum(1 for d in rv if d), flush=True)
            continue
        print('trial', trial, 'n', len(S), 'PASSES N; trying x', xs[:3], flush=True)
        for x in xs:
            v = rankvec(sorted(S + [x]), x)
            vT = rankvec(sorted(T + [x]), x)
            if v != vT:
                print('DIFF after x', x, 'badS', [(a, d) for a, d in zip([a for a in range(1155) if all(a % q != RQ[q] for q in QS)], v) if d][:10],
                      'badT', [(a, d) for a, d in zip([a for a in range(1155) if all(a % q != RQ[q] for q in QS)], vT) if d][:10])
                print('S', S)
                print('T', T)
                return
        print('  all x equal; time', round(time.time() - t0, 1))
    print('no hit; time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
