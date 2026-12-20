"""Find S containing 0,D with N failing, then compare S and D-S after adding x."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dir19'))
from lib19 import QS, RQ
from analyze_s30_fail import S_m, primes_upto
from reflection_transition_search import rankvec


def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)


def main():
    pr = primes_upto(4000)
    S30 = S_m(30, pr)
    cands = []
    for D in range(1156, 1400):
        if allowed(D):
            cands.append(sorted(S30 + [D]))
    found = 0
    for S in cands:
        D = S[-1]
        rv = rankvec(S, D)
        nb = sum(1 for d in rv if d)
        if nb:
            print('FAILING S30+{D}: D', D, 'n', len(S), '#bad', nb, 'maxdef', max(rv))
            found += 1
            if found >= 5:
                break
    if not found:
        print('no failing S30+{D} in range')
        return
