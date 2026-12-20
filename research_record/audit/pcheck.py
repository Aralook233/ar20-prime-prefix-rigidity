"""Independent check of P_m for actual prefixes (pure Python, own GF2 rank)."""
import sys

def primes_upto(N):
    s = bytearray(b'\x01') * (N + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i*i::i] = b'\x00' * (((N - i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]

PR = primes_upto(5000)

def S_m(m):
    return [(PR[i]-3)//2 for i in range(1, m)]

def rows_all(S, D):
    pos = {p: i for i, p in enumerate(S)}
    rows = [0]*(D+1)
    for i, p in enumerate(S):
        for j in range(i+1, len(S)):
            k = S[j]-p
            rows[k] ^= (1 << i) ^ (1 << j)
    return rows

def rank_rows(rows):
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length()-1
            if p in basis: r ^= basis[p]
            else: basis[p] = r; break
    return len(basis)

QS = (3,5,7,11); RQ = {q:(q-3)//2 for q in QS}
def allowed(x):
    return all(not (RQ[q] < x and x % q == RQ[q]) for q in QS)

bad = 0
bad30 = 0
for m in range(9, 131):
    S = S_m(m); D = S[-1]; n = len(S); t = (PR[m]-3)//2
    rows = rows_all(S, D)
    B = [k for k in range(1, D+1) if (t-k) not in S]
    rB = rank_rows([rows[k] for k in B])
    rall = rank_rows(rows[1:D+1])
    ok = (rB == n-1 and rall == n-1 and allowed(t) and t > D)
    if not ok:
        bad += 1
        if m >= 30:
            bad30 += 1
        print('FAIL m', m, 'D', D, 'n', n, 't', t, 'rB', rB, 'rall', rall, 'adm', allowed(t), 't>D', t>D)
print('checked m=9..130; failures:', bad, '(all at m<30, expected: P_m is a >=30 invariant)')
print('m=30..130 failures:', bad30)
print('examples:', [(m, S_m(m)[-1], (PR[m]-3)//2) for m in (9, 30, 31, 42, 100)])
