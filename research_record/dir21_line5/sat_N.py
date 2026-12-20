"""SAT encoding of an N-failure (R-failure) for fixed D and fixed residue a mod 1155.

Variables:
  x_p  (p rough allowed <=D): membership of p in S.
  w_p  (p allowed <=D): kernel vector coefficient (w_p => x_p for rough p).
Parity constraints for all k in Res(a):  XOR_p  w_p * (x_{p-k} XOR x_{p+k}) = 0.
Nonconstant: OR w_p ; and OR_p (x_p AND not w_p).

If SAT: model gives prime-complete allowed S, sup S=D, nonconstant w in the
kernel of the Res(a) rows, i.e. rank_a(S) <= |S|-2 : R/N fails.
"""
import sys, os, json, time
import cpclib as c


class Builder:
    def __init__(self):
        self.nv = 0
        self.cl = []

    def var(self):
        self.nv += 1
        return self.nv

    def add(self, *lits):
        self.cl.append(list(lits))


def xor_gate(B, a, b):
    """new variable t with t = a XOR b, where a,b are literals (signed ints)."""
    t = B.var()
    # truth table: (va, vb) -> expected vt
    for va, vb in ((0, 0), (0, 1), (1, 0), (1, 1)):
        vt = va ^ vb
        cl = []
        cl.append(-a if va == 0 else a)  # literal that is FALSE under assignment va to val(a)
        # careful: clause must be false only at the forbidden assignment:
        # for literal a: it is true when val(a)=1. We want clause satisfied unless
        # val(a)==va, val(b)==vb, val(t)!=vt.
        # clause: (a != va) OR (b != vb) OR (t == vt)
        # literal for (a != va): if va==1 then -a else a ; if va==0 then a (true when a=1)
        cl[0] = (a if va == 0 else -a)
        cl.append(b if vb == 0 else -b)
        cl.append(t if vt == 1 else -t)
        B.add(*cl)
    return t


def and_gate(B, a, b):
    """new t = a AND b (literals a,b)."""
    t = B.var()
    B.add(-a, -b, t)  # a&b -> t
    B.add(-t, a)
    B.add(-t, b)
    return t


def xor_zero(B, lits):
    """enforce XOR of literals = 0."""
    if not lits:
        return
    if len(lits) == 1:
        B.add(-lits[0])
        return
    cur = lits[0]
    for i in range(1, len(lits)):
        cur = xor_gate(B, cur, lits[i])
    B.add(-cur)


def lit_neg(l):
    return -l


def build(D, a, want_N=True, verbose=False):
    """returns (cnf, meta) ; meta['model_to_S'] etc."""
    B = Builder()
    A = c.allowed_list(D)
    prime = set(c.prime_exps(D))
    rough = [p for p in A if p not in prime]
    xv = {}
    for p in rough:
        xv[p] = B.var()
    wv = {}
    for p in A:
        wv[p] = B.var()
    # w_p => x_p (for rough; for prime x_p=1)
    for p in rough:
        B.add(-wv[p], xv[p])
    # force D in S (if rough)
    if D in xv:
        B.add(xv[D])

    def xlit(q):
        """returns ('c',0) / ('c',1) / ('v',var)."""
        if q < 0 or q > D:
            return ('c', 0)
        if not c.allowed(q):
            return ('c', 0)
        if q in xv:
            return ('v', xv[q])
        return ('c', 1)

    def zlit(q1, q2):
        """literal/constant for x(q1) XOR x(q2), encoded as signed literal or 0/1 const."""
        a1 = xlit(q1)
        a2 = xlit(q2)
        if a1[0] == 'c' and a2[0] == 'c':
            return ('c', a1[1] ^ a2[1])
        if a1[0] == 'v' and a2[0] == 'c':
            return ('c' if False else 'l', (a1[1] if a2[1] == 0 else -a1[1]))
        if a1[0] == 'c' and a2[0] == 'v':
            return ('l', (a2[1] if a1[1] == 0 else -a2[1]))
        # both vars
        t = xor_gate(B, a1[1], a2[1])
        return ('l', t)

    K = c.Res_fast(D, a)
    for k in K:
        terms = []
        for p in A:
            z = zlit(p - k, p + k)
            if z[0] == 'c':
                if z[1] == 0:
                    continue
                terms.append(wv[p])
            else:
                l = z[1]
                t = and_gate(B, wv[p], l)
                terms.append(t)
        xor_zero(B, terms)
    # nonconstant
    B.add(*[wv[p] for p in A])
    us = []
    for p in A:
        if p in xv:
            u = and_gate(B, xv[p], -wv[p])
            us.append(u)
        else:
            us.append(-wv[p])
    B.add(*us)
    meta = {'D': D, 'a': a, 'A': A, 'prime': sorted(prime), 'rough': rough,
            'xv': xv, 'wv': wv, 'nv': B.nv, 'ncl': len(B.cl)}
    return B.cl, meta


def solve(D, a, solver_name='cadical153', timeout=None):
    from pysat.solvers import Solver
    cl, meta = build(D, a)
    t0 = time.time()
    with Solver(name=solver_name, bootstrap_with=cl) as s:
        sat = s.solve()
        model = None
        if sat:
            model = s.get_model()
    return sat, model, meta, time.time() - t0


def model_to_S(model, meta):
    pos = set(v for v in model if v > 0)
    return sorted([p for p in meta['A'] if p in meta['prime'] or meta['xv'].get(p, 0) in pos])


if __name__ == '__main__':
    # quick test: known N failure at S30 (D=55), a=68
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 55
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 68
    t0 = time.time()
    sat, model, meta, dt = solve(D, a)
    print('D', D, 'a', a, 'sat', sat, 'nv', meta['nv'], 'ncl', meta['ncl'], 'time', round(dt, 2))
    if sat:
        S = model_to_S(model, meta)
        print('S', S)
        n = len(S)
        rows = c.rows_all(S, D)
        print('n', n, 'rank_a', c.rank_rows([rows[k] for k in c.Res_fast(D, a)]), 'n-1', n - 1)
