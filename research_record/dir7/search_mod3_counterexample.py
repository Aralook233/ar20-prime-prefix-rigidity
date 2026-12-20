"""Search reciprocal-gcd counterexamples also respecting the known zeros
A_n=E_n=0 at positive multiples of 3 (the mod-3 composite exclusion).
"""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir7")
from search_general_counterexamples import pal, subset
from explore_bezout import deg, xgcd, weight
from gf2_util import mul, gcd, reverse_n


def multiples3_mask(n):
    return sum(1 << k for k in range(3, n + 1, 3))


def main(maxD=9, maxh=4):
    for h in range(2, maxh + 1):
        for H in range((1 << h) | 1, 1 << (h + 1), 2):
            if not pal(h, H):
                continue
            for G in range(1, 1 << (h + 1)):
                if reverse_n(G, h + 1) != G or G == H:
                    continue
                for D in range(1, maxD + 1):
                    for A0 in range((1 << D) | 1, 1 << (D + 1), 2):
                        B = reverse_n(A0, D + 1)
                        if gcd(A0, B) != 1:
                            continue
                        A = mul(A0, H)
                        E = mul(A0, G)
                        if not subset(E, A):
                            continue
                        mask = multiples3_mask(max(deg(A), deg(E)))
                        if (A & mask) or (E & mask):
                            continue
                        g, U, V = xgcd(A0, B)
                        print("FOUND h=%d H=%s G=%s D=%d A0=%s B=%s A=%s E=%s"
                              % (h, hex(H), hex(G), D, hex(A0), hex(B),
                                 hex(A), hex(E)))
                        print("  U=%s V=%s degU=%d degV=%d wtU=%d wtV=%d"
                              % (hex(U), hex(V), deg(U), deg(V),
                                 weight(U), weight(V)))
                        return True
    print("none found")
    return False


if __name__ == "__main__":
    main()
