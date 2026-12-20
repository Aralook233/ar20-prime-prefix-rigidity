"""Small GF(2) and prime utilities for AR20 recurrence experiments."""

def deg(f):
    return f.bit_length() - 1


def mul(f, g):
    r = 0
    while g:
        if g & 1:
            r ^= f
        g >>= 1
        f <<= 1
    return r


def sq(f):
    return mul(f, f)


def mod(f, g):
    dg = deg(g)
    while f and deg(f) >= dg:
        f ^= g << (deg(f) - dg)
    return f


def divmod_poly(f, g):
    dg = deg(g)
    q = 0
    while f and deg(f) >= dg:
        s = deg(f) - dg
        q ^= 1 << s
        f ^= g << s
    return q, f


def div_exact(f, g):
    q, r = divmod_poly(f, g)
    assert r == 0, (hex(f), hex(g), hex(r))
    return q


def gcd(a, b):
    while b:
        a, b = b, mod(a, b)
    return a


def reverse_n(f, n):
    """Reverse exactly into n bits (degrees 0..n-1)."""
    r = 0
    for _ in range(n):
        r = (r << 1) | (f & 1)
        f >>= 1
    return r


def bits(f):
    out = []
    i = 0
    while f:
        if f & 1:
            out.append(i)
        f >>= 1
        i += 1
    return out


def weight(f):
    return f.bit_count()


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        s[0] = 0
    if n >= 1:
        s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i:n + 1:i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return [i for i in range(n + 1) if s[i]]


def prime_list(m):
    # Enough for m up to several hundred.
    n = 100
    while True:
        ps = primes_upto(n)
        if len(ps) >= m:
            return ps[:m]
        n *= 2


def A_for_primes(ps):
    """A = sum_p X^((p-3)/2)."""
    f = 0
    for p in ps:
        assert (p - 3) % 2 == 0
        f ^= 1 << ((p - 3) // 2)
    return f


def mul_x_mod(f, H):
    """x*f mod H, without division; H monic deg h."""
    h = deg(H)
    f <<= 1
    if (f >> h) & 1:
        f ^= H
    return f


def pow_x_mod(e, H):
    """x^e mod H."""
    h = deg(H)
    r = 1
    b = 2  # x
    while e:
        if e & 1:
            r = mod(mul(r, b), H)
        b = mod(mul(b, b), H)
        e >>= 1
    return r


def order_x(H, limit=None):
    """Multiplicative order of x modulo H (H(0)=1), by direct iteration.
    Returns None if exceeded limit. Intended for small h only."""
    h = deg(H)
    if limit is None:
        limit = (1 << max(h, 1))  # safe: order divides 2^h-1
    cur = 1
    x = 2
    for t in range(1, limit + 1):
        cur = mod(mul(cur, x), H) if h <= 12 else mul_x_mod(cur, H)
        if cur == 1:
            return t
    return None
