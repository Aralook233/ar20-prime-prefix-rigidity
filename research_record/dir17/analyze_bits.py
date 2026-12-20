import pickle, sys, math
from collections import defaultdict, Counter
base=r'F:\GoldBach\markel-lean\ar20_work\dir17'
fn=sys.argv[1] if len(sys.argv)>1 else 'scan_t14.out.pkl'
meta=pickle.load(open(base+'\\'+fn,'rb'))
t_of=meta['t_of']; norb=meta['norb']; selfrec=meta['selfrec']
bitsH=meta['bitsH']; bitsA=meta['bitsA']; MM=meta['MM']

def bitcount(x): return x.bit_count()
def positions(x): 
    ps=[]; i=0
    while x:
        lb=(x&-x).bit_length()-1
        ps.append(lb); x &= x-1
    return ps

print('=== consecutive occurrences and parity ===')
print('T t norb sr | cntH consecH cntA consecA | H_even H_odd | A_even A_odd')
for T in sorted(t_of,key=lambda T:(t_of[T],T)):
    h=bitsH.get(T,0); a=bitsA.get(T,0)
    hc=bitcount(h&(h>>1)); ac=bitcount(a&(a>>1))
    if T==1: continue
    he=bitcount(h & sum(1<<m for m in range(0,MM+1,2)))
    ho=bitcount(h)-he
    ae=bitcount(a & sum(1<<m for m in range(0,MM+1,2)))
    ao=bitcount(a)-ae
    print(f'{T:5d} {t_of[T]:2d} {norb[T]:4d} {selfrec[T]:2d} | {bitcount(h):5d} {hc:4d} {bitcount(a):5d} {ac:4d} | {he:5d} {ho:5d} | {ae:5d} {ao:5d}')

print('\n=== residue distributions mod k for H occurrences (only T with cnt>=20) ===')
for k in [2,3,4,5,6,7,8,10,12,16,20]:
    print('--- k=',k)
    for T in sorted(t_of,key=lambda T:(t_of[T],T)):
        h=bitsH.get(T,0); cnt=bitcount(h)
        if T==1 or cnt<20: continue
        c=Counter(p%k for p in positions(h))
        vals=[c.get(r,0) for r in range(k)]
        # chi-square vs uniform
        exp=cnt/k
        chi=sum((v-exp)**2/exp for v in vals)
        # flag strong deviations heuristic threshold: chi > 3*df maybe
        if chi > 3*(k-1):
            print(f'T={T:5d} t={t_of[T]:2d} cnt={cnt:5d} chi={chi:8.1f} dist={vals}')
