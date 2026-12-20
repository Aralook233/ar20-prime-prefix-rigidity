import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\boundhunt')
from pmlib import *
mmax = int(sys.argv[1])
PR, D, t, S = build_prefixes(mmax)
for m in [int(x) for x in sys.argv[2:]]:
    Sm = S[m]; n = len(Sm); Dm = Sm[-1]
    t0 = time.time()
    rows = rows_all(Sm)
    t1 = time.time()
    r = rank_rows(rows[1:])
    t2 = time.time()
    print('m', m, 'n', n, 'D', Dm, 'rank', r, 'nullity', n - r, 'rows_all_time', round(t1-t0, 2), 'rank_time', round(t2-t1, 2), 'OK', r == n-1, flush=True)
