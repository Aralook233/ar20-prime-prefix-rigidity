"""Second-wave diagnostic facts for the L_x criterion attack."""
from monolib import *
from l_criterion_probe import nullspace_basis, L_rank

P = sieve(2000000)


def L_of_vector(S2, t, x, v):
    S = sorted(list(S2) + [x]); D = S[-1]
    SS = set(S)
    Bk = [k for k in range(1, D + 1) if (t - k) not in SS]
    idx = {a: i for i, a in enumerate(S2)}
    out = []
    for k in Bk:
        bit = 0
        a = idx.get(x - k); b = idx.get(x + k)
        if a is not None:
            bit ^= (v >> a) & 1
        if b is not None:
            bit ^= (v >> b) & 1
        out.append(bit)
    return Bk, out


for (t, S, x) in [(88, [14, 38, 62, 83], 83), (145, [38, 52, 119, 122, 133], 122)]:
    S2 = [v for v in S if v != x]
    D2 = S2[-1]
    n = len(S2)
    Bk, LA = L_of_vector(S2, t, x, (1 << n) - 1)
    print('t', t, 'x', x, '|B(S,t)|', len(Bk), 'L(A\') nonzero?', any(LA),
          'weight L(A\')', sum(LA), 'Bk nonzero at', [k for k, b in zip(Bk, LA) if b][:12])
    # arithmetic structure of S'
    print('  S\'=', S2, ' pairwise distances=', sorted(set(S2[j] - S2[i] for i in range(n) for j in range(i + 1, n))))

# Audit
D = 2309; c = 2307; t = 2330
B = [x for x in range(D + 1) if P[2 * x + 3]]
S = sorted(set(B) | {c - r for r in B if 0 <= c - r <= D and allowed(c - r)} | {D})
rows = rowdict(S)
r = rankB(S, t, S[-1], rows)
print('audit dim C =', len(S) - r, 'n', len(S), 'rank', r)
# repaired
Bt = [x for x in range(t) if P[2 * x + 3]]
S1 = sorted(set(S) | set(Bt))
r1 = rankB(S1, t, S1[-1], rowdict(S1))
print('repaired audit dim C =', len(S1) - r1, 'n', len(S1), 'rank', r1)
# S1 minus one optional composite: pick 2254
S2 = [v for v in S1 if v != 2254]
r2 = rankB(S2, t, S2[-1], rowdict(S2))
print('repaired audit minus 2254 dim C =', len(S2) - r2)

# t=88 gap facts
print('t88: max B_88', max(B for B in [x for x in range(88) if P[2 * x + 3]]),
      'counterexample D=83 g=5, gap to previous true prime exponent=', 88 - 82)
