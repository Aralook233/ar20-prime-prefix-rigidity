"""Test whether N follows from a single prime's residue class of rows.

For S_m, for each admissible residue a and each q in Q, let
K_{a,q}={k<=D: k == a-r_q (mod q)}.  Measure rank(K_{a,q}).
"""
import sys, os, time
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


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 345
    pr = primes_upto(4 * m * (len(str(m)) + 2) + 5000)
    S = [(pr[i] - 3) // 2 for i in range(1, m)]
    D = max(S)
    rows = rows_all(S, D)
    allfull = 0
    somefull = 0
    total = 0
    bad_examples = []
    for a in range(1155):
        if not all(a % q != RQ[q] for q in QS):
            continue
        total += 1
        okany = False
        ranks = []
        for q in QS:
            K = [k for k in range(1, D + 1) if (k - (a - RQ[q])) % q == 0]
            rk = rank_sub(rows, K)
            ranks.append(rk)
            if rk == len(S) - 1:
                okany = True
        if all(r == len(S) - 1 for r in ranks):
            allfull += 1
        if okany:
            somefull += 1
        elif len(bad_examples) < 10:
            bad_examples.append((a, ranks))
    print('m', m, 'D', D, 'n', len(S), 'admissible a', total)
    print('all four single classes full:', allfull, '; some single class full:', somefull)
    print('examples with no single class full (a, ranks n-1=%d):' % (len(S) - 1), bad_examples)


if __name__ == '__main__':
    main()
