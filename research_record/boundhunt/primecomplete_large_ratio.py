# Search the full quasi-reflection set at axis c=10392, D=10387 for a Pcond
# failure.  If one exists it is PrimeComplete, Allowed, contains S30, and has
# |B|/n > 2, refuting the row-count threshold |B|<2n already inside the
# chain's hypothesis class.
import sys, os, time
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

c = 10392; D = 10387
base = [r for r in range(D + 1) if isp(2 * r + 3)]
S = set(base)
for p in base:
    z = c - p
    if 0 <= z <= D and allowed(z): S.add(z)
S.add(D); S = sorted(S); n = len(S); Sset = set(S)
print('D', D, 'n', n, 'base', len(base), flush=True)
t0 = time.time(); rows = rows_all(S)
print('rows built', round(time.time() - t0, 1), flush=True)
tested = 0; fails = []
for tt in range(D + 1, D + 401):
    if not admissible(tt): continue
    B = [k for k in range(1, D + 1) if tt - k not in Sset]
    rk = rank_rows([rows[k] for k in B]); tested += 1
    if rk < n - 1:
        fails.append((tt, tt - D, len(B), rk))
        print('FAIL t', tt, 'g', tt - D, 'B', len(B), 'ratioB', round(len(B) / n, 3),
              'rank', rk, 'n-1', n - 1, flush=True)
    elif tested <= 3:
        print('pass t', tt, 'B', len(B), 'ratioB', round(len(B) / n, 3), 'rank', rk, flush=True)
print('tested', tested, 'fails', len(fails), 'time', round(time.time() - t0, 1), flush=True)
