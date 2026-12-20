import random,time,collections
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
    while b:
        db=deg(b)
        while a and deg(a)>=db:a^=b<<(deg(a)-db)
        a,b=b,a
    return a
def sieve(n):
    isp=[True]*(n+1);isp[0]=isp[1]=False
    for i in range(2,int(n**0.5)+1):
        if isp[i]:
            for j in range(i*i,n+1,i):isp[j]=False
    return isp
def sample(D,p,rng,isp):
    x=1|(1<<D)
    for n in range(1,D):
        if isp[2*n+3] and rng.random()<p: x|=1<<n
    return x
rng=random.Random(271828)
for kind,p,D,N in [('primes',1.0,193,20000),('primes',0.4,193,20000),('primes',1.0,400,10000)]:
    isp=sieve(2*D+5); t=time.time(); cnt=collections.Counter()
    for i in range(N):
        A=sample(D,p,rng,isp); h=deg(gcdp(A,star(A,D))); cnt[h]+=1
    print(kind,'p',p,'D',D,'N',N,'mean',round(sum(k*v for k,v in cnt.items())/N,4),'max',max(cnt),'time',round(time.time()-t,1))
    print(' freq h=0..12:',[round(cnt.get(i,0)/N,4) for i in range(13)])
    print(' tail counts:',{tt:sum(v for k,v in cnt.items() if k>=tt) for tt in [14,16,18,20,22,24,26,28,29,30]})
