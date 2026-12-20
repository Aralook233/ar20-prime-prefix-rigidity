import glob, re, hashlib

rows = {}
for fn in glob.glob(r"F:\GoldBach\ar20_largecheck\main_out\chunk_*.txt"):
    for line in open(fn):
        a = line.split()
        m = int(a[0])
        rows[m] = (int(a[1]), int(a[2]), int(a[3]), a[4])

out = r"F:\GoldBach\ar20_largecheck\ar20_check_9_100000.tsv"
with open(out, "w", newline="") as f:
    f.write("m\th\td\trank\tstatus\n")
    for m in sorted(rows):
        h, d, r, s = rows[m]
        f.write(f"{m}\t{h}\t{d}\t{r}\t{s}\n")
print("merged", len(rows), "->", out)
print("sha256", hashlib.sha256(open(out, "rb").read()).hexdigest())

prog = open(r"F:\GoldBach\ar20_largecheck\main_out\progress.log").read().splitlines()
recs = []
for l in prog:
    if l.startswith("chunk "):
        mm = re.match(r"chunk (\d+)-(\d+) done=.*cands=(\d+) rows=(\d+) maxrows=(\d+) chunksec=([\d.]+) wallsec=([\d.]+)", l)
        if mm:
            recs.append(tuple([int(mm.group(i)) for i in (1, 2, 3, 4, 5)] + [float(mm.group(6)), float(mm.group(7))]))
print("progress chunk records", len(recs), "sum rows", sum(r[3] for r in recs),
      "sum cands", sum(r[2] for r in recs), "max maxrows", max(r[4] for r in recs))
