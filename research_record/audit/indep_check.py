"""Independent re-computation of the AR20 finite-base certificates and some
sanity checks of the arithmetic definitions.  Pure Python, no project imports.
Run from anywhere:  python indep_check.py
"""
import re, os

HERE = os.path.dirname(os.path.abspath(__file__))
FB = os.path.join(HERE, '..', '..', 'Ar20FiniteBase.lean')
with open(FB, 'r', encoding='utf-8') as fh:
    txt = fh.read()

def primes_upto(N):
    s = bytearray(b'\x01') * (N + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
    return [i for i in range(N + 1) if s[i]]

pr = primes_upto(4000)

def S_m(m):
    # shiftedExponents m : (p - 3)//2 for the m-1 primes p_2..p_m
    return [(pr[i] - 3) // 2 for i in range(1, m)]

def rowmask(S, k):
    """d_k as a bitmask over sorted S."""
    n = len(S); mask = 0
    pos = {p: i for i, p in enumerate(S)}
    for i, p in enumerate(S):
        if p + k in pos:
            mask ^= (1 << i) ^ (1 << pos[p + k])
    return mask

def rank_rows(rows):
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in basis:
                r ^= basis[p]
            else:
                basis[p] = r
                break
    return len(basis)

def get_cert(m):
    mo = re.search(r'^def cert%d : List \(ℕ × List ℕ\) :=\n(.*?)(?=\n\ndef |\n\nlemma |\n\n$)' % m, txt, re.M | re.S)
    assert mo, 'cert%d not found' % m
    body = mo.group(1)
    pairs = re.findall(r'\((\d+),\s*\[([0-9, ]+)\]\)', body)
    return [(int(p), [int(x) for x in ks.split(',')]) for p, ks in pairs]

ok = True
for m in range(9, 30):
    S = S_m(m); n = len(S); D = max(S)
    rows = [0] * (D + 1)
    for k in range(1, D + 1):
        rows[k] = rowmask(S, k)
    rk = rank_rows([rows[k] for k in range(1, D + 1)])
    nullity = n - rk
    cert = get_cert(m)
    b = 0
    bpos = {p: i for i, p in enumerate(S)}
    covered = set()
    cert_ok = True
    why = []
    for p, ks in cert:
        if p not in S: why.append('p not in S'); cert_ok = False
        if p == b: why.append('p=b'); cert_ok = False
        if any(k <= 0 for k in ks): why.append('nonpositive k'); cert_ok = False
        comb = 0
        for k in ks:
            comb ^= rows[k] if k <= D else 0
        target = (1 << bpos[p]) ^ (1 << bpos[b])
        if comb != target:
            cert_ok = False; why.append('bad row combination at p=%d' % p)
        covered.add(p)
    missing = [p for p in S if p != b and p not in covered]
    if missing: cert_ok = False; why.append('not covered: %r' % missing)
    if cert_ok != True or nullity != 1:
        ok = False
    print('m=%2d |S|=%2d D=%3d rank=%3d nullity=%d cert_entries=%2d certOK=%s %s' % (
        m, n, D, rk, nullity, len(cert), cert_ok, ('; '.join(why[:3]) if why else '')))

# Check the exact arithmetic exceptions of the Allowed definition.
QS = [3, 5, 7, 11]
rq = {q: (q - 3) // 2 for q in QS}
def allowed(x):
    return all(not (rq[q] < x and x % q == rq[q]) for q in QS)
print('rq =', rq)
print('Allowed(0,1,2,4) =', [allowed(x) for x in (0, 1, 2, 4)])
print('forbidden in 0..30 =', [x for x in range(31) if not allowed(x)])
print('S30 =', S_m(30))
print('all S30 allowed:', all(allowed(x) for x in S_m(30)), ' len', len(S_m(30)))
print('S30 prime-complete:', all(((2*r+3) in set(pr)) == (r in set(S_m(30))) for r in range(56)))
print('ALL_OK =', ok)
