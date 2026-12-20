def dims(h,H,N,a):
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]:s^=a0[n-i]
        a0[n]=s
    nv=h//2+1;basis={};r=0
    for n in range(N+1):
        if a[n]!=0:continue
        x0=2*n+3
        if not any(x0%q==0 and x0!=q for q in (3,5,7,11)):continue
        z=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:z^=1<<(j if j<=h-j else h-j)
        while z:
            p=z.bit_length()-1
            if p in basis:z^=basis[p]
            else:basis[p]=z;r+=1;break
    return nv-r
for h in range(2,25):
    N=max(56,2*h);a=[0]*(N+1)
    for n in (0,1,2,4):a[n]=1
    bad=0
    for mask in range(1<<(h//2)):
        H=1|(1<<h)
        for i in range(1,h//2+1):
            if (mask>>(i-1))&1:
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        if dims(h,H,N,a)!=1:bad+=1
    print('h',h,'bad',bad,flush=True)
