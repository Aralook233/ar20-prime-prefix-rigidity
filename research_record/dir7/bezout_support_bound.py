"""Check the elementary support bound from G = U*E + V*E^rev."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir7")
from explore_bezout import actual, xgcd, bits, deg, weight
from gf2_util import prime_list

for m in list(range(10, 31)) + [35, 40, 50, 60, 80, 100]:
    ps, A, L, H, h, A0, D, B = actual(m, prime_list(120))
    g, U, V = xgcd(A0, B)
    S = set(bits(A))
    lhs = set()
    for i in bits(U):
        for s in S:
            lhs.add(i + s)
    for i in bits(V):
        for s in S:
            lhs.add(i + L - s)
    missing = [k for k in range(h + 1) if k not in lhs]
    print("m=%3d h=%2d degU=degV=%2d wtU=%2d wtV=%2d | [0,h] uncovered=%s"
          % (m, h, deg(U), weight(U), weight(V), missing))
