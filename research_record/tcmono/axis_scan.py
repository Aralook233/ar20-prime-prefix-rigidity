"""Scan quasi-reflection ('axis') constructions S built from all true prime
exponents <= D and reflected Allowed points about c, and test Pcond at the
immediate-next true prime-exponent target t > D (which makes S automatically
t-complete).  Also optionally 'complete' S by adding all true primes < t
and test at larger true targets."""
import sys, time
from monolib import *

P = sieve(200000)


def build(D, c):
    B = [r for r in range(D + 1) if P[2 * r + 3]]
    S = set(B)
    for r in B:
        z = c - r
        if 0 <= z <= D and allowed(z):
            S.add(z)
    S.add(D)
    return sorted(S)


def next_true(t):
    x = t + 1
    while not P[2 * x + 3]:
        x += 1
    return x


def run():
    for k in range(0, 16):
        c = 2307 + 1155 * k
        for delta in range(0, 8):
            D = c + delta
            if D >= len(P) // 2 or not allowed(D):
                continue
            S = build(D, c)
            Dm = S[-1]
            t = next_true(Dm)
            # S is t-complete iff it contains all true prime exponents < t;
            # by construction it contains all primes <= Dm and t is next after Dm.
            assert all((x in set(S)) for x in range(t) if P[2 * x + 3])
            r = rankB(S, t, Dm)
            ok = r == len(S) - 1
            print('axis c', c, 'D', Dm, 't', t, '|S|', len(S), 'rank', r, 'ok', ok, flush=True)
            if not ok:
                print('*** TC FAIL (axis) *** c', c, 'D', Dm, 't', t, 'S=', S, flush=True)


if __name__ == '__main__':
    run()
