"""Find small reciprocal-gcd instances where a non-H symmetric G is
prime-support-compatible.  These test whether anything purely algebraic
about gcd(A0,B)=1 and symmetry can prove support exclusion.
"""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir7")
from explore_bezout import deg, xgcd, weight, xgcd, actual
from gf2_util import mul, gcd, reverse_n, div_exact, bits


def pal(h, H):
    return reverse_n(H, h + 1) == H


def subset(f, A):
    return (f & ~A) == 0


def search(maxD=8, minD=0):
    for h in range(2, 7):
        for H in range((1 << h) + 1, 1 << (h + 1), 2):
            if not pal(h, H):
                continue
            # proper symmetric G; deg G <= h. Use all, skip 0 and H.
            for G in range(1, 1 << (h + 1)):
                if reverse_n(G, h + 1) != G or G in (0, H):
                    continue
                for D in range(minD, maxD + 1):
                    for A0 in range((1 << D) | 1, 1 << (D + 1), 2):
                        B = reverse_n(A0, D + 1)
                        if gcd(A0, B) != 1:
                            continue
                        A = mul(A0, H)
                        E = mul(A0, G)
                        if subset(E, A):
                            g, U, V = xgcd(A0, B)
                            assert g == 1
                            print("FOUND h=%d H=%s G=%s D=%d A0=%s B=%s A=%s E=%s"
                                  % (h, hex(H), hex(G), D, hex(A0), hex(B),
                                     hex(A), hex(E)))
                            print("  U=%s V=%s degU=%d degV=%d wtU=%d wtV=%d"
                                  % (hex(U), hex(V), deg(U), deg(V),
                                     weight(U), weight(V)))
                            return (h, H, G, D, A0, B, A, E, U, V)
    return None


if __name__ == "__main__":
    search(minD=int(sys.argv[1]) if len(sys.argv) > 1 else 0)
