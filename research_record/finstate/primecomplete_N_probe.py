"""Probe N(S) on random prime-complete sets at larger D (including D>1155)."""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ


def primes_upto(N):
    s = bytearray(b'\x01') * (N + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
    return [i for i in range(N + 1) if s[i]]


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def main():
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 1210
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    pr = primes_upto(2 * D + 20)
    isp = set(pr)
    assert allowed(D)
    base = [r for r in range(D + 1) if allowed(r) and (2 * r + 3) in isp]
    rough = [r for r in range(D + 1) if allowed(r) and (2 * r + 3) not in isp]
    print('D', D, 'base', len(base), 'rough', len(rough), 'D is prime-exp?', D in base, flush=True)
    rng = random.Random(777 + D)
    for tr in range(trials):
        if tr == 0:
            p = 0.0
        elif tr == 1:
            p = 1.0
        else:
            p = [0.15, 0.35, 0.6][tr % 3]
        sel = [r for r in rough if r != D and rng.random() < p]
        S = sorted(set(base) | set(sel) | {D})
        n1 = len(S) - 1
        rows = rows_all(S, D)
        bad = []
        t0 = time.time()
        for a in range(1155):
            if not all(a % q != RQ[q] for q in QS):
                continue
            K = [k for k in range(1, D + 1)
                 if any((k - (a - RQ[q])) % q == 0 for q in QS)]
            if rank_sub(rows, K) != n1:
                bad.append(a)
        print('trial', tr, 'p', p, 'n', len(S), 'bad', len(bad), bad[:10], 'time', round(time.time() - t0, 1), flush=True)


if __name__ == '__main__':
    main()
