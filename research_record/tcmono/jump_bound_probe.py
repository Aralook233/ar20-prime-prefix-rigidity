"""Explore how large rank(S)-rank(S\\x) can be (arbitrary small sets, and
Allowed sets at true prime t) to see whether a universal bound exists."""
import random, itertools
from collections import Counter
from monolib import *

P = sieve(2000000)


def jumps_all():
    rng = random.Random(1)
    dist = Counter()
    worst = None
    for trial in range(20000):
        D = rng.randint(3, 14)
        S = sorted(set([0, D] + [x for x in range(1, D) if rng.random() < 0.5]))
        t = rng.randint(D + 1, 2 * D)
        Dm = S[-1]
        rows = rowdict(S)
        rS = rankB(S, t, Dm, rows)
        for x in S:
            if x == 0:
                continue
            S2 = [v for v in S if v != x]
            r2 = rankB(S2, t)
            d = rS - r2
            dist[d] += 1
            if worst is None or d > worst[0]:
                worst = (d, S, x, t, rS, r2)
    print('arbitrary small sets rank-jump distribution:', dict(dist))
    print('worst:', worst)


def jumps_allowed():
    rng = random.Random(2)
    dist = Counter()
    worst = None
    for t in [85, 88, 110, 145, 203, 269, 349]:
        A = [x for x in range(t) if allowed(x)]
        for trial in range(150):
            prob = rng.choice([0.03, 0.07, 0.15, 0.3, 0.5, 0.7])
            S = [x for x in A if rng.random() < prob]
            if len(S) < 2:
                continue
            Dm = S[-1]
            rows = rowdict(S)
            rS = rankB(S, t, Dm, rows)
            for x in S:
                S2 = [v for v in S if v != x]
                if len(S2) < 2:
                    continue
                r2 = rankB(S2, t)
                d = rS - r2
                dist[d] += 1
                if worst is None or d > worst[0]:
                    worst = (d, t, tuple(S), x, rS, r2)
    print('Allowed sets rank-jump distribution:', dict(dist))
    print('worst:', worst)


if __name__ == '__main__':
    jumps_all()
    jumps_allowed()
