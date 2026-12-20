"""Quick sampled statistics of difference multiplicities for larger m."""
import sys
import time
from collections import Counter
from explore_small import PR


def stats(m):
    S = [(PR[i] - 3) // 2 for i in range(1, m)]
    n = len(S)
    D = S[-1]
    cnt = [0] * (D + 1)
    t0 = time.time()
    for i in range(n):
        a = S[i]
        for j in range(i + 1, n):
            cnt[S[j] - a] += 1
    u = [k for k in range(1, D + 1) if cnt[k] == 1]
    mx = max(cnt)
    return n, D, len(u), u[:20], u[-10:], sorted(set(k % 2 for k in u)), time.time() - t0


if __name__ == "__main__":
    for m in [int(x) for x in sys.argv[1:]]:
        n, D, nu, uhead, utail, par, sec = stats(m)
        print(m, "n", n, "D", D, "uniq", nu, "head", uhead, "tail", utail, "par", par, "sec", round(sec, 2), flush=True)
