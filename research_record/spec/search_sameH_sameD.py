"""Same degree D and same H=gcd(A,A*), different nullity(M)."""
import sys
from collections import defaultdict

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def nullity_of_A(A, D):
    S = [i for i in range(D + 1) if (A >> i) & 1]
    _, rows = matrix_M(S)
    return nullity(rows, len(S))


found = 0
for D in range(3, 13):
    groups = defaultdict(list)
    for rest in range(1 << (D - 1)):
        A = (1 << D) | 1 | (rest << 1)
        H = pgcd(A, prev(A, D))
        if pdeg(H) == 0:
            continue
        nm = nullity_of_A(A, D)
        groups[(pstr(H), pdeg(H))].append((nm, A))
    for key, lst in groups.items():
        nms = sorted(set(x[0] for x in lst))
        if len(nms) >= 2:
            ex = {}
            for nm, A in lst:
                ex.setdefault(nm, A)
            print('D=%d H=%s h=%d nullities=%s' % (D, key[0], key[1], nms))
            for nm, A in sorted(ex.items())[:4]:
                print('    nullity=%d  A=%s  support=%s' % (
                    nm, pstr(A), [i for i in range(D + 1) if (A >> i) & 1]))
            found += 1
            if found >= 10:
                break
    print(' D=%d done (found so far %d)' % (D, found))
    if found >= 10:
        break
print('groups found:', found)
