"""Refute N(S) on an actual prime-complete prefix S_342.

S_342 contains 10 and 1165 = 10+1155 (shifted primes 23 and 2333).
For w=e_10+e_1165, F_w mod (x^1155-1)=0, so <w,d_k>=0 for every k not
divisible by 1155.  For admissible t>D, Res(t) contains no multiple of 1155.
Hence w is a nonconstant dual witness for N at every admissible t>D.
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, admissible_t, rank_sub, QS, RQ


def primes_upto(N):
    sieve = bytearray(b'\x01') * (N + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
    return [i for i in range(N + 1) if sieve[i]]


def Res(D, t):
    """Res(t) as in dir20 REPORT_PRIMECOMPLETE (no t-k>r boundary)."""
    return [k for k in range(1, D + 1)
            if any((k - (t - RQ[q])) % q == 0 for q in QS)]


def parity(x):
    return bin(x).count('1') & 1


def main():
    pr = primes_upto(5000)
    m = pr.index(2333) + 1
    S = [(pr[i] - 3) // 2 for i in range(1, m)]   # S_m, |S|=m-1
    D = max(S)
    print('m', m, 'n', len(S), 'D', D, 'contains 10', 10 in S, 'contains 1165', 1165 in S)
    assert D == 1165 and 10 in S and 1165 in S and len(S) == m - 1
    # next shifted prime exponent
    tnext = (pr[m] - 3) // 2
    print('next shifted-prime exponent t=', tnext, 'admissible', admissible_t(tnext),
          '2t+3=', 2 * tnext + 3, 'in (D,2D]', D < tnext <= 2 * D)
    # 10 and 1165 are indices 0 and 340 in sorted S
    pos = {p: i for i, p in enumerate(S)}
    w = (1 << pos[10]) | (1 << pos[1165])
    print('w weight', bin(w).count('1'), 'nonconstant', w != 0 and w != (1 << len(S)) - 1)
    rows = rows_all(S, D)
    # direct check: w orthogonal to all rows except possibly multiples of 1155
    bad = [k for k in range(1, D + 1) if parity(rows[k] & w)]
    print('k with <w,d_k>=1:', bad, '(expected subset of {1155})')
    for t in [tnext] + [x for x in range(D + 1, 2 * D + 1) if admissible_t(x)][:5]:
        R = Res(D, t)
        on = [k for k in R if parity(rows[k] & w)]
        print('t', t, '|Res|', len(R), 'multiples of 1155 in Res', [k for k in R if k % 1155 == 0],
              'w-nonzero rows in Res', on, 'rankRes', rank_sub(rows, R), 'n-1', len(S) - 1)
    # all admissible t in (D,2D]: w is a witness (no multiple of 1155 in Res)
    allt = [x for x in range(D + 1, 2 * D + 1) if admissible_t(x)]
    print('num admissible t in (D,2D]:', len(allt), 'min', min(allt), 'max', max(allt))
    multi = [(t, k) for t in allt for k in Res(D, t) if k % 1155 == 0]
    print('admissible t with a Res multiple of 1155:', multi)
    # rank at the next actual t
    print('rank at tnext =', rank_sub(rows, Res(D, tnext)), 'expected <= n-2 =', len(S) - 2)


if __name__ == '__main__':
    main()
