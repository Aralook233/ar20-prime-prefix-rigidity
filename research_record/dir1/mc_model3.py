import random,time,collections
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
    while b:
        db=deg(b)
        while a and deg(a)>=db:a^=b<<(deg(a)-db)
        a,b=b,a
    return a
def sample(D,p,rng):
    x=1|(1<<D)
    for n in range(1,D):
        if n%3 and rng.random()<p: x|=1<<n
    return x
rng=random.Random(314159)
for kind,p,D,N in [('mod3',0.5,193,50000),('sparse',0.17,193,50000)]:
    t=time.time(); cnt=collections.Counter()
    for i in range(N):
        A=sample(D,p,rng); h=deg(gcdp(A,star(A,D))); cnt[h]+=1
    print(kind,'p',p,'N',N,'mean',sum(k*v for k,v in cnt.items())/N,'max',max(cnt),'time',round(time.time()-t,1))
    print(' freq h=0..12:',[round(cnt.get(i,0)/N,4) for i in range(13)])
    print(' tail counts:',{tt:sum(v for k,v in cnt.items() if k>=tt) for tt in [14,16,18,20,22,24,26,28,29,30]})
