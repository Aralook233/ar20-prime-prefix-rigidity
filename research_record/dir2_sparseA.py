"""Test specific sparse A supported on prime positions (A_0=1) against all
symmetric H of small degree; do any consistent cases exist?"""
import sympy as sp
from dir2_anyA import formal_div_bits, first_incons, K, isprime

def test_A(abits, hmax=8, verbose=False):
    consistent = []
    tot = 0
    for h in range(2, hmax + 1):
        free = h // 2
        for mask in range(1 << free):
            H = 1 | (1 << h)
            for i in range(1, free + 1):
                if (mask >> (i - 1)) & 1:
                    H |= 1 << i
                    if i != h - i:
                        H |= 1 << (h - i)
            a = formal_div_bits(abits, H, h)
            for t in range(1, h // 2 + 1):
                tot += 1
                e = first_incons(abits, h, t, H, a)
                if e is None:
                    consistent.append((h, t, H))
    if consistent:
        print("CONSISTENT for A bits", [i for i, b in enumerate(abits) if b][:30],
              ":", consistent[:10])
    return tot, consistent

if __name__ == "__main__":
    primepos = [e for e in range(1, K + 1) if isprime[e]]
    # single extra monomial at a prime position
    for p in primepos[:12]:
        ab = [0] * (K + 1); ab[0] = 1; ab[p] = 1
        tot, cons = test_A(ab)
        print("A=1+X^%d: cases %d consistent %d" % (p, tot, len(cons)))
    # initial segment of prime positions
    for L in [1, 2, 3, 4, 5, 6, 8, 10, 15]:
        ab = [0] * (K + 1); ab[0] = 1
        for p in primepos[:L]:
            ab[p] = 1
        tot, cons = test_A(ab)
        print("A=initial prime positions count %d: cases %d consistent %d" % (L, tot, len(cons)))
    # all prime positions up to e<=10, then sparse
    for cut in [5, 8, 10, 15, 20]:
        ab = [0] * (K + 1); ab[0] = 1
        for p in primepos:
            if p <= cut:
                ab[p] = 1
        tot, cons = test_A(ab)
        print("A=prime positions <=%d: consistent %d" % (cut, len(cons)))
