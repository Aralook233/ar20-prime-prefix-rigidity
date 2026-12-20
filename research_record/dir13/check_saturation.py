import sympy as sp
from sympy import n_order, factorint
rows=[eval(l) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt')]
seen={}
for m,h,ss in rows:
    for t,e,T,sr,tr,s in ss: seen.setdefault(T,set()).add(t)
print('distinct T',len(seen))
viol=[];ok=[]
for T,ts in sorted(seen.items()):
    tlist=ts
    for t in ts:
        c=0
        for ell,k in factorint(T).items():
            if k>=2:
                e=t//n_order(2,T//ell**(k-1))
                if e!=1: viol.append((T,t,ell,k,e))
                c+=1
        ok.append((T,t,len(ts)))
print('violations (unconditional, ignoring ell<=p_m):',viol)
print('numbers of T with >=2 exponent:',[ (T,t) for T,t,n in ok if any(k>=2 for k in factorint(T).values())])
# even without p bound all observed saturate
