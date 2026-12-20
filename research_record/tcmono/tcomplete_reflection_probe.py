"""Test t-complete reflection-type sets at t=2330 (and nearby targets):
S = B_t union {c-r : r in B_t or r in S-source, 0<=c-r<=D, Allowed}, D=max S.
Wild's complete_audit_scan only added primes to the D=2309 set; here we
include all reflections of every true prime exponent below t (bounded by D)."""
import sys, time
from monolib import *

P = sieve(2000000)


def build_reflection(t, c, D, extra_reflect_from=None):
    Bt = [x for x in range(t) if P[2 * x + 3]]
    S = set(Bt)
    src = Bt if extra_reflect_from is None else extra_reflect_from
    for r in src:
        z = c - r
        if 0 <= z <= D and allowed(z):
            S.add(z)
    # force max D in S if allowed: D itself is in S only if true prime or reflected
    if D not in S:
        S.add(D)
    return sorted(S)


if __name__ == '__main__':
    t = 2330
    Bt = [x for x in range(t) if P[2 * x + 3]]
    Dmax = max(x for x in range(t) if allowed(x))
    print('t', t, 'max B', max(Bt), 'max A', Dmax, flush=True)
    t0 = time.time()
    for c in [2307, 2307 - 1155, 2307 + 1155, 2290, 2310, 2320]:
        for D in [max(Bt), Dmax]:
            S = build_reflection(t, c, D)
            Dm = S[-1]
            rows = rowdict(S)
            r = rankB(S, t, Dm, rows)
            print('c', c, 'Dtarget', D, 'actualD', Dm, 'n', len(S), 'rank', r, 'target', len(S) - 1,
                  'Pcond', r == len(S) - 1, 'time', round(time.time() - t0, 1), flush=True)
            if r != len(S) - 1:
                print('*** TC FAIL *** S=', S, flush=True)
