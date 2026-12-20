"""Print detail for small m: unique differences, GU components, template checks."""
import sys
from collections import Counter
from explore_small import PR, Sm, dsu_components


def analyze(m):
    S = Sm(m)
    n = len(S)
    D = S[-1]
    t = (PR[m] - 3) // 2
    idx = {v: i for i, v in enumerate(S)}
    cnt = Counter()
    for i in range(n):
        for j in range(i + 1, n):
            cnt[S[j] - S[i]] += 1
    uniq = sorted(d for d, c in cnt.items() if c == 1)
    Bset = {k for k in range(1, D + 1) if t - k not in idx}
    edges = [(S.index(next(x for x in S if False)) if False else None, None)]
    edges = []
    for d in uniq:
        for a in S:
            if a + d in idx:
                edges.append((a, a + d, d))
    par = list(range(n))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for a, b, d in edges:
        ra, rb = find(idx[a]), find(idx[b])
        if ra != rb:
            par[ra] = rb
    groups = {}
    for i, v in enumerate(S):
        groups.setdefault(find(i), []).append(v)
    comps = sorted([sorted(g) for g in groups.values()], key=lambda g: (-len(g), g))
    print(f"m={m} n={n} D={D} t={t} uniq={uniq}")
    print(f"   parity of uniq: {sorted(set(d % 2 for d in uniq))}; "
          f"inB={sorted(set(uniq) & Bset)}")
    for g in comps:
        if len(g) > 1:
            print(f"   nontriv comp size {len(g)}: {g}")
    # mod-4 template: w(a)=a mod 2
    parvec = [v % 2 for v in S]
    ok_const = all(parvec[idx[a]] == parvec[idx[b]] for a, b, d in edges)
    print(f"   mod4 parity vector constant on GU comps? {ok_const}")


if __name__ == "__main__":
    a = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    b = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    for m in range(a, b + 1):
        analyze(m)
