import random, time
from gf2 import S_of_m, rank_rows

random.seed(7)
for m in [300, 500, 800, 1000, 1500, 2000, 3000]:
    t0 = time.time()
    S = S_of_m(m); D = max(S); n = len(S); Ss = set(S)
    pos = {q: i for i, q in enumerate(S)}
    dm = [0] * (D + 1)
    for k in range(1, D + 1):
        r = 0
        for i, p in enumerate(S):
            if (p - k in pos) ^ (p + k in pos):
                r |= 1 << i
        dm[k] = r
    bad = []
    hs = random.sample(range(1, D + 1), 30) + [1, 2, 3]
    for h in set(hs):
        t = D + h
        rows = [dm[k] for k in range(1, D + 1) if t - k not in Ss]
        if rank_rows(rows) != n - 1:
            bad.append(h)
    print("m", m, "D", D, "n", n, "bad_random_h", bad,
          "time", round(time.time() - t0, 1), flush=True)
