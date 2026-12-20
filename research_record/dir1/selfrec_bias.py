src=open('divbias.py').read(); head=src.split('for k in range(1,11):')[0]
exec(head)
import time
def pal_monic(d):
    free=d//2
    for mask in range(1<<free):
        g=1|(1<<d)
        for i in range(1,free+1):
            if (mask>>(i-1))&1:
                g|=1<<i
                if i!=d-i:g|=1<<(d-i)
        yield g
t0=time.time()
for d in range(2,25,2):
    cnt=0; anomalies=[]
    for g in pal_monic(d):
        if is_irred(g):
            cnt+=1
            pr,r=prob_div(g)
            if pr is None or r!=d or abs(pr-2.0**(-d))>1e-30:
                anomalies.append((hex(g),r,pr))
    print('d',d,'selfrec irreducibles',cnt,'anomalies',anomalies,'elapsed',round(time.time()-t0,1),flush=True)
