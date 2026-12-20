import sys, os, time
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DMAX = int(os.environ.get('DIR19_DMAX', '98'))

def worker(args):
    lo, hi = args
    sys.path.insert(0, HERE)
    from lib19 import S_of_m, rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ
    S30 = S_of_m(30)
    tail = [y for y in range(56, DMAX + 1) if all(not (y > RQ[q] and (y - RQ[q]) % q == 0) for q in QS)]
    cnt = 0; nf = 0; nq = 0; exF = []; exQ = None
    for mask in range(lo, hi):
        S = sorted(set(S30) | {tail[i] for i in range(len(tail)) if (mask >> i) & 1})
        D = S[-1]; n = len(S)
        rows = rows_all(S, D)
        for g in range(1, D + 1):
            t = D + g
            if not admissible_t(t): continue
            rF = rank_sub(rows, Fstar_set(D, t, g))
            if rF != n - 1:
                nf += 1
                if len(exF) < 3: exF.append((D, t, g, n))
                rB = rank_sub(rows, B_set(S, D, t, g))
                if rB != n - 1:
                    nq += 1
                    exQ = (S, D, t, g, rF, rB); break
        cnt += 1
        if exQ: break
    return (cnt, nf, nq, exF, exQ)

if __name__ == '__main__':
    t0 = time.time()
    from lib19 import QS, RQ
    tail0 = [y for y in range(56, DMAX + 1) if all(not (y > RQ[q] and (y - RQ[q]) % q == 0) for q in QS)]
    total = 1 << len(tail0)
    print("DMAX", DMAX, "tail", len(tail0), "total", total, flush=True)
    chunk = 2048
    jobs = [(lo, min(total, lo + chunk)) for lo in range(0, total, chunk)]
    done = 0; nf = 0; nq = 0; exF = []; exQ = None
    with ProcessPoolExecutor(max_workers=10) as ex:
        for cnt, f, q, ef, eq in ex.map(worker, jobs):
            done += cnt; nf += f; nq += q
            for e in ef:
                if len(exF) < 10: exF.append(e)
            if eq: exQ = eq; print("Q FAILURE", eq, flush=True); break
            print("done", done, "/", total, "F*fails", nf, "Qfails", nq, "time", time.time() - t0, flush=True)
    print("FINISHED done", done, "F*fails", nf, "Qfails", nq, "examplesF", exF, "exQ", exQ, "time", time.time() - t0)
