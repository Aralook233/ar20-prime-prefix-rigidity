"""Degree/weight statistics for Bezout witnesses in F2[y]."""
from folded_core import *
from probe_criterion import check_pair


def xgcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q, rem = pdivmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, old_s ^ pmul(q, s)
        old_t, t = t, old_t ^ pmul(q, t)
    return old_r, old_s, old_t


for h, H, G in [
    (22, 0x405d01, 0x2a9caa),
    (22, 0x527f25, 0x3988ce),
    (28, 0x1169b2d1, 0xaf9f3ea),
]:
    m = h // 2
    P = fold_pal(H, h)
    Q = fold_pal(G, h)
    g, U, V = xgcd(P, Q)
    assert g == 1 and pmul(P, U) ^ pmul(Q, V) == 1
    print("h", h, "H", hex(H), "G", hex(G), "m", m,
          "P", hex(P), "Q", hex(Q),
          "degU", deg(U), "wtU", num_terms(U),
          "degV", deg(V), "wtV", num_terms(V),
          "P*wt-fraction", "%.2f" % (num_terms(P) / (m + 1)),
          "Q*wt-fraction", "%.2f" % (num_terms(Q) / (m + 1)))
    print("  U", hex(U), "V", hex(V))
