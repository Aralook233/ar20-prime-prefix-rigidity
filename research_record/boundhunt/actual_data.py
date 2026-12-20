# Actual-prefix failure data m=9..29 (and 3..8 for calibration):
# exact nullspace witnesses, defect sets T_w, support/T-window statistics.
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmlib import *

PR, D, t, S = build_prefixes(40)
out = []
for m in range(3, 30):
    Sm = S[m]; n = len(Sm); Dm = Sm[-1]; tm = (PR[m] - 3) // 2
    rows = rows_all(Sm)
    B = Bset(Sm, tm)
    E = Eset(Sm, tm)
    rankB = rank_rows([rows[k] for k in B])
    rankAll = rank_rows(rows[1:])
    bas = rref_null([rows[k] for k in B], n)
    ws = norm_witnesses([rows[k] for k in B], n)
    isfail = rankB < n - 1
    rec = dict(m=m, n=n, D=Dm, t=tm, g=tm - Dm, sizeB=len(B), sizeE=len(E),
               rankB=rankB, rankAll=rankAll, nullityB=len(bas),
               num_norm=len(ws), P=(rankB == n - 1))
    wl = []
    if isfail:
        for w in ws:
            W = [Sm[i] for i in range(n) if (w >> i) & 1]
            T = T_of_w(rows, w, Dm)
            wl.append(dict(wt=len(W), W=W, T=T, tT=len(T),
                           Tmin=(T[0] if T else 0), Tmax=(T[-1] if T else 0),
                           Wmin=min(W), Wmax=max(W),
                           Tspan=(T[-1] - T[0] if T else 0),
                           Wspan=max(W) - min(W),
                           TEout=[k for k in T if k not in set(E)],
                           tight=(T == sorted([tm - p for p in W]))))
        rec['wit'] = wl
        rec['minwt'] = min(x['wt'] for x in wl)
        rec['minT'] = min(x['tT'] for x in wl)
        rec['maxT'] = max(x['tT'] for x in wl)
        rec['minTmin'] = min(x['Tmin'] for x in wl)
        rec['maxTmax'] = max(x['Tmax'] for x in wl)
        rec['maxWmin'] = max(x['Wmin'] for x in wl)
        rec['minWmax'] = min(x['Wmax'] for x in wl)
        # best (smallest) support window width and top-tail count
        rec['min_Wspan'] = min(x['Wspan'] for x in wl)
        rec['max_Wmin'] = max(x['Wmin'] for x in wl)
        # minimal window length containing some witness support (as consecutive ints)
        rec['min_window_len_for_some_support'] = min(x['Wspan'] + 1 for x in wl)
        # how many top elements are enough to contain some witness support
        rec['min_top_elements'] = min(sum(1 for q in Sm if q >= x['Wmin']) for x in wl)
        # smallest j such that some witness vanishes on S_{j-1} (support only in S_j..S_m)
        rec['min_j_support'] = min(Sm.index(x['Wmin']) + 1 for x in wl) if wl else None
        rec['TEout_total'] = sum(len(x['TEout']) for x in wl)
        rec['all_T_subset_E'] = all(len(x['TEout']) == 0 for x in wl)
    out.append(rec)

print('m n D t g |B| |E| rankB rankAll nullityB numW P minwt minT maxT minTmin maxTmax maxWmin minWmax minWspan minwindow mintop')
for r in out:
    if r['P']:
        print(f"{r['m']:2d} {r['n']:2d} {r['D']:3d} {r['t']:3d} {r['g']:2d} {r['sizeB']:3d} {r['sizeE']:3d} {r['rankB']:3d} {r['rankAll']:3d} {r['nullityB']:3d} {r['num_norm']:3d} PASS")
    else:
        print(f"{r['m']:2d} {r['n']:2d} {r['D']:3d} {r['t']:3d} {r['g']:2d} {r['sizeB']:3d} {r['sizeE']:3d} {r['rankB']:3d} {r['rankAll']:3d} {r['nullityB']:3d} {r['num_norm']:3d} FAIL "
              f"{r['minwt']:2d} {r['minT']:2d} {r['maxT']:2d} {r['minTmin']:2d} {r['maxTmax']:2d} {r['maxWmin']:2d} {r['minWmax']:2d} {r['min_Wspan']:2d} {r['min_window_len_for_some_support']:2d} {r['min_top_elements']:2d}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'actual_data.json'), 'w') as f:
    json.dump(out, f, indent=1)

print('\nDetailed witnesses for actual failures m=9..29:')
for r in out:
    if r['m'] >= 9 and not r['P']:
        print(f"\nm={r['m']} D={r['D']} t={r['t']} g={r['g']} rankB={r['rankB']}/{r['n']-1} numW={len(r['wit'])}")
        for x in r['wit']:
            print(f"  wt={x['wt']:2d} W={x['W']} T={x['T']} |T|={x['tT']} Tspan={x['Tspan']} tight={x['tight']}")
