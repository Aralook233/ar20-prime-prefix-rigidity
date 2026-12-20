import random
def dims_arr(h,H,N,Q,a):
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nv=h//2+1;basis={};r=0
    for n in range(N+1):
        if a[n]!=0: continue
        ok=False
        for q in range(3,Q+1,2):
            if (2*n+3)%q==0: ok=True;break
        if not ok: continue
        x=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:
                vi=j if j<=h-j else h-j
                x^=1<<vi
        while x:
            p=x.bit_length()-1
            if p in basis:x^=basis[p]
            else:basis[p]=x;r+=1;break
    return nv-r
def randH(h,rng):
    H=1|(1<<h);free=h//2
    for i in range(1,free+1):
        if rng.getrandbits(1):
            H|=1<<i
            if i!=h-i:H|=1<<(h-i)
    return H
rng=random.Random(555)
for name in ['only0','a012','a0124','allzero_after3']:
    for h in [10,20,30,40]:
        vals={}
        for trial in range(10):
            H=randH(h,rng);N=max(56,2*h)
            a=[0]*(N+1)
            if name=='only0': a[0]=1
            elif name=='a012':
                for n in (0,1,2):a[n]=1
            elif name=='a0124':
                for n in (0,1,2,4):a[n]=1
            elif name=='allzero_after3':
                for n in (0,1,2):a[n]=1
                for n in range(3,N+1):
                    if n not in Z7 if False else False: pass
            if name=='allzero_after3':
                # fill random non-zero-set positions with random values
                pass
            if name!='allzero_after3': d=dims_arr(h,H,N,7,a);vals[d]=vals.get(d,0)+1
        if name!='allzero_after3': print(name,'h',h,vals,flush=True)
