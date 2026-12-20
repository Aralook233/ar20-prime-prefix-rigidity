from collections import defaultdict
rows=[eval(l) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt')]
d=defaultdict(set)
for m,h,ss in rows:
    for t,e,T,sr,tr,s in ss: d[(t,T,sr,tr)].add(s)
for k in sorted(d): print(k,'#polys',len(d[k]),'ord2',__import__('sympy').n_order(2,k[1]) if k[1]>1 else 1)
