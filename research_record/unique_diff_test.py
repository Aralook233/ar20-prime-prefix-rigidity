import time


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i, x in enumerate(s) if x]


pr = primes_upto(30000)
for m in [9, 10, 20, 30, 50, 100, 200, 500, 1000, 2000]:
    S = [(pr[i] - 3) // 2 for i in range(1, m)]
    n = len(S)
    t0 = time.time()
    counts = {}
    for i in range(n):
        a = S[i]
        for j in range(i + 1, n):
            d = S[j] - a
            counts[d] = counts.get(d, 0) + 1
    uniq = {d for d, c in counts.items() if c == 1}
    par = list(range(n))
    sz = [1] * n

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    comps = n
    for i in range(n):
        a = S[i]
        for d in uniq:
            j = a + d
            # find index via dict for speed
    idx = {v: i for i, v in enumerate(S)}
    for i, a in enumerate(S):
        for d in uniq:
            j = idx.get(a + d)
            if j is not None:
                ra, rb = find(i), find(j)
                if ra != rb:
                    par[ra] = rb
                    comps -= 1
    from collections import Counter
    # largest component
    cs = Counter(find(i) for i in range(n))
    print("m", m, "n", n, "uniqDiffs", len(uniq), "comps", comps, "largest", max(cs.values()), "sec", round(time.time() - t0, 1), flush=True)
