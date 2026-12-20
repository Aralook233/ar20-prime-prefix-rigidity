"""Deterministic structured families of prime-complete allowed S."""
import random
import math
import cpclib as c

KINDS = ['none', 'all', 'low2', 'low3', 'low4', 'high2', 'band02', 'band12',
         'band23', 'alt2', 'alt3', 'evenr', 'oddr', 'sqr', 'sq2r3', 'last5',
         'last10', 'first5', 'first10', 'dens10', 'dens25', 'dens50', 'dens75',
         'dens90', 'mod3_0', 'mod3_1', 'mod4_0', 'mod4_1']


def is_square(n):
    t = math.isqrt(n)
    return t * t == n


def build_S(D, kind, seed=1):
    """D must be allowed."""
    assert c.allowed(D)
    prime = set(c.prime_exps(D))
    rough = [r for r in range(D) if c.allowed(r) and not c.isprime(2 * r + 3)]
    sel = set()
    if kind == 'none':
        pass
    elif kind == 'all':
        sel = set(rough)
    elif kind == 'low2':
        sel = set(r for r in rough if r <= D // 2)
    elif kind == 'low3':
        sel = set(r for r in rough if r <= D // 3)
    elif kind == 'low4':
        sel = set(r for r in rough if r <= D // 4)
    elif kind == 'high2':
        sel = set(r for r in rough if r > D // 2)
    elif kind == 'band02':
        sel = set(r for r in rough if D // 5 < r <= 2 * D // 5)
    elif kind == 'band12':
        sel = set(r for r in rough if D // 2 < r <= 3 * D // 4)
    elif kind == 'band23':
        sel = set(r for r in rough if 2 * D // 3 < r <= 5 * D // 6)
    elif kind == 'alt2':
        sel = set(r for i, r in enumerate(rough) if i % 2 == 0)
    elif kind == 'alt3':
        sel = set(r for i, r in enumerate(rough) if i % 3 == 0)
    elif kind == 'evenr':
        sel = set(r for r in rough if r % 2 == 0)
    elif kind == 'oddr':
        sel = set(r for r in rough if r % 2 == 1)
    elif kind == 'sqr':
        sel = set(r for r in rough if is_square(r))
    elif kind == 'sq2r3':
        sel = set(r for r in rough if is_square(2 * r + 3))
    elif kind == 'last5':
        sel = set(rough[-5:])
    elif kind == 'last10':
        sel = set(rough[-10:])
    elif kind == 'first5':
        sel = set(rough[:5])
    elif kind == 'first10':
        sel = set(rough[:10])
    elif kind.startswith('dens'):
        p = int(kind[4:]) / 100.0
        rng = random.Random(seed * 1000003 + D * 1009 + int(kind[4:]))
        sel = set(r for r in rough if rng.random() < p)
    elif kind == 'mod3_0':
        sel = set(r for r in rough if r % 3 == 0)
    elif kind == 'mod3_1':
        sel = set(r for r in rough if r % 3 == 1)
    elif kind == 'mod4_0':
        sel = set(r for r in rough if r % 4 == 0)
    elif kind == 'mod4_1':
        sel = set(r for r in rough if r % 4 == 1)
    elif kind.startswith('only'):
        r0 = int(kind[4:])
        if r0 in rough:
            sel = {r0}
    elif kind == 'first2':
        sel = set(rough[:2])
    elif kind == 'first3':
        sel = set(rough[:3])
    elif kind == 'first20':
        sel = set(rough[:20])
    elif kind == 'lastrough':
        sel = set(rough[-1:])
    else:
        raise ValueError(kind)
    S = sorted(prime | sel | {D})
    return S


def check(S, residues=None, rows=None):
    D = S[-1]
    n = len(S)
    if rows is None:
        rows = c.rows_all(S, D)
    if residues is None:
        residues = c.all_adm_residues()
    bad = []
    for a in residues:
        r = c.rank_rows([rows[k] for k in c.Res_fast(D, a)])
        if r != n - 1:
            bad.append((a, r, n - 1))
    return bad
