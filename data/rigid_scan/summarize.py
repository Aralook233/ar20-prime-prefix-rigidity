import csv
rows=list(csv.DictReader(open('allrow_scan_1001_5000.tsv',encoding='utf-8-sig',newline=''),delimiter='\t'))
print('count',len(rows),'first',rows[0]['m'],'last',rows[-1]['m'])
ms=[int(r['m']) for r in rows]
print('contiguous', sorted(ms)==list(range(1001,5001)))
bad=[r for r in rows if r['ok']!='OK' or r['nullity']!='1']
print('bad',len(bad), bad[:3])
print('max nullity',max(int(r['nullity']) for r in rows))
print('max D',max(int(r['D']) for r in rows),'at m',max(rows,key=lambda r:int(r['D']))['m'])
rp=[(int(r['rows_processed']),int(r['m'])) for r in rows]
print('max rows_processed',max(rp),'min',min(rp))
rt=[(float(r['rank_time_s']),int(r['m'])) for r in rows]
print('max rank_time',max(rt),'sum',round(sum(x for x,_ in rt),1))
print('max n',max(int(r['n']) for r in rows))
print('all rank=n-1',all(int(r['rank'])==int(r['n'])-1 for r in rows))
print('rows_processed-n max',max((int(r['rows_processed'])-int(r['n']),int(r['m'])) for r in rows))
