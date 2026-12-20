# Cheap upper-bound statistic: connected components of the distance graph
# H(S,B) on S with edges p-q in B.  rankB <= n - c(H).  If H is disconnected
# then Pcond necessarily fails.  Test whether disconnectedness equals/accompanies
# all actual failures.
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pmlib import *

PR, D, t, Sall = build_prefixes(35)

def components(S, Bset_):
    n = len(S); par = list(range(n)); comp = n
    idx = {v: i for i, v in enumerate(S)}
    Bs = set(Bset_)
    # all pair differences
    for i in range(n):
        si = S[i]
        for j in range(i + 1, n):
            if S[j] - si in Bs:
                # union
                a = i
                while par[a] != a:
                    par[a] = par[par[a]]; a = par[a]
                b = j
                while par[b] != b:
                    par[b] = par[par[b]]; b = par[b]
                if a != b:
                    par[a] = b; comp -= 1
    return comp

print('m n D t g |B| rankB target comps disconnected')
for m in range(3, 30):
    Sm = Sall[m]; n = len(Sm); tm = (PR[m] - 3) // 2
    Bs = Bset(Sm, tm); rows = rows_all(Sm); rk = rank_rows([rows[k] for k in Bs])
    c = components(Sm, Bs)
    print(m, n, Sm[-1], tm, tm - Sm[-1], len(Bs), rk, n - 1, c, c > 1, 'P' if rk == n - 1 else 'FAIL')

# Chain final D=2309
d = json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
S = sorted(d['S']); tt = d['t']; Dm = S[-1]; Bs = Bset(S, tt)
print('chain final n', len(S), 'D', Dm, 't', tt, 'B', len(Bs), 'comps', components(S, Bs))
