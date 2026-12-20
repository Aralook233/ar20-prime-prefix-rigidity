import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import primes_upto, is_prime

# h values for m=9..30000 from dir1 scan
hv = {}
for line in open(r"F:\GoldBach\markel-lean\ar20_work\dir1\hvals_30000.txt"):
    a,b=line.split()
    hv[int(a)]=int(b)
ps=primes_upto(400000)
# p_m = (m-1)th odd prime = ps[m] because ps[0]=2
survivors=[]
count_even_nonzero=0
count_no_t=0
examples={}
for m in range(10,30001):
    h=hv[m]
    if h==0 or h%2: continue
    count_even_nonzero+=1
    pm=ps[m-1]  # largest of first m-1 odd primes
    ts=[t for t in range(1,h//2+1) if is_prime(2*t+3) and is_prime(pm-2*t)]
    if not ts:
        count_no_t+=1
    else:
        survivors.append((m,h,pm,ts))
print("even h>0:",count_even_nonzero,"killed by endpoints:",count_no_t,"survivors:",len(survivors))
print("first 30 survivors:",survivors[:30])
print("first 20 killed:",[(m,hv[m],ps[m-1]) for m in range(10,30001) if hv[m]%2==0 and hv[m]>0 and not any(is_prime(2*t+3) and is_prime(ps[m-1]-2*t) for t in range(1,hv[m]//2+1))][:20])
