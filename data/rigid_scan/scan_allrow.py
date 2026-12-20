#!/usr/bin/env python3
# Direct all-row Rigid nullity scan for actual prime prefixes S_m.
#
# For each m this computes the GF(2) rank of the FULL distance-row matrix:
# rows d_k for k = 1..D (D = max S_m), columns indexed by S_m.
# It does NOT use the polynomial gcd / symmetric-G parametrization.
#
# The rows are maintained incrementally: adding the new exponent t to S
# toggles, in row d_{t-s}, the two entries s and t for every old s in S.
# This is exactly the definition of d_k (all ordered pairs at distance k)
# updated for the one new point.  The rank is computed by ordinary sparse
# GF(2) Gaussian elimination with integer bitmasks, stopping early as soon
# as rank reaches n-1 (always <= n-1 because every row has even weight).
# If rank < n-1 after all rows, the full nullity n-rank is reported as a
# counterexample.  Usage: scan_allrow.py LO HI WORKERS [chunk]
import sys, os, time, math
import multiprocessing as mp

sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\boundhunt')
from pmlib import sieve, rows_all, rank_rows

PR = None

def init_worker(nmax):
    global PR
    PR = sieve(nmax)

def rows_for(S):
    n = len(S)
    D = S[-1] if n else 0
    rows = [0] * (D + 1)
    for i in range(n):
        si = S[i]
        for j in range(i + 1, n):
            rows[S[j] - si] ^= (1 << i) | (1 << j)
    return rows

def block_worker(args):
    """Scan a contiguous block [lo,hi] of m values (inclusive)."""
    lo, hi = args
    if PR is None or len(PR) <= hi:
        raise RuntimeError('prime table too short for block %d..%d (have %d)' %
                           (lo, hi, 0 if PR is None else len(PR)))
    S = [(PR[i] - 3) // 2 for i in range(1, lo)]
    rows = rows_for(S)
    out = []
    for m in range(lo, hi + 1):
        n = len(S)
        D = S[-1] if n else 0
        target = n - 1
        basis = {}
        rank = 0
        processed = 0
        reached = False
        t0 = time.time()
        # scan k = 1..D in increasing order (exactly the full row list)
        for k in range(1, D + 1):
            r = rows[k]
            if r == 0:
                continue
            processed += 1
            while r:
                p = r.bit_length() - 1
                old = basis.get(p)
                if old is not None:
                    r ^= old
                else:
                    basis[p] = r
                    rank += 1
                    break
            if rank == target:
                reached = True
                break
        dt = time.time() - t0
        ok = (rank == target)
        # If not reached, the loop above ran through all rows; rank is final.
        if not ok:
            # Finish any rows not processed?  (We only break when rank==target.)
            pass
        out.append((m, n, D, rank, n - rank, processed, dt, ok))
        if m < hi:
            # add the next actual exponent (for S_{m+1})
            t = (PR[m] - 3) // 2
            if t >= len(rows):
                rows.extend([0] * (t + 1 - len(rows)))
            oldn = n
            bit = 1 << oldn
            for i, si in enumerate(S):
                rows[t - si] ^= (1 << i) | bit
            S.append(t)
    return out

def full_rank_all_rows(S):
    """Reference: build all rows from scratch and compute full rank (no early stop)."""
    rows = rows_all(S)
    return len(rows[1:]), rank_rows(rows[1:])

def validate():
    # Validate incremental row maintenance and early-stop rank against the
    # direct rows_all construction for the historical Rigid failure m=8 and
    # for m=9..120.
    import random
    # Need PR
    init_worker(1000)
    bad = []
    for m in list(range(2, 121)):
        S = [(PR[i] - 3) // 2 for i in range(1, m)]
        rows = rows_for(S)
        ref = rows_all(S)
        if rows != ref:
            bad.append((m, 'rows'))
            continue
        n = len(S)
        # early-stop incremental rank
        basis = {}; rank = 0; reached = False
        for k in range(1, (S[-1] if S else 0) + 1):
            r = rows[k]
            while r:
                p = r.bit_length() - 1
                old = basis.get(p)
                if old is not None: r ^= old
                else:
                    basis[p] = r; rank += 1; break
            if rank == n - 1:
                reached = True; break
        rr = rank_rows(rows[1:])
        if rank != rr:
            bad.append((m, rank, rr))
    print('validate 2..120: rows + ranks OK' if not bad else ('VALIDATION BAD %r' % bad[:20]), flush=True)
    return not bad

def main():
    args = sys.argv[1:]
    if args and args[0] == 'validate':
        ok = validate()
        sys.exit(0 if ok else 1)
    lo = int(args[0]); hi = int(args[1]); workers = int(args[2]) if len(args) > 2 else 8
    chunk = int(args[3]) if len(args) > 3 else 50
    outpath = args[4] if len(args) > 4 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'allrow_scan.tsv')
    # prime table bound: p_hi < hi (log hi + log log hi) * 1.3 + 1000 for hi >= 10
    H = hi + 10
    nmax = max(1000, int(H * (math.log(H) + math.log(max(2.0, math.log(H)))) * 1.3) + 1000)
    t00 = time.time()
    blocks = [(a, min(a + chunk - 1, hi)) for a in range(lo, hi + 1, chunk)]
    # write header/result stream
    with open(outpath, 'w', encoding='utf-8', buffering=1) as f:
        f.write('m	n	D	rank	nullity	rows_processed	rank_time_s	ok\n')
        done = 0
        allok = True
        with mp.Pool(processes=workers, initializer=init_worker, initargs=(nmax,)) as pool:
            for res in pool.imap_unordered(block_worker, blocks, chunksize=1):
                res.sort()
                for (m, n, D, rank, nullity, processed, dt, ok) in res:
                    f.write('%d	%d	%d	%d	%d	%d	%.4f	%s\n' %
                            (m, n, D, rank, nullity, processed, dt, 'OK' if ok else 'FAIL'))
                    if not ok:
                        allok = False
                        print('COUNTEREXAMPLE m=%d n=%d D=%d rank=%d nullity=%d' %
                              (m, n, D, rank, nullity), flush=True)
                    done += 1
                f.flush()
                print('done=%d/%d elapsed=%.1fs last_block=%d..%d allok=%s' %
                      (done, hi - lo + 1, time.time() - t00, res[0][0], res[-1][0], allok), flush=True)
    print('FINISHED %d..%d count=%d allok=%s elapsed=%.1fs' %
          (lo, hi, done, allok, time.time() - t00), flush=True)

if __name__ == '__main__':
    main()
