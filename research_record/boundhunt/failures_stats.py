# Collect known Pcond failures (actual small m=9..29 at own step, small non-actual
# counterexamples from cegis, all admissible failing pairs S_m,t in (D,2D] m=9..29,
# and the D=2309 C_PC counterexample) and compute row-count / density statistics.
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'cegis'))
from pmlib import *
import examples as cexamples

M = 30
PR, D, t, Sall = build_prefixes(M + 1)

def stats(S, tt, rank_it=True):
    S = sorted(S); n = len(S); Dm = S[-1]; g = tt - Dm
    rows = rows_all(S)
    B = Bset(S, tt)
    rkB = rank_rows([rows[k] for k in B]) if rank_it else None
    s = sum(1 for q in S if q < g)
    return dict(n=n, D=Dm, t=tt, g=g, s=s, B=len(B), rankB=rkB,
                ratioB=len(B) / n, ratioD=Dm / n, P=(rkB == n - 1) if rank_it else None)

recs = []
# actual-step failures m=9..29
for m in range(9, 30):
    r = stats(Sall[m], t[m])
    recs.append(dict(name=f'actual_m{m}', **r))
# all admissible failing pairs (S_m,t) for m=9..29, t in (D, 2D], t admissible
# admissible means Allowed(t) (target is a valid next exponent candidate); use cegis predicates
from ar20core import allowed, admissible, fstar_set, bset
for m in range(9, 30):
    Sm = Sall[m]; Dm = Sm[-1]
    for tt in range(Dm + 1, 2 * Dm + 1):
        if not admissible(tt):
            continue
        # skip actual target to avoid duplicate? keep with distinct name
        r = stats(Sm, tt)
        if not r['P']:
            recs.append(dict(name=f'pair_m{m}_t{tt}', **r))
# cegis set negatives that are B failures
ex = cexamples._build_negatives()
for e in ex:
    if e['t'] is None:
        continue
    r = stats(e['S'], e['t'])
    if not r['P']:
        recs.append(dict(name=e['name'], **r))
refl = cexamples.load_reflection()
r = stats(refl['S'], refl['t'])
recs.append(dict(name='D2309', **r))

print('name n D t g s |B| rankB ratioB D/n')
for r in recs:
    if r['name'].startswith('actual_m') or r['name'] == 'D2309' or not r['name'].startswith('pair_m'):
        print(f"{r['name']:36s} {r['n']:4d} {r['D']:5d} {r['t']:5d} {r['g']:3d} {r['s']:3d} {r['B']:5d} {r['rankB']:4d} {r['ratioB']:8.4f} {r['ratioD']:8.4f}")

failnon = [r for r in recs if r['name'].startswith('pair_m') and not r['P']]
print('\n# admissible failing pairs m=9..29:', len([r for r in recs if r['name'].startswith('pair_m')]))
print('max ratioB among those pairs:', max(r['ratioB'] for r in failnon),
      'at', max(failnon, key=lambda r: r['ratioB'])['name'])
print('max ratioB among all known B-failures:', max(r['ratioB'] for r in recs),
      'at', max(recs, key=lambda r: r['ratioB'])['name'])
print('top 12 ratioB failures:')
for r in sorted(recs, key=lambda r: -r['ratioB'])[:12]:
    print(f"  {r['name']:36s} n={r['n']:4d} D={r['D']:5d} |B|={r['B']:5d} ratio={r['ratioB']:.4f} rankB={r['rankB']} n-1={r['n']-1}")
with open(os.path.join(HERE, 'failures_stats.json'), 'w') as f:
    json.dump(recs, f, indent=1, default=str)
