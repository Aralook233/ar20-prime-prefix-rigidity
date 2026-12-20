# Pure sieve scan of actual D_m, half-gap g_m, |B_m|/n and trailing-16 half-gap
# sums over the whole verified range m<=100000.  No rank computations.
import math, sys

NMAX = 1400000
s = bytearray(b'\x01') * (NMAX + 1)
s[0:2] = b'\x00\x00'
for i in range(2, int(NMAX ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = b'\x00' * (((NMAX - i * i) // i) + 1)
import array
primes = array.array('i')
# 1-indexed list with p[1]=2
primes.extend([2])
for i in range(3, NMAX + 1, 2):
    if s[i]:
        primes.append(i)
M = 100000
assert len(primes) >= M + 1, (len(primes), M)
import bisect
Svals = [(primes[j] - 3) // 2 for j in range(2, M + 1)]  # S_m = Svals[:m-1]
D = [0] * (M + 2); t = [0] * (M + 2)
for m in range(2, M + 2):
    D[m] = (primes[m - 1] - 3) // 2
for m in range(2, M + 1):
    t[m] = D[m + 1]
# m=1: S_1 empty? skip
g = [0] * (M + 1)
for m in range(2, M + 1):
    g[m] = t[m] - D[m]
W = 16
best = None
first_below39 = None
minratio_after168 = None
for m in range(30, M + 1):
    ssum = sum(g[m - W + 1:m + 1])
    if best is None or ssum < best[0]:
        best = (ssum, m)
    if ssum < 39 and first_below39 is None:
        first_below39 = (m, ssum)
    n = m - 1
    sm = bisect.bisect_left(Svals, g[m], 0, n)
    ratioB = (D[m] - n + sm) / n
    if m >= 168 and (minratio_after168 is None or ratioB < minratio_after168[0]):
        minratio_after168 = (ratioB, m)
print('best trailing16 sum over m=30..100000:', best)
print('first m>=30 with sum<39:', first_below39)
print('min ratioB over 168..100000:', minratio_after168)
# find last m with ratioB <= 2 (recompute cheaply from stored values)
lastbelow2 = None
for m in range(30, M + 1):
    n = m - 1
    sm = bisect.bisect_left(Svals, g[m], 0, n)
    rb = (D[m] - n + sm) / n
    if rb <= 2: lastbelow2 = m
print('last m with ratioB<=2:', lastbelow2)
print('trailing16 sum at m=30:', sum(g[30 - W + 1:30 + 1]))
print('D_30', D[30], 'D_100000', D[100000], 'g_100000', g[100000])
