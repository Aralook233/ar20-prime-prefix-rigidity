"""Extract the affine F2 certificate (subset of zero-equations summing to 1=0)
for the abstract low-side system, and print patterns for small h."""
import random
from dir2_abstract import formal_div, Alow, K

def certificate(h, t, H, Kmax=K):
    a = formal_div(H, h, Kmax)
    gc = {}
    for s in range(t, h - t + 1):
        ss = s if s <= h // 2 else h - s
        gc[s] = (0, 1) if ss == t else (1 << (ss - (t + 1)), 0)
    # row representation: (mask, rhs, comb) comb is int bitmask over equation list
    piv = {}
    eqs = []
    for e in range(t, Kmax + 1):
        if Alow[e]:
            continue
        mask = 0; cst = 0
        lo = max(0, e - (h - t)); hi = min(e, e - t)
        for i in range(lo, hi + 1):
            if a[i]:
                mm, cc = gc[e - i]; mask ^= mm; cst ^= cc
        comb = 1 << len(eqs); eqs.append(e)
        mm, rr, cc = mask, cst, comb
        while mm:
            p = mm.bit_length() - 1
            if p in piv:
                pm, pr, pc = piv[p]; mm ^= pm; rr ^= pr; cc ^= pc
            else:
                piv[p] = (mm, rr, cc); break
        else:
            if rr:
                return [eqs[i] for i in range(len(eqs)) if (cc >> i) & 1]
    return None

if __name__ == "__main__":
    rng = random.Random(3)
    for h in [2, 3, 4, 5, 6, 8, 10, 12]:
        pats = {}
        for trial in range(40):
            H = 1 | (1 << h)
            for i in range(1, h // 2 + 1):
                if rng.getrandbits(1):
                    H |= 1 << i
                    if i != h - i:
                        H |= 1 << (h - i)
            for t in range(1, h // 2 + 1):
                cert = certificate(h, t, H)
                pats.setdefault(tuple(cert) if cert else None, 0)
                pats[tuple(cert) if cert else None] += 1
        print("h=%d distinct certificates:" % h)
        for k, v in sorted(pats.items(), key=lambda kv: (kv[0] is None, kv[0] or ())):
            print("   ", k, "count", v)
