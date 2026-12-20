import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir7")
from explore_bezout import actual, xgcd, bits, deg, weight
from gf2_util import mul, prime_list

ps, A, L, H, h, A0, D, B = actual(8, prime_list(20))
G = 0x2
E = mul(A0, G)
print("ps=", ps)
print("A=%s bits=%s L=%d H=%s h=%d A0=%s D=%d B=%s" %
      (hex(A), bits(A), L, hex(H), h, hex(A0), D, hex(B)))
print("G=%s bits=%s E=%s bits=%s subset(A)=%s" %
      (hex(G), bits(G), hex(E), bits(E), (E & ~A) == 0))
print("symmetric reflect2(G)?", sum(((G >> i) & 1) << (2 - i) for i in range(3)) == G)
g, U, V = xgcd(A0, B)
print("Bezout g=%s U=%s V=%s degs=%s,%s check=%s" %
      (g, hex(U), hex(V), deg(U), deg(V), mul(U, A0) ^ mul(V, B)))
print("gcd(A0,B)=", __import__("gf2_util").gcd(A0, B))
