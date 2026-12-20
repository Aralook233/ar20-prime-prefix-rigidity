"""Check that the F_{2^t}^* pair-system rank is independent of t (t >= t_min)."""
import sys

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *
from probe_field_pairs import system_rows

print('m t N pairs rank nullity')
for m in range(8, 15):
    S = S_of_m(m)
    n = len(S)
    D = max(S)
    t = 1
    while (1 << t) - 1 <= 2 * D:
        t += 1
    for tt in range(t, t + 3):
        F, N, pairs, zeros, rows = system_rows(tt, S)
        print(m, tt, N, len(pairs), rank(rows), n - rank(rows))
