import re,csv
h=None; rows=[]; bd={}
for line in open('bscan_52.log'):
    m=re.match(r'h=(\d+) boundaryBadH=(\d+) primPairs=(\d+)',line)
    if m: h=int(m.group(1)); bd[h]=(int(m.group(2)),int(m.group(3))); continue
    m=re.match(r'\s+H=([0-9a-f]+)',line)
    if not m: continue
    H=int(m.group(1),16)
    for gm in re.finditer(r'G=([0-9a-f]+) prim=(\d+) t=(\d+) F=(\d+)',line):
        G=int(gm.group(1),16); pr=int(gm.group(2)); t=int(gm.group(3)); F=int(gm.group(4))
        if pr: rows.append((h,H,G,t,F))
print('total prim boundary pairs (all t):',len(rows))
print('with t>=1:',sum(1 for r in rows if r[3]>=1))
from collections import defaultdict
by=defaultdict(list)
for r in rows:
    if r[3]>=1: by[r[0]].append(r)
for h in sorted(by):
    print('h=%d: '%h+' | '.join('H=%x G=%x t=%d k=%d F=%d'%(H,G,t,h-2*t,F) for h,H,G,t,F in by[h]))
with open('primitive_boundary_pairs.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['h','H','G','t','k','F'])
    for h,H,G,t,F in rows:
        if t>=1: w.writerow([h,hex(H),hex(G),t,h-2*t,F])
print('boundary bad H counts:',{h:bd[h][0] for h in sorted(bd) if bd[h][0]>0})
print('prim counts:',{h:bd[h][1] for h in sorted(bd) if bd[h][1]>0})
