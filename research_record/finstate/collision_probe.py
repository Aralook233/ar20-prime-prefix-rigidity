"""Find the first collision in the shifted-prime prefix modulo 1155.

S_m = {(p_i-3)/2 : i=2..m}.  A collision p == p' (mod 1155) means the
two shifted primes differ by 2310.  It yields a nonconstant w whose
correlation support lies in 1155*Z, hence N fails.
"""
import time

LIMIT = 20000000
t0 = time.time()
sieve = bytearray(b'\x01') * (LIMIT + 1)
sieve[0:2] = b'\x00\x00'
for i in range(2, int(LIMIT ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = b'\x00' * (((LIMIT - i * i) // i) + 1)
# shifted prime exponents s >= 0 with p=2s+3 prime
S = [s for s in range(3, (LIMIT - 3) // 2 + 1) if sieve[2 * s + 3]]
print('num shifted primes up to p=', LIMIT, ':', len(S), 'time', round(time.time() - t0, 1))
seen = {}
first = None
for idx, s in enumerate(S):
    r = s % 1155
    if r in seen and first is None:
        prev = seen[r]
        first = (idx, prev, s, r)
        print('FIRST COLLISION: shifted primes', 2 * prev + 3, 2 * s + 3,
              'exponents', prev, s, 'residue', r, 'difference', s - prev)
        print('prefix size m (number of shifted primes through s) =', idx + 1,
              '; this is p-index', idx + 2)
        break
    seen[r] = s
print('done, time', round(time.time() - t0, 1))
