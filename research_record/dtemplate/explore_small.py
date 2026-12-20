"""Exploratory diagnostics for the unique-difference graph on actual prefixes S_m."""
import sys
from collections import Counter


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i, x in enumerate(s) if x]


PR = primes_upto(30000)


def Sm(m):
    # |S_m| = m-1: primes p_2..p_m, exponents (p-3)/2
    return [(PR[i] - 3) // 2 for i in range(1, m)]


def dsu_components(n, edges):
    par = list(range(n))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            par[ri] = rj
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return sorted(groups.values(), key=lambda g: (-len(g), g))


if __name__ == "__main__":
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    for m in range(9, mmax + 1):
        S = Sm(m)
        n = len(S)
        D = S[-1]
        t = (PR[m] - 3) // 2  # D_{m+1}
        idx = {v: i for i, v in enumerate(S)}
        cnt = Counter()
        for i in range(n):
            for j in range(i + 1, n):
                cnt[S[j] - S[i]] += 1
        uniq = {d for d, c in cnt.items() if c == 1}
        edges_u = [(i, j) for i in range(n) for j in range(i + 1, n)
                   if S[j] - S[i] in uniq]
        Bset = {k for k in range(1, D + 1) if t - k not in idx}
        edges_b = [(i, j) for (i, j) in edges_u if S[j] - S[i] in Bset]
        cu = dsu_components(n, edges_u)
        cb = dsu_components(n, edges_b)
        su = sorted([len(c) for c in cu], reverse=True)
        sb = sorted([len(c) for c in cb], reverse=True)
        print(f"m={m} n={n} D={D} t={t} |uniq|={len(uniq)} |B|={len(Bset)} "
              f"GU:r={len(cu)} sizes={su[:12]} | HB:r={len(cb)} sizes={sb[:12]}",
              flush=True)
