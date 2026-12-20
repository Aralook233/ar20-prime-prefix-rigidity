# Random search for prime-exponent-only chains from S30 with P-truths then a failure.
# Here all targets are shifted prime exponents, so the only departure from the actual prefix is skipping exponents.
import random, time

def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(20000)
def S_of_m(m): return [(PR[i]-3)//2 for i in range(1,m)]
def prime_exps_upto(M):
    out=[]; k=0
    # shifted prime exponents x with 2x+3 prime and x>=0: odd primes p>=3, x=(p-3)/2
    for p in PR:
        if p<3: continue
        x=(p-3)//2
        if x>M: break
        out.append(x)
    return out

def rows_all(S,D):
    rows=[0]*(D+1)
    for i in range(len(S)):
        bi=1<<i
        for j in range(i+1,len(S)):
            rows[S[j]-S[i]] ^= bi^(1<<j)
    return rows
def rank(rows):
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b:r^=b[p]
            else:b[p]=r;break
    return len(b)
def ptrue_with_rows(S,x,rows):
    n=len(S); D=S[-1]; ss=set(S)
    return rank([rows[k] for k in range(1,D+1) if x-k not in ss])==n-1

random.seed(1701)
M=320
PEX=prime_exps_upto(M)
start=S_of_m(30)
t0=time.time()
for trial in range(200):
    S=list(start); run=0; trace=[]
    for step in range(40):
        D=S[-1]; rows=rows_all(S,D)
        cand=[x for x in PEX if x>D]
        good=[]; bad=[]
        for x in cand:
            (good if ptrue_with_rows(S,x,rows) else bad).append(x)
        if bad:
            print('FOUND trial',trial,'run',run,'Ssize',len(S),'D',D,'bad first',bad[:10],'trace',trace,'time',round(time.time()-t0,1),flush=True)
            raise SystemExit
        if not good: break
        # bias to small candidates to stay in interesting range; random among first few
        idx=random.randrange(min(len(good), 8))
        x=good[idx]
        trace.append(x); S.append(x); run+=1
    if trial%10==0: print('trial',trial,'run',run,'D',S[-1],'time',round(time.time()-t0,1),flush=True)
print('none found')
