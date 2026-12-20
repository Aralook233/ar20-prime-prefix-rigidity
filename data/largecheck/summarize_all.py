import glob, collections, json, os

OUT = r'F:\GoldBach\ar20_largecheck\main_out'
rows = {}
for fn in glob.glob(os.path.join(OUT, 'chunk_*.txt')):
    for line in open(fn):
        a = line.split()
        if len(a) != 5:
            raise Exception('bad line: ' + line)
        m = int(a[0]); h = int(a[1]); d = int(a[2]); rank = int(a[3]); st = a[4]
        if m in rows:
            raise Exception('duplicate ' + str(m))
        rows[m] = (h, d, rank, st)

allm = sorted(rows)
print('total m', len(allm), 'from', allm[0], 'to', allm[-1])
print('status', collections.Counter(v[3] for v in rows.values()))
print('gaps', [m for i, m in enumerate(allm[1:], 1) if m != allm[i - 1] + 1][:10])
print('non-optimal', [(m, v) for m, v in rows.items() if not (v[3] == 'OK' and v[2] == v[1] - 1)][:5])
hist = collections.Counter(v[0] for v in rows.values())
print('h histogram', sorted(hist.items()))
print('max h (h,m)', max((v[0], m) for m, v in rows.items()))
print('sum 2^d', sum(1 << v[1] for v in rows.values()))
print('max d', max(v[1] for v in rows.values()))

for lo, hi in [(9, 17000), (17001, 30000), (30001, 40000), (40001, 50000), (50001, 60000), (60001, 70000), (70001, 80000), (80001, 90000), (90001, 100000), (17001, 100000), (9, 100000)]:
    sub = {m: v for m, v in rows.items() if lo <= m <= hi}
    if not sub:
        continue
    hs = collections.Counter(v[0] for v in sub.values())
    print('\nrange', lo, hi, 'n', len(sub), 'status', collections.Counter(v[3] for v in sub.values()))
    print(' max h', max((v[0], m) for m, v in sub.items()), 'top', sorted(((v[0], m) for m, v in sub.items()), reverse=True)[:16])
    print(' hist', sorted(hs.items()))
    print(' sum 2^d', sum(1 << v[1] for v in sub.values()), 'max d', max(v[1] for v in sub.values()))
    print(' h>=18', sum(1 for v in sub.values() if v[0] >= 18), ' h>=24', sum(1 for v in sub.values() if v[0] >= 24))

# compare with hvals_30000 where available
hv = {}
for line in open(r'F:\GoldBach\markel-lean\ar20_work\dir1\hvals_30000.txt'):
    a = line.split(); hv[int(a[0])] = int(a[1])
mis = [(m, rows[m][0], hv[m]) for m in allm if m in hv and rows[m][0] != hv[m]]
print('\nhvals_30000 overlap', sum(1 for m in allm if m in hv), 'mismatches', len(mis), mis[:5])

js = {
    'm_min': allm[0], 'm_max': allm[-1], 'count': len(allm),
    'status_counts': dict(collections.Counter(v[3] for v in rows.values())),
    'sum_2pow_d': sum(1 << v[1] for v in rows.values()),
    'max_h': max(v[0] for v in rows.values()),
    'max_h_at': max(((v[0], m) for m, v in rows.items()))[1],
    'h_histogram': {str(k): v for k, v in sorted(hist.items())},
    'hvals_30000_mismatches': len(mis),
}
json.dump(js, open(os.path.join(OUT, 'summary.json'), 'w'), indent=1)
print('\nwrote', os.path.join(OUT, 'summary.json'))


