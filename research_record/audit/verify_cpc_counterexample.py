"""Independent check of the D=2309, t=2330 counterexample to C_PC.

Pure Python; does not import any project module.  Implements definitions
straight from the Lean source:
  Allowed(x)  = no q in {3,5,7,11} with (q-3)/2 < x and x % q = (q-3)/2
  d_k(p)      = [p-k in S] + [p+k in S] (mod 2), p in S
  B(S,t)      = {k in [1,D] : t-k not in S}   (so Pcond asks all k in B)
  PrimeComplete(S) = every r<=D with 2r+3 prime is in S
"""
import json, os

QS = (3, 5, 7, 11)
RQ = {q: (q - 3) // 2 for q in QS}

def sieve(N):
    s = bytearray(b'\x01') * (N + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i*i::i] = b'\x00' * (((N - i*i) // i) + 1)
    return s

N = 8000
SP = sieve(N)
def isp(x): return x >= 2 and x <= N and bool(SP[x])
def allowed(x):
    return all(not (RQ[q] < x and x % q == RQ[q]) for q in QS)
def admissible(t): return allowed(t)

def rows_all(S, D):
    n = len(S); pos = {p: i for i, p in enumerate(S)}
    rows = [0] * (D + 1)
    for i in range(n):
        for j in range(i + 1, n):
            rows[S[j] - S[i]] ^= (1 << i) | (1 << j)
    return rows

def rank_rows(rs):
    basis = {}
    for r in rs:
        while r:
            p = r.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = r
                break
            r ^= b
    return len(basis)

D = 2309
c = 2307
t = 2330
g = t - D
base = [r for r in range(D + 1) if allowed(r) and isp(2 * r + 3)]
S = set(base)
for p in list(base):
    z = c - p
    if 0 <= z <= D and allowed(z):
        S.add(z)
S.add(D)
S = sorted(S)
Sset = set(S)
n = len(S)
print('D', D, 'c', c, 't', t, 'g', g)
print('|base|', len(base), '|S|', n, 'maxS', max(S), 'allunique', len(Sset) == n)
S30 = [0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35,
       38, 40, 43, 47, 49, 50, 52, 53, 55]
print('S30 subset S:', set(S30) <= Sset)
print('all S allowed:', all(allowed(x) for x in S))
print('D allowed:', allowed(D))
pc_viol = [r for r in range(D + 1) if isp(2 * r + 3) and r not in Sset]
print('PrimeComplete violations:', pc_viol[:10], 'count', len(pc_viol))
print('t compatible:', t > max(S), 'admissible:', admissible(t))
print('t < 2D:', t < 2 * D, 't>2D:', t > 2 * D)

rows = rows_all(S, D)
B = [k for k in range(1, D + 1) if (t - k) not in Sset]
rB = rank_rows([rows[k] for k in B])
rall = rank_rows(rows[1:D + 1])
print('|B|', len(B), 'rankB', rB, 'n-1', n - 1, 'deficiency', (n - 1) - rB)
print('rank all rows', rall, 'nullity_all', n - rall)

W0 = [47, 49, 50, 52, 53, 55, 2252, 2254, 2255, 2257, 2258, 2260]
print('W0 subset S:', all(p in Sset for p in W0), 'weight', len(W0))
idx = {p: i for i, p in enumerate(S)}
w = 0
for p in W0:
    assert p in Sset
    w ^= 1 << idx[p]
def parity(x): return bin(x).count('1') & 1
viol = [k for k in B if parity(rows[k] & w)]
print('B-row violations of w:', viol[:10], 'count', len(viol))
print('w nonconstant:', w != 0 and w != (1 << n) - 1)
print('w is in kernel of B rows:', len(viol) == 0, '=> Pcond fails at (S,t):', len(viol) == 0 and 0 < len(W0) < n)

# F* and Res at this t, from the dir20 formula.
Res = [k for k in range(1, D + 1) if any((k - (t - RQ[q])) % q == 0 for q in QS)]
F = [k for k in range(1, D + 1) if k < g or
     any(RQ[q] < t - k and (t - k) % q == RQ[q] for q in QS)]
print('|Res|', len(Res), 'rankRes', rank_rows([rows[k] for k in Res]))
print('|F*|', len(F), 'rankF', rank_rows([rows[k] for k in F]))
print('Res subset F*:', set(Res) <= set(F), 'F* subset B:', set(F) <= set(B))
print('w orthogonal to F*:', all(parity(rows[k] & w) == 0 for k in F))
print('w orthogonal to Res:', all(parity(rows[k] & w) == 0 for k in Res))
T = [k for k in range(1, D + 1) if parity(rows[k] & w)]
print('|T_w|', len(T), 'T_w subset [1,D]')
print('missing nonzero residues per q:',
      {q: [u for u in range(1, q) if u not in {k % q for k in T}] for q in QS})

# structural checks on the construction
print('reflection axis c mod q == 2*rq mod q:',
      [(c % q, (2 * RQ[q]) % q) for q in QS])
print('c in S?', c in Sset, '  0 in S?', 0 in Sset, ' D in S?', D in Sset)
# how many S points are "new" reflections not prime exponents?
print('reflected extra count:', len([x for x in S if x not in set(base)]))
out = {
    'D': D, 'c': c, 't': t, 'g': g, 'n': n, '|base|': len(base), '|B|': len(B),
    'rankB': rB, 'target_rank': n - 1, 'deficiency': (n - 1) - rB,
    'rank_all_rows': rall, 'W0': W0, 'w_weight': len(W0),
    'B_violations': viol[:20], 'S30_subset': set(S30) <= Sset,
    'all_allowed': all(allowed(x) for x in S),
    'PrimeComplete_violations': pc_viol[:10],
    'admissible_t': admissible(t), 't_gt_D': t > max(S),
    '|Res|': len(Res), 'rankRes': rank_rows([rows[k] for k in Res]),
    '|F|': len(F), 'rankF': rank_rows([rows[k] for k in F]),
    'Res_subset_F': set(Res) <= set(F), 'F_subset_B': set(F) <= set(B),
    'missing_nonzero_residues': {str(q): [u for u in range(1, q) if u not in {k % q for k in T}] for q in QS},
}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_cpc_counterexample.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1)
print('saved', p)
