#!/usr/bin/env python3
# Direct all-row Rigid spot checks at selected actual prefixes (from-scratch rows).
# Uses pmlib.rows_all (full d_k rows) and early-stop GF(2) elimination.
import sys, time, math
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\boundhunt')
from pmlib import sieve, rows_all

def main():
    ms = [int(x) for x in sys.argv[1:]]
    M = max(ms)
    H = M + 10
    nmax = max(1000, int(H * (math.log(H) + math.log(max(2.0, math.log(H)))) * 1.3) + 1000)
    PR = sieve(nmax)
    assert len(PR) > M
    for m in ms:
        S = [(PR[i] - 3) // 2 for i in range(1, m)]
        n = len(S); D = S[-1]
        t0 = time.time()
        rows = rows_all(S)
        t1 = time.time()
        b = {}; rank = 0; reached = False; processed = 0; lastk = 0
        for k in range(1, D + 1):
            r = rows[k]
            if r == 0:
                continue
            processed += 1
            lastk = k
            while r:
                p = r.bit_length() - 1
                old = b.get(p)
                if old is not None:
                    r ^= old
                else:
                    b[p] = r; rank += 1; break
            if rank == n - 1:
                reached = True; break
        t2 = time.time()
        print('m=%d n=%d D=%d rank=%d nullity=%d reached=%s lastk=%d processed=%d rows_time=%.1f rank_time=%.1f' %
              (m, n, D, rank, n - rank, reached, lastk, processed, t1 - t0, t2 - t1), flush=True)
        del rows

if __name__ == '__main__':
    main()
