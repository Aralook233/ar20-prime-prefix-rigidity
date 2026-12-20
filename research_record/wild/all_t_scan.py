from ar20lib import *
import time
T0=time.time()
for m in list(range(30,121)):
    S,D,t0,rows,B,rb=pdata(m); n=len(S); SS=set(S)
    # test all t D+1..2D; rank all rows via prefix recurrence group by t? just call rank
    bad=[]
    for t in range(D+1,2*D+1):
        rb=[rows[k] for k in range(1,D+1) if t-k not in SS]
        if rank(rb)<n-1: bad.append(t)
    print('m',m,'D',D,'actual_t',t0,'bad_count',len(bad),'bad_first',bad[:20],'bad_prime',[t for t in bad if isprime(2*t+3)][:10],flush=True)
print('total time',time.time()-T0)
