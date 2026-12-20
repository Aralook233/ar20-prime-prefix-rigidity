exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
import random
def dk(S,k):
    D=max(S); Ss=set(S); r=0
    for i,p in enumerate(S):
        if (p-k in Ss)^(p+k in Ss): r|=1<<i
    return r
def inner_direct(S,w,k):
    Ss=set(S); return sum((w>>i)&1 for i,p in enumerate(S) if ((p-k in Ss)^(p+k in Ss)))%2
ok=True
for trial in range(200):
    S=sorted(random.sample(range(0,40),random.randint(4,15)))
    if random.random()<.5 and 0 not in S: S=[0]+S
    n=len(S); w=random.randrange(1<<n)
    x=random.choice(S); idx=S.index(x); w=w & ~(1<<idx)  # require w(x)=0
    S2=[p for p in S if p!=x]
    # w values on S2: bit positions shift for p after x
    w2=0
    for i,p in enumerate(S):
        if p!=x and (w>>i)&1: w2 |= 1<<S2.index(p)
    for k in range(1,max(S)+1):
        lhs=inner_direct(S2,w2,k)
        # w(x-k)+w(x+k) using original w at values
        def wval(z):
            return (w>>S.index(z))&1 if z in S else 0
        rhs=inner_direct(S,w,k)^wval(x-k)^wval(x+k)
        if lhs!=rhs: ok=False; print('mismatch',S,x,k); break
    if not ok: break
print('deletion formula verified on 200 random cases:',ok)

