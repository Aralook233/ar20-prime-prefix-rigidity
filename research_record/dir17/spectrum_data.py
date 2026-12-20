# Summarize the realized order spectrum of H from dir13 factor_high12.txt
# and compare with structural quantities (phi(T), self-reciprocity, degree).
import sys, math
from collections import defaultdict, Counter
from sympy import totient, n_order, factorint

path = r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt'
rows = [eval(l) for l in open(path)]
print('rows', len(rows))

# occurrence-level counters: count each irreducible factor occurrence (with multiplicity)
occ = Counter()          # T -> total multiplicity in H
occ_distinct = Counter() # T -> number of (m, root-orbit) occurrences, i.e. sum over m of distinct factor degrees?
deg_of_T = {}
selfrec_of_T = {}
pair_degree = {}
for m,h,ss in rows:
    seen=set()
    for t,e,T,sr,tr,s in ss:
        occ[T]+=e
        deg_of_T[T]=t
        selfrec_of_T[T]=bool(sr)
        seen.add((t,T,sr))
    for (t,T,sr) in seen:
        occ_distinct[T]+=1

Ts = sorted(occ, key=lambda T:(deg_of_T[T],T))
print('\n T   t   phi  selfrec  mult_occ  m_occ  phi/(t*2^t)  expected*362?')
# per-m probability for H factor: selfrec: phi/t * 2^-t ; pair: phi/(2t)*2^-2t
for T in Ts:
    t=deg_of_T[T]; ph=int(totient(T)); sr=selfrec_of_T[T]
    if T==1:
        prob=1.0 # special: X+1 always divides? empirical
    elif sr:
        prob=ph/t*(2.0**-t)
    else:
        prob=ph/(2*t)*(2.0**(-2*t))
    print(f'{T:5d} {t:2d} {ph:8d} {str(sr):5s} occ={occ[T]:4d} dist={occ_distinct[T]:4d}  p_model={prob:.4e}  Np={prob*362:.3f}')

print('\nTotals: multiplicity occurrences',sum(occ.values()),'distinct (m,T,sr) occurrences',sum(occ_distinct.values()))
srT=[T for T in Ts if selfrec_of_T[T]]
nsrT=[T for T in Ts if not selfrec_of_T[T]]
print('selfrec T:',srT)
print('non-selfrec T:',nsrT)

# group by degree: observed count vs candidate counts by phi
print('\nBy degree: # candidate T (all divisors of 2^t-1 with ord=t), # observed, sum phi observed / sum phi candidates')
for t in sorted(set(deg_of_T.values())):
    N=(1<<t)-1
    allT=[]
    for T in range(1,N+1):
        # too slow for big t; use divisors via sympy
        pass
    from sympy import divisors
    allT=[T for T in divisors(N) if T>1 and n_order(2,T)==t]
    obs=[T for T in allT if T in occ]
    print('t',t,'#all',len(allT),'#obs',len(obs),
          'sumphi_all',sum(int(totient(T)) for T in allT),
          'sumphi_obs',sum(int(totient(T)) for T in obs),
          'obs T',sorted(obs))

# selfrec split: candidates in degree t: T | 2^(t/2)+1
print('\nSelfrec candidates by degree (T | 2^(t/2)+1, ord_T(2)=t):')
for t in sorted(set(deg_of_T.values())):
    if t%2: continue
    M=(1<<(t//2))+1
    from sympy import divisors
    cand=[T for T in divisors(M) if T>1 and n_order(2,T)==t]
    obs=[T for T in cand if T in occ]
    print('t',t,'cand',cand,'obs',obs,'sumphi cand',sum(int(totient(T)) for T in cand),'sumphi obs',sum(int(totient(T)) for T in obs))
