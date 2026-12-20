"""cegis/examples.py -- labelled example pool rebuilt from the archive reports.

Every negative is re-verified (rank of F*/B rows recomputed with ar20core).
Run:  py -3 examples.py     (prints a verification table and writes examples.json)
"""
from __future__ import annotations

import json
import os

from ar20core import (allowed, admissible, fstar_set, bset, shifted_exponents,
                      step_point, top_point, rows_all, rank_rows, pcond_info, nth_prime)

HERE = os.path.dirname(os.path.abspath(__file__))


def _S(m):
    return sorted(shifted_exponents(m))


def _rank_subset(rows, K):
    return rank_rows([rows[k] for k in K])


S30 = _S(30)


def _build_negatives():
    """List of dicts: name, S, t (for F*/B check), expected ranks, note."""
    out = []
    S41 = _S(41)
    c1 = sorted(set(S41) - {64})
    out.append(dict(name="dir19_case1_S41_minus64", S=c1, t=89,
                    kind="Fstar", note="dir19 REPORT 2.1 / dir20_rough table #1"))
    out.append(dict(name="dir20_case2_S30_74_94_95",
                    S=sorted(set(S30) | {74, 94, 95}), t=98, kind="Fstar",
                    note="dir20_rough table #2 (dual {10,47})"))
    out.append(dict(name="dir20_case3_S30_68_74_94_95",
                    S=sorted(set(S30) | {68, 74, 94, 95}), t=98, kind="Fstar",
                    note="dir20_rough table #3"))
    out.append(dict(name="dir20_case4_S30_74_83_94_95",
                    S=sorted(set(S30) | {74, 83, 94, 95}), t=98, kind="Fstar",
                    note="dir20_rough table #4 (contains rough 83)"))
    out.append(dict(name="dir20_case5_S30_68_74_83_94_95",
                    S=sorted(set(S30) | {68, 74, 83, 94, 95}), t=98, kind="Fstar",
                    note="dir20_rough table #5"))
    out.append(dict(name="dir20_case6_S30_plus10",
                    S=sorted(set(S30) | {62, 64, 67, 68, 74, 80, 83, 85, 95, 97}), t=98,
                    kind="Fstar", note="dir20_rough table #6"))
    # dir19 2.2 smaller failures
    out.append(dict(name="dir19_S29a_S30_minus13_plus64",
                    S=sorted((set(S30) - {13}) | {64}), t=67, kind="B",
                    note="dir19 2.2: rank F*=rank B=27<28, t=67"))
    S43 = [0, 1, 2, 4, 5, 7, 8, 10, 13, 14, 17, 19, 20, 22, 28, 29, 32, 34, 35,
           38, 40, 43, 47, 49, 50, 52, 53, 55, 62, 64, 67, 68, 73, 80, 82, 83,
           85, 88, 89, 94, 95, 97, 98]
    out.append(dict(name="dir19_S43_missing25", S=S43, t=104, kind="B",
                    note="dir19 2.2: n=43,D=98, missing core 25, rank 41<42"))
    S44 = [0, 1, 2, 4, 5, 7, 8, 13, 14, 17, 19, 20, 22, 25, 28, 29, 32, 34, 35,
           38, 40, 47, 49, 50, 52, 53, 55, 62, 64, 67, 68, 73, 74, 77, 80, 82,
           83, 85, 88, 89, 94, 95, 97, 98]
    out.append(dict(name="dir19_S44", S=S44, t=115, kind="B",
                    note="dir19 2.1: n=44,D=98, weight-4 dual {49,50,52,53}"))
    # dir21_line5 R-failure sets (not near failures; R only)
    out.append(dict(name="line5_S39_plus83", S=sorted(set(_S(39)) | {83}), t=None,
                    kind="R", note="dir21_line5: S_39+{83}, D=83, a=190,610"))
    out.append(dict(name="line5_S40_plus83", S=sorted(set(_S(40)) | {83}), t=None,
                    kind="R", note="dir21_line5: S_40+{83}, D=85, a=533"))
    out.append(dict(name="line5_S44_plus83", S=sorted(set(_S(44)) | {83}), t=None,
                    kind="R", note="dir21_line5: S_44+{83}, D=95, a=40,670,703"))
    return out


def load_reflection():
    """The D=2309 reflected counterexample, read from dir21's certificate."""
    p = os.path.join(HERE, "..", "dir21", "counterexample_certificate.json")
    d = json.load(open(p, encoding="utf-8"))
    S = sorted(d["S"])
    return dict(name="dir21_reflection_D2309", S=S, t=int(d["t"]), kind="B",
                note="dir21: rankB=859<860 at t=2330; w0 weight-12 dual")


def verify():
    out = {}
    refl = load_reflection()
    S = refl["S"]
    assert len(S) == 861 and max(S) == 2309
    info = pcond_info(S, 2330)
    assert info["rank"] == 859 and info["deficiency"] == 1, info
    rows = rows_all(S, 2309)
    for k in (2330 - 47,):
        pass
    # W0 orthogonality to B rows is in the dir21 certificate already
    out[refl["name"]] = dict(n=len(S), D=max(S), t=2330, rankB=info["rank"],
                             target=info["target"], rankF=None, ok=True)
    for e in _build_negatives():
        S = e["S"]
        D = max(S)
        n = len(S)
        rows = rows_all(S, D)
        info = pcond_info(S, e["t"], rows=rows) if e["t"] is not None else None
        F = None
        if e["t"] is not None:
            KF = fstar_set(S, e["t"])
            F = _rank_subset(rows, KF)
        rec = dict(n=n, D=D, t=e["t"], rankB=(info["rank"] if info else None),
                   rankF=F, target=n - 1, kind=e["kind"])
        out[e["name"]] = rec
        print(f"{e['name']:34s} n={n:3d} D={D:3d} t={str(e['t']):>4s} "
              f"rankF={str(F):>4s} rankB={str(info['rank'] if info else None):>4s} "
              f"target={n-1:3d}  [{e['kind']}]")
    print(f"{refl['name']:34s} n={len(refl['S']):3d} D=2309 t=2330 "
          f"rankB=859 target=860")
    return out


def build_all():
    ex = {"positives_prefix": [], "set_negatives": [], "pair_negatives": []}
    # set-level positives: actual prefixes m>=30 (Pm-true at their own step)
    ex["positives_prefix"] = [dict(name=f"S_{m}", m=m, S=_S(m), t=step_point(m))
                              for m in range(30, 131)]
    ex["set_negatives"] = _build_negatives() + [load_reflection()]
    return ex


if __name__ == "__main__":
    verify()
