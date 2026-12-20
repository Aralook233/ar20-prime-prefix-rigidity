"""screen.py -- produce screening.json (the tables cited in REPORT.md)."""
import json
import pickle
import itertools

F = pickle.load(open("features_all.pkl", "rb"))
pos = F["pos"]; neg = F["neg"]
names = sorted(pos[30].keys())
N = list(neg)

# --- set level, training positives m=30..130
Ptrain = list(range(30, 131))
out = {"set_level": {}, "pair_level": {}}
excl = {}
for k in names:
    pv = [pos[m][k] for m in Ptrain]
    lo, hi = min(pv), max(pv)
    ex = [e for e in N if neg[e][k] < lo or neg[e][k] > hi]
    excl[k] = dict(lo=lo, hi=hi, excluded=len(ex), excluded_names=ex)
out["set_level"]["n_features"] = len(names)
out["set_level"]["n_negatives"] = len(N)
out["set_level"]["exclusion_counts_histogram"] = {
    str(c): sum(1 for k in names if excl[k]["excluded"] == c)
    for c in sorted(set(excl[k]["excluded"] for k in names))}
out["set_level"]["features_excluding_all"] = [
    dict(feature=k, lo=excl[k]["lo"], hi=excl[k]["hi"])
    for k in names if excl[k]["excluded"] == len(N)]
top = sorted(names, key=lambda k: -excl[k]["excluded"])[:20]
out["set_level"]["top"] = [dict(feature=k, **{kk: excl[k][kk] for kk in
                                              ("lo", "hi", "excluded")}) for k in top]
out["set_level"]["per_negative_total_excluded_by"] = {
    e: sum(1 for k in names if excl[k]["excluded_names"].count(e) == 1) for e in N}
# 22 features with 0 excluded; names for sanity
out["set_level"]["features_zero_excluded"] = [k for k in names if excl[k]["excluded"] == 0]

# --- set level, all actual prefixes m=9..130 as positives
small = pickle.load(open("feat_smallpos.pkl", "rb"))
Pall = {**small, **{m: pos[m] for m in Ptrain}}
one = []; inter = []
for k in names:
    pv = [Pall[m][k] for m in Pall]
    lo, hi = min(pv), max(pv)
    if all(neg[e][k] < lo for e in N):
        one.append(dict(feature=k, direction="pos>neg", threshold=lo))
    if all(neg[e][k] > hi for e in N):
        one.append(dict(feature=k, direction="pos<neg", threshold=hi))
    if all(neg[e][k] < lo or neg[e][k] > hi for e in N):
        inter.append(dict(feature=k, lo=lo, hi=hi))
out["set_level"]["all_prefix_positives_m9_130"] = dict(one_sided=one, interval=inter)

# --- pair level
G = pickle.load(open("feat_pair.pkl", "rb"))
ppos = G["pos"]; pneg = G["neg"]
hold = pickle.load(open("feat_pair_holdout.pkl", "rb"))
pn = sorted(ppos[30].keys())
pones = []; pinter = []
for k in pn:
    pv = [ppos[m][k] for m in ppos]
    lo, hi = min(pv), max(pv)
    if all(pneg[e][k] < lo for e in pneg):
        pones.append(dict(feature=k, direction="pos>neg", threshold=lo))
    if all(pneg[e][k] > hi for e in pneg):
        pones.append(dict(feature=k, direction="pos<neg", threshold=hi))
    if all(pneg[e][k] < lo or pneg[e][k] > hi for e in pneg):
        pinter.append(dict(feature=k, lo=lo, hi=hi))
out["pair_level"] = dict(n_pos=len(ppos), n_neg=len(pneg),
                         one_sided=pones, interval_on_train=pinter)
# interval after adding held-out positives m=131..300
Pallp = {**ppos, **hold}
pinter2 = []
for k in pn:
    pv = [Pallp[m][k] for m in Pallp]
    lo, hi = min(pv), max(pv)
    if all(pneg[e][k] < lo or pneg[e][k] > hi for e in pneg):
        pinter2.append(dict(feature=k, lo=lo, hi=hi))
out["pair_level"]["interval_after_holdout_to300"] = pinter2

json.dump(out, open("screening.json", "w"), indent=1, default=str)
print("wrote screening.json")
print("set features:", len(names), " excluded-all:", out["set_level"]["features_excluding_all"])
print("all-prefix positives m9..130: one-sided", one, "interval", inter)
print("pair one-sided:", pones)
print("pair interval train:", pinter)
print("pair interval after holdout:", pinter2)
