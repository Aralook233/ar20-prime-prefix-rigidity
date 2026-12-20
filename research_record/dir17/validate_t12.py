import pickle, sys
from collections import defaultdict
base=r'F:\GoldBach\markel-lean\ar20_work'
fn=sys.argv[1] if len(sys.argv)>1 else 'scan_t12.out.pkl'
meta=pickle.load(open(base+r'\dir17\\'+fn,'rb'))
rows=[eval(l) for l in open(base+r'\dir13\factor_high12.txt')]
# mask over m for h>=12 rows
mask=0; rowT=defaultdict(set)
for m,h,ss in rows:
    mask |= (1<<m)
    for t,e,T,sr,tr,s in ss:
        rowT[T].add(m)
print('h>=12 rows',len(rows),'mask bits',mask.bit_count())
bad=0
for T in sorted(meta['t_of']):
    pred=meta['bitsH'].get(T,0) & mask
    predset=set(i for i in range(pred.bit_length()) if (pred>>i)&1)
    act=rowT.get(T,set())
    # dir13 has factor degree t<=22; our scan t<=12; restrict comparisons only to T in rowT with t<=12
    if predset!=act:
        print('MISMATCH T',T,'t',meta['t_of'][T],'pred',len(predset),'act',len(act),'pred-act',sorted(predset-act)[:10],'act-pred',sorted(act-predset)[:10])
        bad+=1
# T with data degree>12 are absent from scan; check none of them have t<=12
degT={}
for m,h,ss in rows:
    for t,e,T,sr,tr,s in ss: degT[T]=t
extra=[T for T in rowT if T not in meta['t_of']]
print('T in data not in scan:',sorted((T,degT[T]) for T in extra))
print('mismatches',bad)
# Also T=1
pred=meta['bitsH'][1] & mask
predset=set(i for i in range(pred.bit_length()) if (pred>>i)&1)
print('T=1',len(predset),len(rowT.get(1,set())),predset==rowT.get(1,set()))
