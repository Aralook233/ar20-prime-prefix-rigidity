import sympy as sp
from sympy import n_order, factorint, divisors
obs={}
for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt'):
    m,h,ss=eval(l)
    for t,e,T,sr,tr,s in ss: obs.setdefault(t,set()).add(T)
def admissible(T):
    for ell,k in factorint(T).items():
        if k>=2 and n_order(2,T//ell**(k-1))!=n_order(2,T): return False
    return True
for t in range(1,19):
    allT=[T for T in divisors((1<<t)-1) if T>1 and n_order(2,T)==t]
    adm=[T for T in allT if admissible(T)]
    print('t',t,'all',len(allT),'admissible',len(adm),'observed',sorted(obs.get(t,set())),'adm missing',sorted(set(adm)-obs.get(t,set())))
