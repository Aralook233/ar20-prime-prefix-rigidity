from ar20lib import *
import time
Pmax=sieve(400000)
def primept(x): return x>=0 and 2*x+3<len(Pmax) and Pmax[2*x+3]

def next_exp(D):
    p=2*D+5
    while p>=len(Pmax) or not Pmax[p]:p+=2
    return (p-3)//2

t0=time.time()
for k in range(0,6):
    c=1152+1155*k
    for delta in [0,2,3,5,7,11]:
        D=c+delta
        if not primept(D):continue
        # S: all actual prime-exponent points r in [0,D] whose reflection is also prime-exponent; union core S30,D
        S=[r for r in range(D+1) if primept(r) and (c-r<0 or c-r>D or primept(c-r))]
        S=sorted(set(S)|set(S_of_m(30))|{D})
        n=len(S); rows=rows_all(S); SS=set(S)
        # test prime targets D<t<=2D (all)
        bad=[]
        for t in range(D+1,2*D+1):
            if not primept(t):continue
            rb=[rows[kk] for kk in range(1,D+1) if t-kk not in SS]
            if rank(rb)<n-1:bad.append(t)
        if bad:
            print('FAIL k',k,'c',c,'delta',delta,'D',D,'n',n,'bad',bad[:20],'count',len(bad),flush=True)
        else:
            print('ok k',k,'delta',delta,'D',D,'n',n,flush=True)
print('time',round(time.time()-t0,1))
