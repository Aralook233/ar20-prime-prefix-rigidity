"""Abstract arbitrary-H test using ONLY mod-3 zero equations (e=3,6,9,...)."""
import random
from dir2_abstract import formal_div, Alow, K

def first_incons_mod3(h, t, H, K):
    a = formal_div(H, h, K)
    gc = {}
    for s in range(t, h - t + 1):
        ss = s if s <= h // 2 else h - s
        gc[s] = (0, 1) if ss == t else (1 << (ss - (t + 1)), 0)
    piv = {}
    for e in range(t, K + 1):
        if e % 3 != 0 or e == 0:
            continue
        # A_e = 0 for positive multiples of 3
        mask = 0; cst = 0
        lo = max(0, e - (h - t)); hi = min(e, e - t)
        for i in range(lo, hi + 1):
            if a[i]:
                mm, cc = gc[e - i]; mask ^= mm; cst ^= cc
        mm, rr = mask, cst
        while mm:
            p = mm.bit_length() - 1
            if p in piv:
                pm, pr = piv[p]; mm ^= pm; rr ^= pr
            else:
                piv[p] = (mm, rr); break
        else:
            if rr:
                return e
    return None

if __name__ == "__main__":
    rng = random.Random(11)
    for h in range(2, 21):
        # exhaustive for h<=14, random for larger
        free = h // 2
        Hlist = []
        if h <= 14:
            for mask in range(1 << free):
                H = 1 | (1 << h)
                for i in range(1, free + 1):
                    if (mask >> (i - 1)) & 1:
                        H |= 1 << i
                        if i != h - i:
                            H |= 1 << (h - i)
                Hlist.append(H)
        else:
            for _ in range(500):
                H = 1 | (1 << h)
                for i in range(1, free + 1):
                    if rng.getrandbits(1):
                        H |= 1 << i
                        if i != h - i:
                            H |= 1 << (h - i)
                Hlist.append(H)
        cons = 0; tot = 0; maxe = 0
        for H in Hlist:
            for t in range(1, h // 2 + 1):
                tot += 1
                e = first_incons_mod3(h, t, H, K)
                if e is None:
                    cons += 1
                else:
                    maxe = max(maxe, e)
        print("h=%d Hcount=%d cases=%d consistent=%d maxe=%d" % (h, len(Hlist), tot, cons, maxe), flush=True)
