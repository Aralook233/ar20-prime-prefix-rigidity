import sys
from comb_explore import sieve, d_rows, rank_f2, check

N = 20000
bs = sieve(N + 3)
P = [(p - 3)//2 for p in range(3, N + 1, 2) if bs[p]]

def allbad(q):
    base = P[:q]
    rest = [x for x in base if x != 0]
    bads = []
    for msk in range(1 << len(rest)):
        S = [0] + [rest[i] for i in range(len(rest)) if (msk >> i) & 1]
        if len(S) < 2: continue
        rk, want = check(S)
        if rk != want:
            bads.append((tuple(S), rk, want))
    return bads

if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    bads = allbad(q)
    from collections import Counter
    print('total bad', len(bads), 'by size', sorted(Counter(len(b[0]) for b in bads).items()))
    bads.sort(key=lambda x: (-len(x[0]), x[0]))
    for b in bads[:60]:
        print(b)
