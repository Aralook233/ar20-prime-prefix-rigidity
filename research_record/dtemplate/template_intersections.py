"""Dimension of W ∩ V_template for component-constant space W.

W = {w : w is constant on every connected component of G_uniq} has dim = #components.
For a template subspace V (periodic q, reflection about c=2307, mod4 span)
we compute dim(W ∩ V) by union-find on the component variables.
A value > 1 (periodic/mod4) or > 0 (reflection) means that W contains a
nonconstant low-complexity template vector.  Such a vector still has a
nonempty syndrome whenever full rigidity holds; this table only checks whether
the *partition* has a template-symmetry explanation.
"""
import sys
import numpy as np
import pandas as pd

OUT = "out/"
s = pd.read_csv(OUT + "summary.csv")
c = pd.read_csv(OUT + "components_nontriv.csv")


def primes_upto(n):
    ss = bytearray(b"\x01") * (n + 1)
    ss[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if ss[i]:
            ss[i * i::i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i, x in enumerate(ss) if x]


PR = primes_upto(30000)
QMAX = 16
out_rows = []
for m in range(9, 2001):
    S = [(PR[i] - 3) // 2 for i in range(1, m)]
    n = len(S)
    idx = {v: i for i, v in enumerate(S)}
    for g in ("GU", "HB"):
        rows = c[(c.m == m) & (c.graph == g)]
        comp_of = [-1] * n
        used_ids = []
        for _, row in rows.iterrows():
            cid = int(row.comp_id)
            used_ids.append(cid)
            for v in str(row.comp_support).split(";"):
                comp_of[idx[int(v)]] = cid
        # assign singleton components the smallest unused ids (CSV comp ids are
        # original DSU ids, so singleton ids can sit below/inside the used range)
        used_set = set(used_ids)
        free_ids = []
        k = 0
        while len(free_ids) < n - len(used_ids) and k <= n + 1:
            if k not in used_set:
                free_ids.append(k)
            k += 1
        fi = 0
        for i in range(n):
            if comp_of[i] == -1:
                comp_of[i] = free_ids[fi]
                fi += 1
        r = len(set(comp_of))
        # number of components from the summary should match
        expected_r = int(s.loc[s.m == m, "gu_comps" if g == "GU" else "hb_comps"].iloc[0])
        assert r == expected_r, (m, g, r, expected_r)
        assert max(comp_of) < r, (m, g, max(comp_of), r)
        par = list(range(r))
        extra = r

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                par[ra] = rb

        def norbits():
            return len({find(i) for i in range(r)})

        dims = {}
        for q in range(2, QMAX + 1):
            par[:] = list(range(r))
            groups = {}
            for i, a in enumerate(S):
                groups.setdefault(a % q, []).append(comp_of[i])
            for lst in groups.values():
                for x in lst[1:]:
                    union(lst[0], x)
            dims[q] = norbits()
        # reflection about c=2307: w(a)=w(2307-a) if partner in S; else w(a)=0.
        par[:] = list(range(r))
        # use a virtual zero node r: components containing an unpaired a attach to the zero node
        par.append(r)
        zero = r
        for i, a in enumerate(S):
            b = 2307 - a
            if b in idx:
                union(comp_of[i], comp_of[idx[b]])
            else:
                union(comp_of[i], zero)
        roots = {find(i) for i in range(r)}
        d_refl = len(roots - {find(zero)})
        rec = {"m": m, "graph": g, "r": r}
        for q in range(2, QMAX + 1):
            rec["dim_q%d" % q] = dims[q]
        rec["dim_refl2307"] = d_refl
        rec["dim_mod4_span"] = 2 if int(s.loc[s.m == m, "mod4_const_gu" if g == "GU" else "mod4_const_hb"].iloc[0]) == 1 else 1
        out_rows.append(rec)
    if m % 200 == 0:
        print("done", m, flush=True)

df = pd.DataFrame(out_rows)
df.to_csv("template_intersections.csv", index=False)
print("shape", df.shape)
for g in ("GU", "HB"):
    z = df[df.graph == g]
    print(g, "dim_q>1 counts per q:", {q: int((z["dim_q%d" % q] > 1).sum()) for q in range(2, QMAX + 1)})
    print(g, "dim_refl2307>0 count:", int((z.dim_refl2307 > 0).sum()), "max", z.dim_refl2307.max())
    print(g, "dim_qmax distribution:", z["dim_q16"].describe().to_dict())
    print(g, "rows with some dim_q>1 m list (up to 40):", z.loc[(z[[f"dim_q{q}" for q in range(2, QMAX + 1)]].max(axis=1) > 1), "m"].tolist()[:40])
    print(g, "max dim over q>2:", int(z[[f"dim_q{q}" for q in range(3, QMAX + 1)]].max().max()))
