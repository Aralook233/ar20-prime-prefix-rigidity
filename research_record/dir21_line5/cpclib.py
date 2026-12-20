"""Exact computational transcription of the AR20 C_PC / N targets (dir21-line5).

Lean declarations transcribed:
  Qsmall = {3,5,7,11};  rq q = (q-3)/2
  Allowed x := forall q in Qsmall, not (rq q < x and x % q = rq q)
  Admissible t := same predicate (identically defined in Ar20Endpoint.lean)
  d_k(p) = [p-k in S] XOR [p+k in S]        (row of the distance matrix)
  Bset(S,t) = {k in [1, sup S] : t-k notin S}
  Pcond S t D : every w supported on S, orthogonal to d_k (k in [1,D],
                t-k notin S), is constant on S
  Res(t) = {1<=k<=D : exists q in Qsmall, k = t - rq q (mod q)}
  N(S): for every admissible t with D < t <= 2D, rows {d_k : k in Res(t)}
        span E_S (rank = |S|-1).
"""
import math

QS = (3, 5, 7, 11)
RQ = {3: 0, 5: 1, 7: 2, 11: 4}

# ---------- sieve ----------
_SIEVE = None
_SIEVE_N = 0


def sieve(N):
    global _SIEVE, _SIEVE_N
    if _SIEVE is None or N > _SIEVE_N:
        N2 = max(N, 100000)
        s = bytearray(b'\x01') * (N2 + 1)
        s[0] = s[1] = 0
        i = 2
        while i * i <= N2:
            if s[i]:
                start = i * i
                s[start::i] = bytearray(len(range(start, N2 + 1, i)))
            i += 1
        _SIEVE = s
        _SIEVE_N = N2
    return _SIEVE


def isprime(n):
    if n < 2:
        return False
    if n > _SIEVE_N:
        sieve(n + 1)
    return bool(_SIEVE[n])


# ---------- Allowed / Admissible (one identical predicate) ----------
def allowed(x):
    for q in QS:
        r = RQ[q]
        if r < x and x % q == r:
            return False
    return True


admissible = allowed


def prime_exps(D):
    """all r<=D with 2r+3 prime (these are automatically allowed)."""
    sieve(2 * D + 4)
    return [r for r in range(D + 1) if _SIEVE[2 * r + 3]]


def rough_exps(D):
    sieve(2 * D + 4)
    return [r for r in range(D + 1) if allowed(r) and not _SIEVE[2 * r + 3]]


def allowed_list(D):
    return [r for r in range(D + 1) if allowed(r)]


def S30():
    sieve(200)
    return [(p - 3) // 2 for p in range(3, 114) if _SIEVE[p]]


# ---------- GF(2) bitset linear algebra ----------
def rank_rows(rows):
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = r
                break
            r ^= b
    return len(basis)


def rank_rows_upto(rows, target):
    """rank, stopping as soon as rank reaches target (upper bound)."""
    basis = {}
    sz = 0
    for r in rows:
        while r:
            p = r.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = r
                sz += 1
                if sz >= target:
                    return sz
                break
            r ^= b
    return sz


def rref_rows(rows):
    """RREF basis dict pivot->row (over GF2)."""
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = r
                break
            r ^= b
    return basis


def nullspace(rows, ncols):
    """basis of {v in F2^ncols : <v,r>=0 for all r}; bitmask vectors."""
    basis = rref_rows(rows)
    piv = sorted(basis)
    # reduce so pivot columns are clean
    for p in piv:
        bp = basis[p]
        for q in piv:
            if q > p and ((basis[q] >> p) & 1):
                basis[q] ^= bp
    free = [j for j in range(ncols) if j not in basis]
    out = []
    for f in free:
        v = 1 << f
        for p in piv:
            if (basis[p] >> f) & 1:
                v |= 1 << p
        out.append(v)
    return out


# ---------- rows ----------
def rows_all(S, D=None):
    """rows[k] = bitmask of d_k over index positions in S, k=1..D."""
    n = len(S)
    if D is None:
        D = S[-1]
    rows = [0] * (D + 1)
    for i in range(n):
        pi = S[i]
        bi = 1 << i
        for j in range(i + 1, n):
            d = S[j] - pi
            rows[d] ^= bi | (1 << j)
    return rows


def Res(D, a):
    """residue index set Res for t = a (mod 1155): k with a-k = rq (mod q)."""
    out = []
    for k in range(1, D + 1):
        for q in QS:
            if (a - k) % q == RQ[q]:
                out.append(k)
                break
    return out


def Res_fast(D, a_mod):
    """same, vectorized-ish comprehension."""
    r3 = RQ[3]
    r5 = RQ[5]
    r7 = RQ[7]
    r11 = RQ[11]
    out = []
    for k in range(1, D + 1):
        if (a_mod - k) % 3 == r3 or (a_mod - k) % 5 == r5 or \
           (a_mod - k) % 7 == r7 or (a_mod - k) % 11 == r11:
            out.append(k)
    return out


def class_admissible(a):
    """admissibility of the residue class a mod 1155 for large reps: a%q != rq q.
    (The Lean number predicate Allowed/Admissible additionally allows the low
    exceptions 0,1,2,4 as *numbers*; they are NOT admissible residue classes.)"""
    for q in QS:
        if a % q == RQ[q]:
            return False
    return True


def near_residues(D):
    """truly admissible residue classes a mod 1155 with a representative t in
    (D,2D].  Such a representative is >4, so number-admissible == class-admissible."""
    out = []
    for a in range(1155):
        if not class_admissible(a):
            continue
        t = a
        if t <= D:
            t += ((D - a) // 1155 + 1) * 1155
        if t <= 2 * D:
            out.append(a)
    return out


def all_adm_residues():
    return [a for a in range(1155) if class_admissible(a)]


def Fstar_set(D, t, g=None):
    if g is None:
        g = t - D
    out = []
    for k in range(1, D + 1):
        if k < g:
            out.append(k)
            continue
        n = t - k
        for q in QS:
            r = RQ[q]
            if n > r and (n - r) % q == 0:
                out.append(k)
                break
    return out


def B_set(S, D, t):
    Ss = set(S)
    return [k for k in range(1, D + 1) if (t - k) not in Ss]


def rank_N(rows, D, a):
    return rank_rows([rows[k] for k in Res_fast(D, a)])


def N_property(S, residues=None, rows=None, stop=True):
    """returns (ok, bad_residues)"""
    D = S[-1]
    n = len(S)
    if rows is None:
        rows = rows_all(S, D)
    if residues is None:
        residues = near_residues(D)
    bad = []
    for a in residues:
        if rank_rows([rows[k] for k in Res_fast(D, a)]) != n - 1:
            bad.append(a)
            if stop:
                return False, bad
    return (not bad), bad
