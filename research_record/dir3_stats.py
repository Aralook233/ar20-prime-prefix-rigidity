"""Aggregate offset-density and rank statistics for Direction 3."""
import sys
from collections import Counter
import dir3_density as DD

mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
mstart = 9
A = sum(1 << ((p - 3) // 2) for p in DD.ps[:mstart - 2])
t0 = DD.time.time()
st = Counter()
fpos = []
maxf = (0, None)
for m in range(mstart, mmax + 1):
    P = DD.ps[m - 2]
    A |= 1 << ((P - 3) // 2)
    D = (P - 3) // 2
    H = DD.gcdp(A, DD.revbits(A, D))
    h = H.bit_length() - 1
    Hbits = [(H >> i) & 1 for i in range(h + 1)]
    def series_low(src_get, n):
        v = [0] * (n + 1); v[0] = 1
        for j in range(1, n + 1):
            x = src_get(j)
            for i in range(1, min(j, h) + 1):
                if Hbits[i] and v[j - i]:
                    x ^= 1
            v[j] = x
        return v
    a = series_low(lambda j: (A >> j) & 1, h)
    b = series_low(lambda j: (A >> (D - j)) & 1, h)
    for t in range(1, h // 2 + 1):
        if not ((A >> t) & 1) or not ((A >> (D - t)) & 1):
            continue
        k = h - 2 * t
        q0 = 2 * t + 3; Q = P - 2 * t
        c = [(A >> (t + j)) & 1 for j in range(k + 1)]
        d = [(A >> (D - t - j)) & 1 for j in range(k + 1)]
        ZL = sum(1 for j in range(1, k + 1) if not c[j])
        ZD = sum(1 for j in range(1, k + 1) if not d[j])
        f = sum(1 for j in range(1, k) if c[j] and d[j])
        nvar = max(k - 1, 0)
        st['cases'] += 1
        st[('k', k)] += 1
        st['f>0' if f else 'f=0'] += 1
        st['f>=2' if f >= 2 else 'f<2'] += 1
        if f > maxf[0]:
            maxf = (f, (m, h, t, k, P, q0, Q, ZL, ZD))
        if f:
            fpos.append((m, h, t, k, P, q0, Q, f, ZL, ZD))
        st['Ztotal<unknowns' if ZL + ZD < (k // 2) else 'Ztotal>=unknowns'] += 1
        # outcome with all internal forced zeros
        if k == 0:
            out = 'unique'
            nullity = 0
        else:
            rows = DD.recurrence_rows(a, [j for j in range(1, k + 1) if not c[j]], k, nvar)
            rows += DD.recurrence_rows(b, [j for j in range(1, k + 1) if not d[j]], k, nvar)
            for j in range(1, (k - 1) // 2 + 1):
                rows.append((1 << (j - 1)) ^ (1 << (k - j - 1)))
            inc, rank = DD.solve_rank(rows, nvar)
            if inc:
                out = 'inconsistent'; nullity = None
            else:
                nullity = nvar - rank; out = 'unique' if nullity == 0 else 'free%d' % nullity
        st[('out', out)] += 1
        if f:
            st[('out_f>0', out)] += 1
        # mod3-only outcome for k>=1
        if k >= 1:
            off3 = [j for j in range(1, k + 1) if j % 3 == q0 % 3]
            top3 = [j for j in range(1, k + 1) if j % 3 == (-Q) % 3]
            rows3 = DD.recurrence_rows(a, off3, k, nvar) + DD.recurrence_rows(b, top3, k, nvar)
            for j in range(1, (k - 1) // 2 + 1):
                rows3.append((1 << (j - 1)) ^ (1 << (k - j - 1)))
            inc3, rank3 = DD.solve_rank(rows3, nvar)
            out3 = 'inconsistent' if inc3 else ('unique' if nvar - rank3 == 0 else 'free%d' % (nvar - rank3))
            st[('mod3out', out3)] += 1
        if m % 1000 == 0:
            print('progress', m, round(DD.time.time() - t0, 1), flush=True)

print('range', mstart, mmax)
for key, val in sorted(st.items(), key=lambda x: str(x[0])):
    print(' ', key, val)
print('max f', maxf)
print('first f>0 cases', fpos[:20], 'count', len(fpos))
