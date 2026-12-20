exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
S=S_of_m(30); a=68; n=len(S); rows=rows_res(S,a); basis=nullspace(rows,n)
w=min([b for b in basis if b!=(1<<n)-1], key=lambda b:b.bit_count())
W=[S[i] for i in range(n) if w>>i&1]
C=[x for x in S if x not in W]
print('W',W); print('C',C)
for q in QS:
    print('q',q,'Wres',sorted(set(x%q for x in W)),'Cres',sorted(set(x%q for x in C)))
# additive energy / difference profiles
from collections import Counter
print('W diffs mod1155? unique', len(set((x-y)%1155 for x in W for y in W if x!=y)))
# rank computations for single/pair weights across all a classes
bad=[]
def defclass(S,aa):
    rows=rows_res(S,aa)
    return len(S)-len(rref(rows,len(S))[0])
from itertools import combinations
allpairs=Counter()
for aa in range(1155):
    if any(aa%q==RQ[q] for q in QS): continue
    d=defclass(S,aa)
    if d>1: bad.append((aa,d))
print('S30 classes with deficiency>1 (a mod 1155):',bad[:20],len(bad))
print('def classes all:',[(aa,defclass(S,aa)) for aa in range(1155) if any(aa%q==RQ[q] for q in QS)==False and defclass(S,aa)>1][:10])
