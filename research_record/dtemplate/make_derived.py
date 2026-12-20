"""Build derived aggregate tables / JSON and m=8 reference from the out/ tables."""
import json
from collections import Counter, defaultdict

import numpy as np
import pandas as pd

OUT = "out/"
s = pd.read_csv(OUT + "summary.csv")
c = pd.read_csv(OUT + "components_nontriv.csv")
sg = pd.read_csv(OUT + "singleton_profile.csv")
t = pd.read_csv(OUT + "templates.csv")
r = pd.read_csv(OUT + "rank_check.csv")
lg = pd.read_csv(OUT + "largest_component.csv")

# ---------------- selected m table ----------------
sel = [9, 10, 11, 12, 14, 25, 30, 50, 100, 200, 500, 623, 624, 1000, 1500, 2000]
cols = ["m", "n", "D", "t", "nB", "uniq", "gu_edges_inB", "gu_comps", "gu_largest",
        "gu_second", "gu_largest_frac", "gu_nontriv_vertices", "gu_rank_unique",
        "gu_rank_fraction", "gu_min_cut_weight", "hb_edges", "hb_comps", "hb_largest",
        "hb_second", "hb_rank_unique", "hb_rank_fraction", "hb_min_cut_weight"]
s[s.m.isin(sel)][cols].to_csv("selected_m.csv", index=False)

# ---------------- largest-component cut table ----------------
rows = []
for m in sorted(s.m.unique()):
    for g in ("GU", "HB"):
        top = lg[(lg.m == m) & (lg.graph == g)].iloc[0]
        size = int(top["size"])
        rec = {"m": m, "graph": g, "largest_size": size, "largest_seconds": None,
               "support": top["vertices"], "syndrome_size": "", "syndrome_in_B": "",
               "cut_pairs": "", "cut_colours": "", "syndrome_density": "",
               "in_full_kernel": "", "in_B_kernel": ""}
        if size > 1:
            cc = c[(c.m == m) & (c.graph == g) & (c["size"] == size)]
            cc = cc.iloc[0]
            tgt = s.loc[s.m == m].iloc[0]
            rec.update({"syndrome_size": int(cc.syndrome_size),
                        "syndrome_in_B": int(cc.syndrome_in_B),
                        "cut_pairs": int(cc.cut_pairs),
                        "cut_colours": int(cc.cut_colours),
                        "syndrome_density": float(cc.syndrome_density),
                        "in_full_kernel": int(cc.in_full_kernel),
                        "in_B_kernel": int(cc.in_B_kernel)})
        else:
            prof = sg[(sg.m == m) & (sg.graph == g)].iloc[0]
            rec.update({"syndrome_size": float(prof.synd_mean),
                        "syndrome_in_B": float(prof.syndB_mean),
                        "cut_pairs": int(s.loc[s.m == m].iloc[0]["n"]) - 1,
                        "cut_colours": float(prof.cutcol_mean),
                        "syndrome_density": "mean_of_singletons",
                        "in_full_kernel": 0, "in_B_kernel": 0})
        rows.append(rec)
pd.DataFrame(rows).to_csv("largest_cut_checks.csv", index=False)

# ---------------- aggregates ----------------
def desc(series):
    a = pd.to_numeric(series, errors="coerce").dropna().astype(float)
    return {"min": float(a.min()), "median": float(a.median()), "mean": float(a.mean()),
            "max": float(a.max()), "sum": float(a.sum())}

