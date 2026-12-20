from folded_core import *

PAIRS = [
    (2, 0x5, 0x2), (2, 0x7, 0x2), (4, 0x1b, 0x4),
    (6, 0x49, 0x36), (6, 0x6b, 0x14),
    (8, 0x145, 0x7c), (8, 0x1bb, 0x54), (8, 0x1ff, 0x44),
    (12, 0x1fbf, 0xdf6), (12, 0x1249, 0x6ac),
    (12, 0x1aeb, 0xe4e), (12, 0x19f3, 0xa0),
    (16, 0x1b39b, 0xaaaa),
    (18, 0x7b26f, 0x6fb0), (18, 0x7b26f, 0x35dd6),
    (18, 0x4cd99, 0x1dadc),
    (22, 0x405d01, 0x2a9caa), (22, 0x527f25, 0x3988ce),
    (28, 0x1169b2d1, 0xaf9f3ea),
]

for h, H, G in PAIRS:
    m = h // 2
    P = fold_pal(H, h)
    Q = fold_pal(G, h)
    print("h=%2d m=%2d H=%x G=%x  P=%x(deg%2d,wt%2d,const%d) Q=%x(deg%2d,wt%2d,const%d) gcd_y=%x gcd_X=%x symG=%s"
          % (h, m, H, G, P, deg(P), num_terms(P), P & 1, Q, deg(Q), num_terms(Q), Q & 1,
             pgcd(P, Q), pgcd(H, G), is_symmetric_about(G, h)))
    # Check H(X)=X^m P(X+X^-1) by expanding each y^j=(X^2+1)^j X^-j.
    def comp_y(Pp):
        res = 0
        cur = 1
        for j in range(deg(Pp) + 1):
            if (Pp >> j) & 1:
                res ^= cur << (m - j)
            cur = pmul(cur, 5)
        return res
    okH = comp_y(P) == H
    okG = comp_y(Q) == G
    if not (okH and okG):
        raise AssertionError((h, hex(P), hex(Q), okH, okG))
