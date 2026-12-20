"""Brute-force test: G=U E+V E^rev is low/h-symmetric iff E is in kernel."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir7")
from explore_bezout import actual, xgcd, bits
from gf2_util import mul, reverse_n, prime_list


def main(m=10):
    ps, A, L, H, h, A0, D, B = actual(m, prime_list(100))
    g, U, V = xgcd(A0, B)
    sols_all = []
    sols_S = []
    S = set(bits(A))
    for E in range(1 << (L + 1)):
        Erev = reverse_n(E, L + 1)
        G = mul(U, E) ^ mul(V, Erev)
        ok = (G >> (h + 1)) == 0 and reverse_n(G, h + 1) == G
        if ok:
            sols_all.append(E)
            if all(((E >> i) & 1) == 0 for i in range(L + 1) if i not in S):
                sols_S.append(E)
    print("m=%d L=%d h=%d D=%d" % (m, L, h, D))
    print("all E satisfying Bezout low-symmetric condition:", len(sols_all),
          [hex(x) for x in sols_all[:20]])
    print("S-supported such E:", len(sols_S), [hex(x) for x in sols_S])
    print("kernel dimension expected floor(h/2)+1:",
          h // 2 + 1, "Bezout count", len(sols_all))
    if h == 0:
        print("h=0 symmetry caveat")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
