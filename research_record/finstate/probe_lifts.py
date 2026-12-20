"""Sample lift profiles of the S30 residue multiset and report N failures."""
import sys, os, random, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto
from random_lift_search import RES


def bads(S, D):
    rows = rows_all(S, D)
    n1 = len(S) - 1
    out = []
    for a in RES:
        K = [k for k in range(1, D + 1)
             if any((k - (a - RQ[q])) % q == 0 for q in QS)]
        out.append(n1 - rank_sub(rows, K))
    return out


if __name__ == '__main__':
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    base = [x for x in S30 if x != 55]
    rng = random.Random(5)
    for p in [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]:
        cnt = collections.Counter()
        nd = collections.Counter()
        for it in range(10):
            S = sorted([base[i] + (1155 if rng.random() < p else 0) for i in range(len(base))] + [1210])
            d = bads(S, 1210)
            cnt[sum(1 for x in d if x > 0)] += 1
            nd[tuple(d)] += 1
        print('p', p, 'sets-by-#bad', sorted(cnt.items())[:10], 'distinctvectors', len(nd), 'maxdef', max(max(nd) if nd else [0]), flush=True)
