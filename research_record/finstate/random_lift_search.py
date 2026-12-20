"""Search for sets with identical residue-count profiles but different N.

Take the residue multiset of S30 (one point in each residue 0..55, all in
the allowed set).  Lift each point independently by 0 or +1155, keeping
point 55 at 1210 so D=1210.  All lifts have the same counts per residue
mod 1155 and the same D; S30+1155 is one lift and fails N.
"""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto

RES = [a for a in range(1155) if all(a % q != RQ[q] for q in QS)]


def check_bad(S, D):
    rows = rows_all(S, D)
    bad = []
    n1 = len(S) - 1
    for a in RES:
        K = [k for k in range(1, D + 1)
             if any((k - (a - RQ[q])) % q == 0 for q in QS)]
        if rank_sub(rows, K) != n1:
            bad.append(a)
    return bad


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    base = [x for x in S30 if x != 55]
    rng = random.Random(20261219)
    t0 = time.time()
    counts = {}
    passes = []
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200):
        S = [base[i] + (1155 if rng.random() < 0.5 else 0) for i in range(len(base))]
        S = sorted(S + [55 + 1155])
        bad = check_bad(S, 1210)
        passes.append((len(bad), S, bad[:10]))
        counts[len(bad)] = counts.get(len(bad), 0) + 1
        if len(bad) == 0:
            print('PASS at iteration', it, 'S', S, flush=True)
            break
        if it < 12:
            print('it', it, 'badcount', len(bad), 'first', bad[:8], 'S', S, flush=True)
        if it % 25 == 0:
            print('it', it, 'dist', sorted(counts.items())[:12], 'time', round(time.time() - t0, 1), flush=True)
    print('DONE dist', sorted(counts.items())[:20], 'time', round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
