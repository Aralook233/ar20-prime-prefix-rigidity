import sympy as sp, time
Nmax=100
a=[1 if sp.isprime(2*n+3) else 0 for n in range(Nmax+1)]
for h in range(8,29):
    nvars=h//2+1;free=h//2
    needs=[]; cntgt2h=0
    for mask in range(1<<free):
        H=1|(1<<h)
        for i in range(1,free+1):
            if (mask>>(i-1))&1:
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        hc=[(H>>i)&1 for i in range(h+1)]
        a0=[0]*(Nmax+1);basis={};r=0;need=-1
        for n in range(Nmax+1):
            s=a[n]
            for i in range(1,min(h,n)+1):
                if hc[i]: s^=a0[n-i]
            a0[n]=s
            if a[n]==0:
                x=0
                for j in range(0,min(n,h)+1):
                    if a0[n-j]:
                        vi=j if j<=h-j else h-j
                        x^=1<<vi
                while x:
                    p=x.bit_length()-1
                    if p in basis:x^=basis[p]
                    else:basis[p]=x;r+=1;break
            if need<0 and r==nvars-1:need=n
        needs.append(need)
    print('h',h,'maxneed',max(needs),'2h',2*h,'count need>2h',sum(1 for z in needs if z>2*h),'need values',sorted(set(needs)),flush=True)
