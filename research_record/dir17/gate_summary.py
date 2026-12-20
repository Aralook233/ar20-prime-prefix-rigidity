# Compact gate summary for dir17.
import pickle, math
from collections import defaultdict
from sympy import factorint, n_order, totient, divisors

base=r'F:\GoldBach\markel-lean\ar20_work'
meta=pickle.load(open(base+r'\dir17\scan_t16.out.pkl','rb'))
rows=[eval(l) for l in open(base+r'\dir13\factor_high12.txt')]
t_of=meta['t_of']; norb=meta['norb']; sr=meta['selfrec']; cntH=meta['cntH']; cntA=meta['cntA']; MM=meta['MM']
bitsH=meta['bitsH']; bitsA=meta['bitsA']

print('=== scan coverage ===')
print('TMAX',meta['TMAX'],'MM',MM,'#candidate T (t<=16)',len(t_of),'total orbits',sum(norb.values()))
print('candidate T by t:',sorted((t,sum(1 for T in t_of if t_of[T]==t)) for t in set(t_of.values())))
# candidate counts to t=28
print('candidate orders T>1 with ord_T(2)=t, t<=28:')
ar=[]
for t in range(1,29):
    N=(1<<t)-1
    # count divisors T of N with ord=t via inclusion exclusion over d|t
    from sympy import mobius, divisor_count
    a=sum(int(mobius(t//d))*int(divisor_count(2**d-1)) for d in divisors(t))
    ar.append(a)
print(' counts:',ar,'total incl T=1',sum(ar),'nontrivial',sum(ar)-1)

print('\n=== validation against dir13 factor_high12 (h>=12) ===')
mask=0; rowT=defaultdict(set); degT={}
for m,h,ss in rows:
    mask |= 1<<m
    for t,e,T,srr,tr,s in ss: rowT[T].add(m); degT[T]=t
bad=0
for T in t_of:
    pred=bitsH.get(T,0)&mask
    ps=set(); x=pred
    while x:
        lb=(x&-x).bit_length()-1; ps.add(lb); x&=x-1
    if ps!=rowT.get(T,set()):
        bad+=1
        if bad<5: print(' mismatch',T,len(ps),len(rowT.get(T,set())))
print('rows',len(rows),'mismatches for T with t<=16:',bad)
print('dir13 orders with t>16 or T=1 (not in t<=16 scan):',sorted((T,degT.get(T,'?')) for T in rowT if T not in t_of))

print('\n=== observed H orders (dir13, 362 rows h>=12) ===')
obs=[]
# get degree from rows
degT={}
for m,h,ss in rows:
    for t,e,T,srr,tr,s in ss: degT[T]=t
for T in sorted(rowT,key=lambda T:(degT[T],T)):
    print(f' T={T:5d} t={degT[T]:2d} #m={len(rowT[T]):4d}')

print('\n=== parity-forced orders (index <=2, non-selfreciprocal, squarefree) for t<=28 ===')
par_even=[]; par_odd=[]; par_other=[]
for t in range(1,29):
    N=(1<<t)-1
    for T in divisors(N):
        T=int(T)
        if T==1: continue
        if int(n_order(2,T))!=t: continue
        ph=int(totient(T)); ind=ph//t
        if ind<=2:
            srr=(t%2==0 and (pow(2,t//2,T)+1)%T==0)
            sqfree=all(e==1 for e in factorint(T).values())
            om=len(factorint(T))
            # i=1: Phi_T irreducible, H => Phi_T|C (all T; selfrec automatic)
            #   squarefree i=1 orders are primes (primitive-root theorem) -> even.
            # i=2 and selfrec: two selfrec factors -> no parity forced.
            # i=2 and non-selfrec: reciprocal pair, H => Phi_T|C -> parity omega mod 2.
            if ind==1 and sqfree: par_even.append(T)
            elif ind==2 and not srr and sqfree:
                if om==1: par_even.append(T)
                else: par_odd.append(T)
            else: par_other.append((T,t,ind,srr,sqfree))
print('parity-forced orders predicting even m (i=1 primes, i=2 non-selfrec primes):',par_even)
print(' ... predicting odd m (i=2 non-selfrec squarefree composites):',par_odd)
print('other index<=2 (selfrec i=2: no forced parity; or saturation-excluded):',par_other)
print('observed H parity counts for these T (t<=16 scan):')
for T in par_even+par_odd:
    if T in t_of:
        b=bitsH.get(T,0); even=b&sum(1<<m for m in range(2,MM+1,2)); e=even.bit_count(); o=b.bit_count()-e
        print(f'  T={T:4d} pred={"even" if T in par_even else "odd"} obs even={e} odd={o}')
    else:
        print(f'  T={T:4d} pred={"even" if T in par_even else "odd"} (t>16, not scanned)')

print('\n=== random-orbit model and gate ===')
def admissible(T):
    if T==1: return True
    for l,k in factorint(T).items():
        if k>=2 and int(n_order(2,int(T//l**(k-1))))!=int(n_order(2,int(T))): return False
    return True
missing=[]; excluded=[]
for T in t_of:
    if T==1: continue
    t=t_of[T]; nb=norb[T]; s=sr[T]
    p=(1-(1-2.0**(-t))**nb) if s else (1-(1-2.0**(-2*t))**(nb//2))
    exp=MM*p; obs=cntH.get(T,0)
    if not admissible(T):
        if exp>1: excluded.append((T,t,round(exp,2),obs))
    else:
        if exp>1 and obs==0: missing.append((T,t,round(exp,2)))
print('admissible T with model expectation >1 and no occurrence (t<=16):',missing)
print('saturation-inconsistent T with model expectation >1:',excluded)
print('all observed H orders among t<=16 are admissible:',all(admissible(T) for T in t_of if cntH.get(T,0)>0))
