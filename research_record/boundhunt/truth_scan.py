# Scan actual prefixes m=30..M for Pm and for short-distance-window rank thresholds.
# Writes truth_scan.tsv.
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmlib import *

M = int(sys.argv[1]) if len(sys.argv) > 1 else 200
PR, D, t, Sall = build_prefixes(M + 1)
out = []
t0 = time.time()
for m in range(30, M + 1):
    Sm = Sall[m]; n = len(Sm); Dm = Sm[-1]; tm = (PR[m] - 3) // 2
    rows = rows_all(Sm)
    Bs = Bset(Sm, tm)
    # incremental rank in increasing k
    basis = {}
    rank = 0
    Lstar = None
    Lhalf = None
    for k in Bs:
        r = rows[k]
        while r:
            p = r.bit_length() - 1
            if p in basis:
                r ^= basis[p]
            else:
                basis[p] = r
                rank += 1
                break
        if Lstar is None and rank == n - 1:
            Lstar = k
            break
    # final full rank (if Lstar None, continue all B)
    if Lstar is None:
        for k in Bs:
            r = rows[k]
            while r:
                p = r.bit_length() - 1
                if p in basis:
                    r ^= basis[p]
                else:
                    basis[p] = r
                    rank += 1
                    break
    g = tm - Dm
    s = sum(1 for q in Sm if q < g)
    out.append(dict(m=m, n=n, D=Dm, t=tm, g=g, s=s, sizeB=len(Bs), rankB=rank,
                    P=(rank == n - 1), Lstar=Lstar, ratioB=(len(Bs) / n), ratioD=(Dm / n)))
    if m % 10 == 0 or m <= 35:
        print(m, 'n', n, 'D', Dm, 'g', g, '|B|', len(Bs), 'rank', rank,
              'Lstar', Lstar, 'ratio', round(len(Bs) / n, 3), 'time', round(time.time() - t0, 1), flush=True)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'truth_scan.tsv'), 'w') as f:
    f.write('m\tn\tD\tt\tg\ts\tB\trkB\tP\tLstar\tratioB\n')
    for r in out:
        f.write(f"{r['m']}\t{r['n']}\t{r['D']}\t{r['t']}\t{r['g']}\t{r['s']}\t{r['sizeB']}\t{r['rankB']}\t{r['P']}\t{r['Lstar']}\t{r['ratioB']:.6f}\n")
print('failures:', [r['m'] for r in out if not r['P']])
print('max Lstar:', max((r['Lstar'] or 0) for r in out), 'at', [(r['m'], r['Lstar']) for r in out if r['Lstar'] == max((x['Lstar'] or 0) for x in out)])
print('Lstar/n range:', min(r['Lstar'] / r['n'] for r in out if r['Lstar']), max(r['Lstar'] / r['n'] for r in out if r['Lstar']))
print('Lstar/D range:', min(r['Lstar'] / r['D'] for r in out if r['Lstar']), max(r['Lstar'] / r['D'] for r in out if r['Lstar']))
print('ratioB range:', min(r['ratioB'] for r in out), max(r['ratioB'] for r in out))
print('total time', round(time.time() - t0, 1))
