from ar20lib import *
import random,time
rng=random.Random(777)
for m in [150,200,300,500,750,1000,1500,2000]:
    S,D,t0,rows,B,rb=pdata(m); n=len(S); SS=set(S)
    ts=set(rng.sample(range(D+1,2*D+1),min(40, D)))
    # include actual next and some structured targets
    ts.add(t0); ts.add(2*D); ts.add(D+1)
    bad=[]; t0time=time.time()
    for t in sorted(ts):
        rb=[rows[k] for k in range(1,D+1) if t-k not in SS]
        if rank(rb)<n-1:bad.append(t)
    print('m',m,'n',n,'D',D,'tested',len(ts),'bad',bad,'time',round(time.time()-t0time,1),flush=True)
