import random,time,collections
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
    while b:
        db=deg(b)
        while a and deg(a)>=db:a^=b<<(deg(a)-db)
        a,b=b,a
    return a
def sample(D,kind,rng,p=0.16):
    if kind=='mod3':
        x=1|(1<<D)
        for n in range(1,D):
            if n%3 and rng.random()<0.5: x|=1<<n
    elif kind=='sparse':
        x=1|(1<<D)
        for n in range(1,D):
            if n%3 and rng.random()<p: x|=1<<n
    return x
rng=random.Random(98765)
for kind,D,N in [('mod3',193,30000),('sparse',193,30000)]:
    t=time.time(); cnt=collections.Counter(); arr=[]
    for i in range(N):
        A=sample(D,kind,rng); h=deg(gcdp(A,star(A,D))); cnt[h]+=1
    print(kind,'D',D,'N',N,'mean',sum(k*v for k,v in cnt.items())/N,'max',max(cnt),'time',round(time.time()-t,1))
    print('freq h=0..12:',[round(cnt.get(i,0)/N,4) for i in range(13)])
    print('tail counts >=16..: ',{t:sum(v for k,v in cnt.items() if k>=t) for t in [16,18,20,22,24,26,28,30]})
