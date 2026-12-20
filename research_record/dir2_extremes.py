"""Dump the extreme cases (large witness exponent) of the direction-2 scan."""
import sys
from collections import Counter
import sympy as sp
from dir2_fastscan import analyze_m

lo, hi = int(sys.argv[1]), int(sys.argv[2])
N = hi * 30 + 10000
ps = list(sp.primerange(3, N))
A = 0
for p in ps[:8]:
    A |= 1 << ((p - 3) // 2)
rows = []
for m in range(9, hi + 1):
    if m > 9:
        A |= 1 << ((ps[m - 2] - 3) // 2)
    if m < lo:
        continue
    for c in analyze_m(m, A):
        rows.append(c)

print("total", len(rows), "inconsistent", sum(1 for c in rows if c.inc))
print("cases with delta >= 11:")
for c in rows:
    d = c.e_star - c.t if c.inc else None
    if c.inc and d >= 11:
        print("m=%d h=%d t=%d nvars=%d e*=%d delta=%d rank=%d h-delta=%d"
              % (c.m, c.h, c.t, c.nvars, c.e_star, d, c.rank, c.h - d))
print("cases with e* >= 21:")
for c in rows:
    if c.inc and c.e_star >= 21:
        print("  m=%d h=%d t=%d nvars=%d e*=%d delta=%d rank=%d"
              % (c.m, c.h, c.t, c.nvars, c.e_star, c.e_star - c.t, c.rank))
# distributions conditioned on rank type
print("nvars/rank table:")
tab = Counter((c.nvars, c.rank, c.inc) for c in rows)
for k, v in sorted(tab.items()):
    print("   ", k, v)
# Is rank == nvars often?
print("rank==nvars count:", sum(1 for c in rows if c.rank == c.nvars),
      " rank<nvars:", sum(1 for c in rows if c.rank < c.nvars),
      " rank>nvars:", sum(1 for c in rows if c.rank > c.nvars))
# cases where first inconsistency has rank<nvars (affine but not full rank)
print("cases with e* where rank<nvars:")
for c in rows:
    if c.inc and c.rank < c.nvars:
        print("   m=%d h=%d t=%d nvars=%d e*=%d rank=%d" % (c.m, c.h, c.t, c.nvars, c.e_star, c.rank))
