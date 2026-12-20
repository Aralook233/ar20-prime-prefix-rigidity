"""Run (D,kind,seed) structured-family jobs in parallel; all 484 admissible residues."""
import sys, os, json, time
import multiprocessing as mp
import cpclib as c
import families as f


def work(job):
    D, kind, seed = job
    t0 = time.time()
    S = f.build_S(D, kind, seed)
    n = len(S)
    rows = c.rows_all(S, D)
    rkall = c.rank_rows(rows[1:D + 1])
    bad = []
    for a in c.all_adm_residues():
        r = c.rank_rows([rows[k] for k in c.Res_fast(D, a)])
        if r != n - 1:
            bad.append([a, r, n - 1])
    return {'D': D, 'kind': kind, 'seed': seed, 'n': n, 'rkall': rkall,
            'bad': bad, 't': round(time.time() - t0, 2)}


if __name__ == '__main__':
    inp = sys.argv[1]
    out = sys.argv[2]
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    jobs = json.load(open(inp))
    t0 = time.time()
    with mp.Pool(nproc) as pool, open(out, 'a') as fo:
        for i, res in enumerate(pool.imap_unordered(work, jobs, chunksize=1)):
            fo.write(json.dumps(res) + '\n')
            fo.flush()
            if res['bad']:
                print('FAIL', res, flush=True)
            if i % 20 == 0:
                print('done', i + 1, '/', len(jobs), 'elapsed', round(time.time() - t0, 1), flush=True)
    print('ALL DONE', len(jobs), 'time', round(time.time() - t0, 1), flush=True)
