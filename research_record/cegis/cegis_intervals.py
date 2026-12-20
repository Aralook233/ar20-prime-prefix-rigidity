"""cegis_intervals.py -- counterexample-guided threshold synthesis (set level).

Hypothesis family H: a single feature f with an interval [lo, hi] (or a
conjunction of such intervals, handled in cegis_conj.py).  A hypothesis is
'consistent' with the labelled pool (P, N) iff f(S) in [lo,hi] for all
S in P and f(S) notin [lo,hi] for all S in N.  The tightest interval for a
feature is [min_P f, max_P f].

CEGIS loop:
  fit      : candidates = features whose [min_P f, max_P f] excludes all N
  validate : on held-out actual prefixes m=131..M_VAL and held-out
             negatives, find a counterexample
  add      : add the counterexample to the labelled pool and refit
"""
from __future__ import annotations

import json
import pickle
import sys
import time

from ar20core import shifted_exponents, step_point, top_point
from features import set_features
from examples import _build_negatives, load_reflection

HERE_PKL = "features_all.pkl"


def load_features(M_VAL=500):
    """Feature dict for positives m=30..M_VAL and the 13 negatives."""
    try:
        d = pickle.load(open(HERE_PKL, "rb"))
        if d.get("M_VAL", -1) >= M_VAL:
            return d
    except Exception:
        pass
    pos = {}
    t0 = time.time()
    for m in range(30, M_VAL + 1):
        pos[m] = set_features(shifted_exponents(m))
    neg = {}
    for e in _build_negatives() + [load_reflection()]:
        neg[e["name"]] = set_features(e["S"])
    d = {"pos": pos, "neg": neg, "M_VAL": M_VAL}
    pickle.dump(d, open(HERE_PKL, "wb"))
    print("features computed in %.1fs" % (time.time() - t0))
    return d


def interval_candidates(pos, neg, pkeys, nkeys):
    """features whose [min over P, max over P] excludes every negative."""
    names = sorted(pos[pkeys[0]].keys())
    out = []
    for k in names:
        pv = [pos[m][k] for m in pkeys]
        lo, hi = min(pv), max(pv)
        if all(neg[e][k] < lo or neg[e][k] > hi for e in nkeys):
            out.append(dict(feature=k, lo=lo, hi=hi))
    return out


def run(M_VAL=500, verbose=True):
    d = load_features(M_VAL)
    pos, neg = d["pos"], d["neg"]
    nkeys_all = sorted(neg)
    P = list(range(30, 131))
    N = list(nkeys_all)
    log = []
    it = 0
    while True:
        it += 1
        cand = interval_candidates(pos, neg, P, N)
        names = [c["feature"] for c in cand]
        untested = [m for m in range(max(P) + 1, M_VAL + 1)]
        # validate each candidate against all untested positives AT ONCE:
        # a candidate survives held-out validation iff its interval contains
        # every held-out positive value.
        survivors = []
        killed = {}
        for c in cand:
            k, lo, hi = c["feature"], c["lo"], c["hi"]
            bad = [m for m in untested if not (lo <= pos[m][k] <= hi)]
            if bad:
                killed[k] = bad[0]
            else:
                survivors.append(c)
        if verbose:
            print(f"iter {it}: |P|={len(P)} |N|={len(N)} interval-candidates={len(cand)} "
                  f"after held-out validation survivors={len(survivors)}")
            print("   candidates:", names)
            if killed:
                print("   killed by held-out positives:",
                      {k: v for k, v in list(killed.items())[:20]})
        log.append(dict(iter=it, P_size=len(P), N_size=len(N),
                        candidates=names, survivors=[c["feature"] for c in survivors],
                        killed_first=killed))
        if not killed:
            break
        # add counterexamples: for every killed candidate, add its first
        # counterexample positive to P (CEGIS), then refit
        new = sorted(set(killed.values()))
        for m in new:
            if m not in P:
                P.append(m)
        P.sort()
        if it > 5000:
            break
    return dict(survivors=survivors, log=log, P=P)


if __name__ == "__main__":
    M_VAL = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    res = run(M_VAL)
    print("\nFINAL surviving interval hypotheses (after CEGIS loop):")
    for c in res["survivors"]:
        print("  %-26s [%.6g, %.6g]" % (c["feature"], c["lo"], c["hi"]))
    json.dump(res, open("cegis_intervals_result.json", "w"), indent=1)
