# Reflection-overlap statistics max_c |S cap (c-S)| and the corresponding pair count.
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pmlib import *
from collections import Counter

def refl(S):
    cnt = Counter()
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            cnt[S[i] + S[j]] += 2
    # pairs (p,p) also count if c=2p
    for p in S:
        cnt[2 * p] += 1
    c, m = max(cnt.items(), key=lambda z: z[1])
    return m, c, len(S)

PR, D, t, Sall = build_prefixes(40)
print('m n D maxc overlap frac')
for m in list(range(9, 31)) + [40]:
    n = len(Sall[m]); mxc, c, _ = refl(Sall[m])
    print(m, n, Sall[m][-1], c, mxc, round(mxc / n, 3))
d = json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
S = sorted(d['S']); mxc, c, n = refl(S)
print('chain_final', n, S[-1], c, mxc, round(mxc / n, 3))
# sample bigger actual prefixes
PR2, D2, t2, S2 = build_prefixes(1001)
for m in [50, 100, 200, 500, 1000]:
    mxc, c, n = refl(S2[m])
    print('actual', m, n, S2[m][-1], c, mxc, round(mxc / n, 3))
