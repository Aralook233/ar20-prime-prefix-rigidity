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
    if kind=='uniform':
        x=rng.getrandbits(D-1)<<1 | 1
        x|=1<<D
    elif kind=='mod3':
        # bits only at n not divisible by 3; a0=1, top forced
        x=1|(1<<D)
        for n in range(1,D):
            if n%3 and rng.random()<0.5: x|=1<<n
    elif kind=='sparse':
        x=1|(1<<D)
        for n in range(1,D):
            if n%3 and rng.random()<p: x|=1<<n
    return x
rng=random.Random(12345)
for kind,D,N in [('uniform',192,3000),('mod3',193,3000),('sparse',193,3000),('uniform',400,1000),('mod3',400,1000)]:
    t=time.time(); cnt=collections.Counter()
    for i in range(N):
        A=sample(D,kind,rng)
        h=deg(gcdp(A,star(A,D)))
        cnt[h]+=1
    print(kind,'D',D,'N',N,'mean',sum(k*v for k,v in cnt.items())/N,'tail>=18',sum(v for k,v in cnt.items() if k>=18),'tail>=20',sum(v for k,v in cnt.items() if k>=20),'max',max(cnt),'time',round(time.time()-t,1),flush=True)
    print(' top',sorted(cnt.items())[:20],flush=True)
