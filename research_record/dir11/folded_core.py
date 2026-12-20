"""Small GF(2) helpers for the folded AR20 experiments (dir11).

Polynomials in F2[t] are represented by Python integers; bit i is [t^i].
"""


def deg(a):
    return a.bit_length() - 1


def pmul(a, b):
    r = 0
    while b:
        lb = b & -b
        r ^= a << (lb.bit_length() - 1)
        b ^= lb
    return r


def pdivmod(a, b):
    if b == 0:
        raise ZeroDivisionError
    q = 0
    db = deg(b)
    while a and deg(a) >= db:
        k = deg(a) - db
        q ^= 1 << k
        a ^= b << k
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pdivmod(a, b)[1]
    return a


def fold_pal(H, h):
    """Return P with H(X)=X^(h/2) P(X+X^-1), for even h.

    Uses triangularity of powers of y = X+X^-1: y^j has top X^j and
    bottom X^-j.  This is equivalent to dir5/folded.py but dependency-free.
    """
    if h % 2 or H.bit_length() - 1 > h:
        raise ValueError((hex(H), h))
    m = h // 2
    p = 0
    rem = H
    # H = X^m sum_j P_j y^j = sum_j P_j (1+X^2)^j X^(m-j).
    # Descending triangular elimination: this term has top exponent m+j.
    ys = []
    cur = 1
    for j in range(m + 1):
        ys.append(cur)
        cur = pmul(cur, 5)  # multiply by X^2+1
    for j in range(m, -1, -1):
        if (rem >> (m + j)) & 1:
            p |= 1 << j
            rem ^= ys[j] << (m - j)
    if rem != 0:
        raise AssertionError(("not palindromic/fold failed", hex(rem)))
    return p


def reverse_bits(a, d):
    r = 0
    for i in range(d + 1):
        if (a >> i) & 1:
            r |= 1 << (d - i)
    return r


def is_symmetric_about(G, h):
    return all(((G >> i) & 1) == ((G >> (h - i)) & 1)
               for i in range(h + 1) if h - i >= 0)


def num_terms(a):
    return bin(a).count("1")


def poly_mul_x(a, b):
    return pmul(a, b)


def coeff(a, n):
    return (a >> n) & 1 if n >= 0 else 0


def prime_prefix(N):
    """Bits a_n=1 iff 2n+3 is prime, n=0..N."""
    maxv = 2 * N + 3
    sieve = bytearray(b"\x01") * (maxv + 1)
    sieve[0:2] = b"\x00\x00"
    p = 2
    while p * p <= maxv:
        if sieve[p]:
            sieve[p * p:maxv + 1:p] = b"\x00" * (((maxv - p * p) // p) + 1)
        p += 1
    r = 0
    for n in range(N + 1):
        if sieve[2 * n + 3]:
            r |= 1 << n
    return r
