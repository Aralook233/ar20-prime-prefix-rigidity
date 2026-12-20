"""Redteam exploration: combinatorial rank of distance-parity vectors d_k on subsets S of shifted primes."""
import random, sys

def sieve(n):
    bs = bytearray(b'\x01') * (n + 1)
    bs[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5) + 1):
        if bs[i]:
            bs[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
    return bs

def rank_f2(rows):
    piv = {}
    for r in rows:
        while r:
            b = r.bit_length() - 1
            if b in piv:
                r ^= piv[b]
            else:
                piv[b] = r
                break
    return len(piv)

def d_rows(S):
    """S sorted list of exponents; return row masks for each positive difference."""
    n = len(S)
    rows = {}
    for i in range(n):
        si = S[i]
        for j in range(i+1, n):
            k = S[j] - si
            rows[k] = rows.get(k, 0) ^ (1 << i) ^ (1 << j)
    return [r for r in rows.values() if r]

def check(S):
    n = len(S)
    rk = rank_f2(d_rows(S))
    return rk, n - 1

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    bs = sieve(N + 3)
    P = [(p - 3)//2 for p in range(3, N + 1, 2) if bs[p]]
    print('num prime positions <=', (N-3)//2, ':', len(P))
    # all subsets of first q prime positions containing 0
    for q in range(1, min(15, len(P)) + 1):
        base = P[:q]
        bad = 0; tot = 0
        # fix include element 0 (position 0 = prime 3)
        rest = [x for x in base if x != 0]
        for msk in range(1 << len(rest)):
            S = [0] + [rest[i] for i in range(len(rest)) if (msk >> i) & 1]
            if len(S) < 2: continue
            rk, want = check(S)
            tot += 1
            if rk != want:
                bad += 1
                if bad <= 5:
                    print('  BAD', q, S, 'rank', rk, 'want', want)
        print('prefix', q, 'subsets with 0:', tot, 'bad:', bad, flush=True)
