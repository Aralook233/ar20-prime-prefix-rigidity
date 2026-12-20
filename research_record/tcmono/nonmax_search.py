"""Split rank jumps / monotonicity failures by whether x = max S.
Allowed-only sets, t true prime exponent."""
import sys, random
from collections import Counter
from monolib import *

P = sieve(2000000)
rng = random.Random(7777)


def search(t, trials=500):
    A = [x for x in range(t) if allowed(x)]
    C = [x for x in A if not P[2 * x + 3]]
    dist = {'max': Counter(), 'nonmax': Counter()}
    fails = {'max': 0, 'nonmax': 0}
    examples = {'max': [], 'nonmax': []}
    for trial in range(trials):
        prob = rng.choice([0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9])
        S = [x for x in A if rng.random() < prob]
        if not S:
            continue
        D = S[-1]
        rows = rowdict(S)
        rS = rankB(S, t, D, rows)
        if rS != len(S) - 1:
            continue  # only S passing matters
        for x in S:
            if x not in C:
                continue
            S2 = [v for v in S if v != x]
            if not S2:
                continue
            r2 = rankB(S2, t)
            d = rS - r2
            kind = 'max' if x == D else 'nonmax'
            dist[kind][d] += 1
            if r2 != len(S2) - 1:
                fails[kind] += 1
                if len(examples[kind]) < 3:
                    examples[kind].append((S, x, D, len(S), rS, r2))
                print('MONO FAIL', kind, 't', t, 'x', x, 'D', D, 'n', len(S), 'rank', rS, '->', r2,
                      'n2-1', len(S2) - 1, flush=True)
                if len(examples[kind]) <= 1:
                    print('S=', S, flush=True)
    print('t', t, 'dist max', dict(dist['max']), 'dist nonmax', dict(dist['nonmax']),
          'fails', fails, flush=True)


if __name__ == '__main__':
    for t in [85, 88, 110, 145, 203, 269, 349, 500]:
        search(t, 250)
