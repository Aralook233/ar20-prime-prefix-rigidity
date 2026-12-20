from gf2 import S_of_m, prime_list, rank_rows
from lib18 import *

pr = prime_list()
def check(m, h=None):
    S = S_of_m(m); D = max(S); n = len(S); Ss = set(S)
    if h is None:
        h = (pr[m] - pr[m-1])//2
    # E = {t-q : q in S, 1<= <=D}, t=D+h
    E = sorted(set(D+h-q for q in S if 1 <= D+h-q <= D))
    A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar); hg = g.bit_length()-1
    # remainder of x^e modulo g
    rem = [0]*(2*D+1)
    xp = 1
    for e in range(2*D+1):
        rem[e] = xp
        xp = polydivmod(xp << 1, g)[1] if hg > 0 else 0
    cols = []
    for k in E:
        cols.append(rem[D-k] ^ rem[D+k])
    rk = 0 if hg == 0 else rank_rows(cols)
    return len(E), hg, rk, len(E)-rk

print("m D h |E| degg rank_rems nullity")
for m in list(range(30, 70)) + [80,100,150,200]:
    S = S_of_m(m); D = max(S); h = (pr[m]-pr[m-1])//2
    e,hg,rk,nu = check(m,h)
    print(m, D, h, e, hg, rk, nu)
print("bad cases")
for m,h in [(30,1),(30,2),(30,3),(34,7)]:
    e,hg,rk,nu=check(m,h)
    print('bad',m,h,e,hg,rk,nu)