agg = {
    "range": {"m_min": 9, "m_max": 2000, "count": int(len(s)),
              "note": "S_m = {(p-3)/2 : p prime, 3<=p<=p_m}, |S_m|=m-1"},
    "gu": {
        "connected_count": int(s.gu_connected.sum()),
        "uniq_differences": desc(s.uniq),
        "nontrivial_components_total": int((s.gu_comps - s.gu_isolated).sum()),
        "singleton_components_total": int(s.gu_isolated.sum()),
        "component_count": desc(s.gu_comps),
        "largest_component": desc(s.gu_largest),
        "largest_component_fraction_m_ge_30": desc(s.loc[s.m >= 30, "gu_largest_frac"]),
        "nontrivial_vertices": desc(s.gu_nontriv_vertices),
        "rank_unique_rows": desc(s.gu_rank_unique),
        "rank_fraction": desc(s.gu_rank_fraction),
        "min_cut_weight": desc(s.gu_min_cut_weight),
        "q_divides_all_unique_edges_m_count": int(s.gu_q_div_all.notna().sum()),
    },
    "hb": {
        "connected_count": int(s.hb_connected.sum()),
        "edges": desc(s.hb_edges),
        "zero_edge_m_count": int((s.hb_edges == 0).sum()),
        "component_count": desc(s.hb_comps),
        "largest_component": desc(s.hb_largest),
        "rank_fraction": desc(s.hb_rank_fraction),
        "q_divides_all_unique_edges_m_count": int(s.hb_q_div_all.notna().sum()),
    },
    "nontrivial_components": {},
    "templates": {
        "mod4_in_full_kernel_m": t.loc[t.mod4_in_full_kernel == 1, "m"].tolist(),
        "mod4_in_B_kernel_m": t.loc[t.mod4_in_B_kernel == 1, "m"].tolist(),
        "mod4_const_on_gu_m": t.loc[t.mod4_const_gu == 1, "m"].tolist(),
        "mod4_const_on_hb_count": int(t.mod4_const_hb.sum()),
        "mod4_syndrome_size": desc(t.mod4_synd_size),
        "mod4_syndrome_density": desc(t.mod4_synd_size / t.D),
        "w2307_weight_positive_count": int((t.w2307_weight > 0).sum()),
        "w2307_first_m": int(t.loc[t.w2307_weight > 0, "m"].min()),
        "w2307_weight": desc(t.w2307_weight),
        "w2307_syndrome_size_nonzero_weight": desc(t.loc[t.w2307_weight > 0, "w2307_synd_size"]),
        "w2307_syndrome_in_B_nonzero_weight": desc(t.loc[t.w2307_weight > 0, "w2307_synd_in_B"]),
        "w2307_in_full_kernel_nonzero_weight_count": int(((t.w2307_weight > 0) & (t.w2307_in_full_kernel == 1)).sum()),
        "w2307_in_B_kernel_nonzero_weight_count": int(((t.w2307_weight > 0) & (t.w2307_in_B_kernel == 1)).sum()),
        "w2307_const_gu_nonzero_weight_count": int(((t.w2307_weight > 0) & (t.w2307_const_gu == 1)).sum()),
        "w2307_const_hb_nonzero_weight_count": int(((t.w2307_weight > 0) & (t.w2307_const_hb == 1)).sum()),
        "refl2307_closed_nontrivial_components_gu": int(t.refl2307_closed_nontriv_gu.sum()),
        "refl2307_closed_nontrivial_components_hb": int(t.refl2307_closed_nontriv_hb.sum()),
        "max_refl2307_overlap_frac_gu": float(t.max_refl2307_overlap_frac_gu.max()),
        "max_refl2307_overlap_frac_hb": float(t.max_refl2307_overlap_frac_hb.max()),
    },
    "rank_checks": {
        "m_checked": int(len(r)), "m_max": int(r.m.max()),
        "m_list": "9..500 plus samples 600,700,...,2000",
        "gu_full_rigid_all": bool((r.gu_full_rigid == 1).all()),
        "hb_full_rigid_all": bool((r.hb_full_rigid == 1).all()),
        "hb_Pm_false_m": r.loc[r.hb_Pm_hold == 0, "m"].tolist(),
        "hb_Pm_true_m_count": int(r.hb_Pm_hold.sum()),
        "r_hb_minus_rank_value_counts": {str(k): int(v) for k, v in r.r_hb_minus_rank.value_counts().sort_index().items()},
    },
}
for g in ("GU", "HB"):
    z = c[c.graph == g]
    agg["nontrivial_components"][g] = {
        "count": int(len(z)),
        "size_distribution": {str(k): int(v) for k, v in z["size"].value_counts().sort_index().items()},
        "in_full_kernel_count": int(z.in_full_kernel.sum()),
        "in_B_kernel_count": int(z.in_B_kernel.sum()),
        "in_B_kernel_rows": z.loc[z.in_B_kernel == 1, ["m", "comp_id", "size", "comp_support"]].to_dict("records"),
        "least_period_q_positive_count": int((z.least_period_q > 0).sum()),
        "least_period_q_positive_max_m": int(z.loc[z.least_period_q > 0, "m"].max()) if (z.least_period_q > 0).any() else None,
        "least_period_q_positive_rows": z.loc[z.least_period_q > 0, ["m", "comp_id", "size", "least_period_q", "comp_support"]].to_dict("records"),
        "self_reflection_axis_positive_count": int((z.self_reflection_axis > 0).sum()),
        "is_interval_count": int(z.is_interval.sum()),
        "is_AP_count": int(z.is_AP.sum()),
        "is_AP_size_ge_3_count": int(z.loc[z["size"] >= 3, "is_AP"].sum()),
        "is_initial_segment_count": int(z.is_initial_segment.sum()),
        "is_AP_note": "all size-2 sets are trivially AP; none of size>=3 is AP/symmetric/interval",
        "eq_mod4_count": int(z.eq_mod4.sum()),
        "eq_mod4_complement_count": int(z.eq_mod4_complement.sum()),
        "syndrome_size": desc(z.syndrome_size),
        "syndrome_in_B": desc(z.syndrome_in_B),
        "syndrome_density": desc(z.syndrome_density),
        "cut_colours": desc(z.cut_colours),
    }
