from folded_core import *

PAIRS = [
    (12, 0x1fbf, 0xdf6), (16, 0x1b39b, 0xaaaa),
    (18, 0x7b26f, 0x35dd6), (18, 0x4cd99, 0x1dadc),
    (22, 0x405d01, 0x2a9caa), (22, 0x527f25, 0x3988ce),
    (28, 0x1169b2d1, 0xaf9f3ea),
]

for h, H, G in PAIRS:
    N = 2 * h + 4
    A = prime_prefix(N)
    # Invert H mod X^(N+1), multiply by G.
    inv = 1
    # H(0)=1.  Newton iteration inv <- inv*(2-H*inv) over F2.
    k = 1
    while k < N + 1:
        k = min(2 * k, N + 1)
        mask = (1 << k) - 1
        inv = pmul(H, pmul(inv, inv)) & mask
    E = pmul(A & ((1 << (N + 1)) - 1), G)
    E = pmul(E, inv) & ((1 << (N + 1)) - 1)
    bits = "".join("1" if (E >> n) & 1 else "." for n in range(N + 1))
    abits = "".join("1" if (A >> n) & 1 else "." for n in range(N + 1))
    bad = [n for n in range(2 * h + 1) if not ((A >> n) & 1) and ((E >> n) & 1)]
    firstbad = next((n for n in range(N + 1) if not ((A >> n) & 1) and ((E >> n) & 1)), None)
    print("h", h, "H", hex(H), "G", hex(G), "firstbad", firstbad, "2h", 2 * h)
    print(" a:", abits)
    print(" e:", bits)
    print(" bad<=2h:", bad)
