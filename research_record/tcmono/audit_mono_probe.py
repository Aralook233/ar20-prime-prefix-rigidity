"""Probe monotonicity in the D=2309 audit counterexample regime."""
import time
from monolib import *

P = sieve(2000000)
D = 2309; c = 2307; t = 2330


def audit_set():
    B = [x for x in range(D + 1) if P[2 * x + 3]]
    return sorted(set(B) | {c - r for r in B if 0 <= c - r <= D and allowed(c - r)} | {D})


def info(S, t):
    Dm = S[-1]; rows = rowdict(S)
    r = rankB(S, t, Dm, rows)
    return r, len(S) - 1, Dm


S = audit_set()
comp = [x for x in S if not P[2 * x + 3]]
print('audit n', len(S), 'D', S[-1], 'composites in S', len(comp))
print('S at 2330', info(S, t), 'at 2317', info(S, 2317))
t0 = time.time()
for d in (2254, 83):
    Q = [x for x in S if x != d]
    print('delete', d, 'from FAILING audit S: n', len(Q), 'D', Q[-1], 'rank/target', info(Q, t), 'time', round(time.time() - t0, 1), flush=True)

for d in (2254, 83):
    Q = [x for x in S if x != d]
    r, n1, Dm = info(Q, t)
    print('S\\', d, 'passes?', r == n1, flush=True)
    badcnt = 0; tested = 0
    for y in comp:
        if y == d:
            continue
        Q2 = [x for x in Q if x != y]
        r2, n2, _ = info(Q2, t)
        tested += 1
        if r2 != n2:
            badcnt += 1
            print('  MONO FAIL: S\\', d, 'passes; delete', y, 'gives rank', r2, 'n-1', n2, flush=True)
            if badcnt >= 10:
                break
    print('  from S\\', d, ': tested', tested, 'deletions, failures', badcnt, 'time', round(time.time() - t0, 1), flush=True)