# singleton pooled stats
for g in ("GU", "HB"):
    z = sg[sg.graph == g]
    agg["nontrivial_components"][g]["singleton_synd_mean_pooled"] = float((z.synd_mean * z.singleton_count).sum() / z.singleton_count.sum())
    agg["nontrivial_components"][g]["singleton_periodic_any_q_total"] = int(z.periodic_any_q_count.sum())
    agg["nontrivial_components"][g]["singleton_total"] = int(z.singleton_count.sum())
    agg["nontrivial_components"][g]["singleton_periodic_any_q_m_ge_101"] = int(z.loc[z.m >= 101, "periodic_any_q_count"].sum())
    agg["nontrivial_components"][g]["singleton_total_m_ge_101"] = int(z.loc[z.m >= 101, "singleton_count"].sum())
with open("aggregates.json", "w") as f:
    json.dump(agg, f, indent=1)

# ---------------- m = 8 reference ----------------
def primes_upto(n):
    ss = bytearray(b"\x01") * (n + 1)
    ss[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if ss[i]:
            ss[i * i::i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i, x in enumerate(ss) if x]

pr = primes_upto(100)
S = [(pr[i] - 3) // 2 for i in range(1, 8)]
n, D = len(S), S[-1]
tval = (pr[8] - 3) // 2
cnt = Counter()
for i in range(n):
    for j in range(i + 1, n):
        cnt[S[j] - S[i]] += 1
uniq = sorted(d for d, v in cnt.items() if v == 1)
B = [k for k in range(1, D + 1) if tval - k not in S]
rows = []
for k in B:
    mask = 0
    for i, p in enumerate(S):
        if (p - k in S) ^ (p + k in S):
            mask |= 1 << i
    rows.append(mask)

def rank(rows):
    basis = {}
    for x in rows:
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    return len(basis)

w_mod4 = [p for p in S if p % 2 == 1]
syn = []
for k in range(1, D + 1):
    s = 0
    for p in w_mod4:
        s ^= ((p - k in S) ^ (p + k in S))
    if s:
        syn.append(k)
m8 = {
    "m": 8, "S": S, "n": n, "D": D, "t": tval, "B": B,
    "difference_multiplicity": {str(k): v for k, v in sorted(cnt.items())},
    "unique_differences": uniq,
    "mod4_template_support": w_mod4,
    "mod4_template_complement": [p for p in S if p not in w_mod4],
    "mod4_template_syndrome": syn,
    "mod4_template_in_full_kernel": len(syn) == 0,
    "rank_B_rows": rank(rows), "n_minus_1": n - 1,
    "note": "m=8 is the exceptional non-rigid value: mod-4 residue partition {5,13,17} (exponents {1,5,7}) is a full-row kernel vector; m>=9 has no such kernel vector.",
}
with open("m8_reference.json", "w") as f:
    json.dump(m8, f, indent=1)
print(json.dumps({"selected_rows": len(sel), "largest_cut_rows": len(rows), "m8": m8}, indent=1)[:2000])
print("wrote selected_m.csv largest_cut_checks.csv aggregates.json m8_reference.json")
