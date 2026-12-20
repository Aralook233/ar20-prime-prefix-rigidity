"""Scan N(S_m) for all admissible residue classes a mod 1155 (D>1155)."""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ


def primes_upto(N):
    sieve = bytearray(b'\x01') * (N + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
    return [i for i in range(N + 1) if sieve[i]]


def adm_mod(a):
    return all(a % q != RQ[q] for q in QS)


def res_mask_residues(a):
    # residues r mod 1155 with r == a-RQ[q] mod q for some q
    return [r for r in range(1155) if any((r - (a - RQ[q])) % q == 0 for q in QS)]


def main():
    pr = primes_upto(6000)
    ms = [int(x) for x in sys.argv[1:]] or [340, 341, 342, 343, 344, 345]
    for m in ms:
        S = [(pr[i] - 3) // 2 for i in range(1, m)]
        D = max(S)
        rows = rows_all(S, D)
        bad = []
        t0 = time.time()
        for a in range(1155):
            if not adm_mod(a):
                continue
            R = [k for k in range(1, D + 1)
                 if any((k - (a - RQ[q])) % q == 0 for q in QS)]
            rk = rank_sub(rows, R)
            if rk != len(S) - 1:
                bad.append((a, rk, len(R)))
                if len(bad) <= 8:
                    print('NFAIL m', m, 'D', D, 'a', a, 'rank', rk, 'n-1', len(S) - 1, '|R|', len(R), flush=True)
        print('m', m, 'D', D, 'n', len(S), 'bad classes', len(bad), 'time', round(time.time() - t0, 1), flush=True)


if __name__ == '__main__':
    main()
