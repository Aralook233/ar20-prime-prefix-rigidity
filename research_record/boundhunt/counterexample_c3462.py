# A non-actual, Allowed, Pcond-failing set with |B|/|S| > 2.
# S is the truncated allowed-base quasi-reflection set at c=3462, D=3457:
#   base = { r : 0 <= r <= 1129, Allowed(r) }
#   S = base union { c-r : r in base, 0<=c-r<=D, Allowed(c-r) } union {D}.
# It is NOT PrimeComplete (it has no prime-exponent requirement on the base);
# it is a valid, Allowed counterexample to the row-count threshold |B|<2|S|.
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pmlib import *

QS = (3, 5, 7, 11); RQ = {3: 0, 5: 1, 7: 2, 11: 4}
def allowed(x): return all(not (RQ[q] < x and x % q == RQ[q]) for q in QS)
def admissible(t): return all(t % q != RQ[q] for q in QS)

N = 30000
s = bytearray(b'\x01') * (N + 1); s[0:2] = b'\x00\x00'
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
def isp(x): return x <= N and bool(s[x])

c = 3462; D = 3457
base = [r for r in range(1130) if allowed(r)]
S = set(base)
for p in base:
    z = c - p
    if 0 <= z <= D and allowed(z): S.add(z)
S.add(D); S = sorted(S); n = len(S); Sset = set(S)
assert n == 940 and S[-1] == D and all(allowed(x) for x in S)
rows = rows_all(S)

# certify all failing admissible t in a short window above D
tested = 0; fails = []
for tt in range(D + 1, D + 301):
    if not admissible(tt): continue
    B = [k for k in range(1, D + 1) if tt - k not in Sset]
    rk = rank_rows([rows[k] for k in B]); tested += 1
    if rk < n - 1:
        fails.append(dict(t=tt, g=tt - D, B=len(B), ratioB=len(B) / n,
                          rankB=rk, target=n - 1))
print('n', n, 'D', D, 'tested', tested, 'failing t count', len(fails))
for f in fails:
    print(f, 'P', False)
best = max(fails, key=lambda f: f['ratioB'])
print('max ratioB among these failures', best['ratioB'], 'at t', best['t'])
diffs = [S[i + 1] - S[i] for i in range(n - 1)]
print('trailing16 gap sum', sum(diffs[-16:]), 'last16 max', max(diffs[-16:]))
with open(os.path.join(HERE, 'counterexample_c3462.json'), 'w') as f:
    json.dump(dict(c=c, D=D, n=n, S=S, fails=fails), f)
