"""Two allowed sets with the same residue counts mod 1155 and same D,n.

S_fail = S30+1155 fails N at 40 admissible residue classes.
S_pass is a mixed low/high lift of the same 29 residue classes; it passes
all 480 (N/R true).  Thus counts-per-residue (and D,n) do not determine N.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from analyze_s30_fail import S_m, primes_upto


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def RES():
    return [a for a in range(1155) if all(a % q != RQ[q] for q in QS)]


def bad(S, D):
    rows = rows_all(S, D); out = []
    for a in RES():
        K = [k for k in range(1, D + 1)
             if any((k - (a - RQ[q])) % q == 0 for q in QS)]
        d = len(S) - 1 - rank_sub(rows, K)
        if d:
            out.append((a, d))
    return out


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    Sfail = [x + 1155 for x in S30]
    Spass = [0, 1, 2, 4, 5, 7, 8, 17, 19, 22, 28, 34, 35, 47, 49, 52, 53,
             1165, 1168, 1169, 1175, 1180, 1184, 1187, 1193, 1195, 1198, 1205, 1210]
    D = 1210
    assert max(Sfail) == max(Spass) == D and len(Sfail) == len(Spass) == 29
    # Sfail is NOT residue-allowed: lifting the exceptional r_q by 1155 breaks
    # admissibility (this is why the example is only an auxiliary one).
    assert all(allowed(x) for x in Spass) and any(not allowed(x) for x in Sfail)
    cf = {}
    for x in Sfail:
        cf[x % 1155] = cf.get(x % 1155, 0) + 1
    cp = {}
    for x in Spass:
        cp[x % 1155] = cp.get(x % 1155, 0) + 1
    assert cf == cp
    bf = bad(Sfail, D); bp = bad(Spass, D)
    print('same residue-count map (29 residues each count 1):', cf == cp)
    print('S_pass allowed; S_fail NOT allowed (auxiliary), D', D, 'n', len(Sfail))
    print('bad classes Sfail:', len(bf), bf[:15])
    print('bad classes Spass:', len(bp), bp[:15])
    out = dict(Sfail=Sfail, Spass=Spass, D=D, n=29,
               same_residue_counts=cf == cp, bad_Sfail=bf, bad_Spass=bp,
               all_allowed=False, note='Sfail is not residue-allowed; auxiliary only')
    with open(os.path.join(HERE, 'residue_count_certificate.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print('saved residue_count_certificate.json')


if __name__ == '__main__':
    main()
