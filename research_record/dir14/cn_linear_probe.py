#!/usr/bin/env python3
"""Exact F2 probes for the linear-form / Alon-Furedi direction on AR20.

For a finite S subset N and k >= 1, the distance row is

    d_k(p) = 1[p+k in S] + 1[k <= p and p-k in S]   in F2,

for p in S.  The AR20 parity condition is v dot d_k = 0 for every k >= 1.
All arithmetic below is exact integer bit arithmetic.
"""

from __future__ import annotations


def f2_rank(rows):
    """Rank over F2 of a list of nonnegative integer bit vectors."""
    basis = {}
    for row in rows:
        x = row
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def distance_data(S):
    """Return D, row rank, nullity, number of distinct nonzero rows."""
    S = sorted(S)
    n = len(S)
    D = S[-1]
    inS = set(S)
    rows = []
    for k in range(1, D + 1):
        row = 0
        for i, p in enumerate(S):
            if ((p + k in inS) ^ (k <= p and p - k in inS)):
                row |= 1 << i
        rows.append(row)
    rank = f2_rank(rows)
    distinct_nonzero = len({row for row in rows if row})
    # The all-ones vector is in every row's orthogonal complement.
    ones = (1 << n) - 1
    assert all(bin(row & ones).count("1") % 2 == 0 for row in rows)
    return D, rank, n - rank, distinct_nonzero


def first_primes(count):
    primes = []
    x = 2
    while len(primes) < count:
        if all(x % d for d in range(2, int(x ** 0.5) + 1)):
            primes.append(x)
        x += 1
    return primes


def main():
    print("== shifted-prime initial segments ==")
    print("m n D rank nullity distinct_nonzero n-D")
    primes = first_primes(40)
    for m in range(6, 31):
        S = [(p - 3) // 2 for p in primes[:m] if p >= 3]
        D, rank, nullity, distinct = distance_data(S)
        print(m, len(S), D, rank, nullity, distinct, len(S) - D)

    print()
    print("== intervals S={0,...,n-1}: the only case D=n-1 ==")
    print("n D rank nullity ceil(n/2) distinct_nonzero n-t")
    for n in range(3, 13):
        D, rank, nullity, distinct = distance_data(range(n))
        assert D == n - 1
        print(n, D, rank, nullity, (n + 1) // 2, distinct, n - distinct)

    print()
    print("== exhaustive small sets S subset {0,...,9}, 0 in S ==")
    print("n count nullity_min nullity_max count_nullity_1")
    stats = {}
    for mask in range(1, 1 << 10):
        if not (mask & 1):
            continue
        S = [i for i in range(10) if (mask >> i) & 1]
        _, _, nullity, _ = distance_data(S)
        stats.setdefault(len(S), []).append(nullity)
    for n in sorted(stats):
        vals = stats[n]
        print(n, len(vals), min(vals), max(vals), vals.count(1))
    print("total sets:", sum(len(v) for v in stats.values()))

    print()
    print("== original all-nonzero quantifier check ==")
    print("For S={0,...,9}, the all-ones vector is a nonzero common-kernel vector.")
    S = list(range(10))
    D, rank, nullity, distinct = distance_data(S)
    print("n=10 D=10 rank=%d nullity=%d; 2^nullity-1=%d nonzero common-kernel vectors"
          % (rank, nullity, (1 << nullity) - 1))


if __name__ == "__main__":
    main()
