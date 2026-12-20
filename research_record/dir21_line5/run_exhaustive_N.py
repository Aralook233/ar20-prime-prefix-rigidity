"""Exhaustive N(S) test (near residues a with representative t in (D,2D]) for all
prime-complete allowed S with sup S = D in [DMIN, DMAX].

N(S): for every admissible t in (D,2D], rows {d_k : k in Res(t)} have rank |S|-1.
Residues a mod 1155 used: near_residues(D) (admissible classes represented in (D,2D]).
"""
import sys, os, json, time
import multiprocessing as mp
import cpclib as c


def chunk_work(job):
    D, masks = job
    base = c.prime_exps(D)
    rough = c.rough_exps(D)
    if D in base:
        free = [r for r in rough if r < D]
        need = []
    else:
        free = [r for r in rough if r < D]
        need = [D]
    nfree = len(free)
    residues = c.near_residues(D)
    out = []
    for mask in masks:
        if mask >= (1 << nfree):
            continue
        S = list(base)
        if need:
            S.append(D)
        S.extend(free[i] for i in range(nfree) if (mask >> i) & 1)
        S.sort()
        n = len(S)
        rows = c.rows_all(S, D)
        bad = []
        for a in residues:
            r = c.rank_rows([rows[k] for k in c.Res_fast(D, a)])
            if r != n - 1:
                bad.append([a, r, n - 1])
        if bad:
            out.append({'D': D, 'mask': mask, 'n': n, 'bad': bad, 'S': S})
    return D, len(masks), out


if __name__ == '__main__':
    dmin = int(sys.argv[1])
    dmax = int(sys.argv[2])
    outfile = sys.argv[3]
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    chunk = int(sys.argv[5]) if len(sys.argv) > 5 else 32
    jobs = []
    for D in range(dmin, dmax + 1):
        if not c.allowed(D):
            continue
        base = c.prime_exps(D)
        rough = c.rough_exps(D)
        nfree = len([r for r in rough if r < D])
        nmask = 1 << nfree
        for s in range(0, nmask, chunk):
            jobs.append((D, list(range(s, min(s + chunk, nmask)))))
    print('total jobs', len(jobs), 'total sets', sum(len(m) for _, m in jobs), flush=True)
    t0 = time.time()
    done = 0
    nbad = 0
    with mp.Pool(nproc) as pool, open(outfile, 'a') as fo:
        for D, cnt, out in pool.imap_unordered(chunk_work, jobs, chunksize=1):
            done += cnt
            for x in out:
                fo.write(json.dumps(x) + '\n')
                nbad += 1
                print('NFAIL', x['D'], 'mask', x['mask'], 'n', x['n'], 'bad', x['bad'][:5], flush=True)
            fo.write(json.dumps({'progress': True, 'done': done}) + '\n')
            fo.flush()
            if done % 2000 < chunk:
                print('progress', done, 'elapsed', round(time.time() - t0, 1), 'nbad', nbad, flush=True)
    print('EXHAUSTIVE N DONE sets', done, 'fails', nbad, 'time', round(time.time() - t0, 1), flush=True)
