"""Look for any rank increase under adding a composite Allowed point
(rank(S) > rank(S\\x)) for t true prime exponent, S subset A_t."""
import sys, random
from monolib import *

P = sieve(2000000)
rng = random.Random(999)


def search(t, trials=500):
    A = [x for x in range(t) if allowed(x)]
    C = [x for x in A if not P[2 * x + 3]]
    print('t', t, '|A|', len(A), '|C|', len(C), flush=True)
    nviol = 0; ntest = 0
    for trial in range(trials):
        prob = rng.choice([0.2, 0.4, 0.6, 0.8, 0.9])
        S = [x for x in A if rng.random() < prob]
        if not S:
            continue
        D = S[-1]
        rows = rowdict(S)
        rS = rankB(S, t, D, rows)
        for x in S:
            if x not in C:
                continue
            S2 = [v for v in S if v != x]
            r2 = rankB(S2, t)
            ntest += 1
            if rS > r2:
                nviol += 1
                print('RANK INCREASE on adding', x, 't', t, 'rank(S)', rS, 'rank(S\\x)', r2,
                      'n', len(S), 'D', D, flush=True)
                print('S=', S, flush=True)
                if nviol > 10:
                    return nviol
    print('   rank violations', nviol, 'of', ntest, 'deletions', flush=True)
    return nviol


if __name__ == '__main__':
    for t in [85, 110, 145, 203, 349, 500]:
        search(t, 300)
