"""Rank distribution of single-q row classes for actual S_345 (and S_100)."""
import sys, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import primes_upto


def main():
    for m in [int(x) for x in sys.argv[1:]] or [100, 345]:
        pr = primes_upto(max(4000, 10 * m))
        S = [(pr[i] - 3) // 2 for i in range(1, m)]
        D = max(S); rows = rows_all(S, D); n1 = len(S) - 1
        print('m', m, 'n', len(S), 'D', D, 'n-1', n1)
        for q in QS:
            agg = collections.Counter()
            detail = []
            for shift in range(1, q):
                K = [k for k in range(1, D + 1) if k % q == shift]
                d = n1 - rank_sub(rows, K)
                agg[d] += 1
                detail.append((shift, d))
            print('q', q, 'single-class deficiency distribution over nonzero classes:', sorted(agg.items()), detail)


if __name__ == '__main__':
    main()
