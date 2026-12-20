import sys, os, time
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
DMAX = 98

def worker(args):
    lo, hi = args
    sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
    from lib19 import S_of_m, rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ
    S30 = S_of_m(30)
    tail = [y for y in range(56, DMAX + 1) if all(not (y > RQ[q] and (y - RQ[q]) % q == 0) for q in QS)]
    out = []
    for mask in range(lo, hi):
        S = sorted(set(S30) | {tail[i] for i in range(len(tail)) if (mask >> i) & 1})
        D = S[-1]; n = len(S)
        rows = rows_all(S, D)
        for g in range(1, D + 1):
            t = D + g
            if not admissible_t(t): continue
            rF = rank_sub(rows, Fstar_set(D, t, g))
            if rF != n - 1:
                rB = rank_sub(rows, B_set(S, D, t, g))
                out.append((S[:], D, t, g, n, rF, rB, mask))
    return out

if __name__ == '__main__':
    from lib19 import QS, RQ
    tail0 = [y for y in range(56, DMAX + 1) if all(not (y > RQ[q] and (y - RQ[q]) % q == 0) for q in QS)]
    total = 1 << len(tail0)
    print("DMAX", DMAX, "tail", len(tail0), "total", total, flush=True)
    chunk = 2048
    jobs = [(lo, min(total, lo + chunk)) for lo in range(0, total, chunk)]
    allres = []
    with ProcessPoolExecutor(max_workers=10) as ex:
        for res in ex.map(worker, jobs):
            allres.extend(res)
            if res:
                for r in res:
                    print("FAIL", r, flush=True)
    print("TOTAL", len(allres))
    for r in allres:
        print(r)
