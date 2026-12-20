import sys, time, math
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\boundhunt')
from pmlib import sieve, rows_all
ms=[int(x) for x in sys.argv[1:]]
M=max(ms); H=M+10
nmax=max(1000,int(H*(math.log(H)+math.log(max(2.0,math.log(H))))*1.3)+1000)
PR=sieve(nmax)
for m in ms:
    S=[(PR[i]-3)//2 for i in range(1,m)]
    n=len(S); D=S[-1]
    t0=time.time(); rows=rows_all(S)
    b={}; L=None
    for k in range(1,D+1):
        r=rows[k]
        while r:
            p=r.bit_length()-1
            old=b.get(p)
            if old is not None: r^=old
            else:
                b[p]=r; break
        if len(b)==n-1:
            L=k; break
    print('m=%d n=%d D=%d Lstar=%s Lstar-(n-1)=%s time=%.1f' % (m,n,D,L,(L-(n-1)) if L else None,time.time()-t0), flush=True)
