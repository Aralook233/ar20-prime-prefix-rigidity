# SAT search for a counterexample to the low-window rank lemma:
# palindromic H deg h, symmetric G deg<=h, G not in {0,H}, support(A0 G) subset support(A)
# on indices <= N=max(56,2h).
#
# Encoding: E H = A G truncated to degree N, where E_n is present (free) only for
# n with a_n=1, and forced 0 at composite positions (a_n=0). H(0)=H(h)=1,
# H_i=H_{h-i}, G_i=G_{h-i}.
# Usage: python sat_counterexample.py h [solver]
import sys, time
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver
import sympy as sp

def build(h, verbose=False):
    N = max(56, 2 * h)
    a = [1 if sp.isprime(2 * n + 3) else 0 for n in range(N + 1)]
    cnf = CNF()
    pool = IDPool()
    def newv():
        return pool.id()
    T = newv()
    cnf.append([T])           # constant true
    # free H bits i=1..floor(h/2); H_0=H_h=1, H_i=H_{h-i}
    hv = {}
    for i in range(1, h // 2 + 1):
        hv[i] = newv()
    def hlit(i):
        if i == 0 or i == h:
            return T
        j = min(i, h - i)
        if j == 0:
            return T
        return hv[j]
    # free G bits i=0..floor(h/2)
    gv = {}
    for i in range(0, h // 2 + 1):
        gv[i] = newv()
    def glit(j):
        return gv[min(j, h - j)]
    # E variables only at allowed (prime) indices
    ev = {}
    for n in range(N + 1):
        if a[n]:
            ev[n] = newv()
    def add_and(a1, b1, z):
        # z <-> a1 & b1, where a1,b1 are literals and z is a variable
        cnf.append([-z, a1])
        cnf.append([-z, b1])
        cnf.append([-a1, -b1, z])
    def add_xor_zero(lits):
        # XOR of literals = 0; remove constants T/-T (T is true var)
        parity = False
        vs = []
        for l in lits:
            if l == T:
                parity = not parity
            elif l == -T:
                pass
            else:
                vs.append(l)
        if not vs:
            if parity:
                cnf.append([])
            return
        acc = vs[0]
        for xx in vs[1:]:
            z = newv()
            # z = acc XOR xx
            cnf.append([-acc, -xx, -z])
            cnf.append([acc, xx, -z])
            cnf.append([acc, -xx, z])
            cnf.append([-acc, xx, z])
            acc = z
        if parity:
            cnf.append([acc])
        else:
            cnf.append([-acc])
    prod = {}  # (i,k) -> literal for H_i E_k
    def prod_lit(i, k):
        # H_i * E_k ; E_k only exists if a[k]=1
        if not a[k]:
            return None
        if i == 0 or i == h:
            return ev[k]        # H_i = 1
        key = (min(i, h - i), k)
        if key not in prod:
            z = newv()
            add_and(hlit(i), ev[k], z)
            prod[key] = z
        return prod[key]
    for n in range(N + 1):
        lits = []
        # (E H)_n = sum_i E_{n-i} H_i
        for i in range(0, min(h, n) + 1):
            k = n - i
            if a[k]:
                lits.append(prod_lit(i, k))
        # (A G)_n = sum_j a_{n-j} G_j, j<=min(h,n)
        for j in range(0, min(h, n) + 1):
            if a[n - j]:
                lits.append(glit(j))
        add_xor_zero(lits)
    # exclude G=0
    cnf.append([gv[i] for i in range(0, h // 2 + 1)])
    # exclude G=H: at least one free coordinate differs
    diffs = []
    for i in range(0, h // 2 + 1):
        # diff = G_i xor H_i
        hh = hlit(i)
        gg = gv[min(i, h - i)]
        if hh == T:
            # diff = not G_i
            diffs.append(-gg)
        else:
            z = newv()
            cnf.append([-hh, -gg, -z])
            cnf.append([hh, gg, -z])
            cnf.append([hh, -gg, z])
            cnf.append([-hh, gg, z])
            diffs.append(z)
    cnf.append(diffs)
    if verbose:
        print('h', h, 'N', N, 'vars', pool.top, 'clauses', len(cnf.clauses), flush=True)
    return cnf, pool, (hv, gv, ev, a, T)

def main():
    h = int(sys.argv[1])
    name = sys.argv[2] if len(sys.argv) > 2 else 'cadical153'
    t = time.time()
    cnf, pool, data = build(h, verbose=True)
    with Solver(name=name, bootstrap_with=cnf.clauses) as s:
        sat = s.solve()
        print('h', h, 'solver', name, 'SAT' if sat else 'UNSAT', 'time', round(time.time() - t, 2), flush=True)
        if sat:
            model = set(x for x in s.get_model() if x > 0)
            hv, gv, ev, a, T = data
            H = 1 | (1 << h)
            for i, v in hv.items():
                if v in model:
                    H |= 1 << i
                    if i != h - i: H |= 1 << (h - i)
            G = 0
            for i, v in gv.items():
                if v in model:
                    G |= 1 << i
                    if i != h - i: G |= 1 << (h - i)
            print('H', hex(H), 'G', hex(G), 'h', h)
            print('Gval', G.bit_length() - 1 if G else -1, 'weight', bin(G).count('1'))
            open('sat_solution_h%d.txt' % h, 'w').write('%d\n%d\n%d\n' % (h, H, G))
    return

if __name__ == '__main__':
    main()
