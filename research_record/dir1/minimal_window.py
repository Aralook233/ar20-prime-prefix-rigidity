import sys, time
import sympy as sp
C=28
N=100
t0=time.time()
a=[1 if sp.isprime(2*n+3) else 0 for n in range(N+1)]
maxneed=0; arg=None
hist={}
for h in range(0,C+1):
    nvars=h//2+1
    free=h//2
    for mask in range(1<<free):
        H=1 | (1<<h)
        for i in range(1,free+1):
            if (mask>>(i-1))&1:
                H|=1<<i
                if i!=h-i: H|=1<<(h-i)
        hc=[(H>>i)&1 for i in range(h+1)]
        a0=[0]*(N+1)
        basis={}; r=0; need=-1
        for n in range(N+1):
            s=a[n]; up=min(h,n)
            for i in range(1,up+1):
                if hc[i]: s^=a0[n-i]
            a0[n]=s
            if a[n]==0:
                x=0
                for j in range(0,min(n,h)+1):
                    if a0[n-j]:
                        vi=j if j<=h-j else h-j
                        x^=1<<vi
                xx=x
                while xx:
                    p=xx.bit_length()-1
                    if p in basis: xx^=basis[p]
                    else: basis[p]=xx;r+=1;break
            if need<0 and r==nvars-1: need=n
        if need<0: need=N+1
        hist[need]=hist.get(need,0)+1
        if need>maxneed: maxneed=need; arg=(h,hex(H))
print('max minimal N needed',maxneed,'arg',arg,'elapsed',time.time()-t0)
print('hist of minimal N:',sorted(hist.items()))
print('num with need>28',sum(v for k,v in hist.items() if k>28),' >56',sum(v for k,v in hist.items() if k>56))
