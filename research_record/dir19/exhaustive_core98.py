import sys, os, time, itertools
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

def tail_allowed(D):
    from lib19 import QS, RQ
    return [y for y in range(56, D + 1) if all(not (y > RQ[q] and (y - RQ[q]) % q == 0) for q in QS)]

def worker(args):
    lo, hi = args
    sys.path.insert(0, HERE)
    from lib19 import S_of_m, rows_all, Fstar_set, admissible_t, rank_sub
    S30 = S_of_m(30)
    tail = tail_allowed(98)  # fixed maximal allowed tail up to 98
    assert tail[-1] == 98, tail[-3:]
    cnt = 0; bad = None
    for mask in range(lo, hi):
        S = sorted(set(S30) | {tail[i] for i in range(len(tail)) if (mask >> i) & 1})
        D = S[-1]; n = len(S)
        rows = rows_all(S, D)
        for g in range(1, D + 1):
            t = D + g
            if not admissible_t(t): continue
            if rank_sub(rows, Fstar_set(D, t, g)) != n - 1:
                bad = (S, D, t, g); break
        cnt += 1
        if bad: break
    return (cnt, bad)

if __name__ == '__main__':
    t0 = time.time()
    tail = tail_allowed(98)
    total = 1 << len(tail)
    print("tail size", len(tail), "total", total, flush=True)
    chunk = 4096
    jobs = [(lo, min(total, lo + chunk)) for lo in range(0, total, chunk)]
    bad = None; done = 0
    with ProcessPoolExecutor(max_workers=10) as ex:
        for cnt, b in ex.map(worker, jobs):
            done += cnt
            if b:
                bad = b; print("FOUND FAILURE", b, flush=True)
                break
            if done % 16384 == 0 or done == total:
                print("done", done, "/", total, "time", time.time() - t0, flush=True)
    print("FINISHED done", done, "bad", bad, "time", time.time() - t0)
