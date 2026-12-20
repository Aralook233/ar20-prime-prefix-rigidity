from collections import defaultdict
rows=[eval(l) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt')]
d=defaultdict(set)
for m,h,ss in rows:
    for t,e,T,sr,tr,s in ss: d[T].add(e)
for T in sorted(d): print(T,sorted(d[T]))
