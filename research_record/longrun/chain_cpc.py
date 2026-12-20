# Test whether the D=2309 P-failure can be reached from S_30 by a chain of P-true additions.
import sys, time

def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(200000)
def S_of_m(m): return [(PR[i]-3)//2 for i in range(1,m)]
QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def allowed(x): return all(not(RQ[q]<x and x%q==RQ[q]) for q in QS)
def isp(n):
    if n<2:return False
    if n%2==0:return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True

def rows_all(S,D):
    rows=[0]*(D+1)
    for i in range(len(S)):
        bi=1<<i
        for j in range(i+1,len(S)):
            rows[S[j]-S[i]] ^= bi ^ (1<<j)
    return rows

def rank(rows):
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b: r ^= b[p]
            else: b[p]=r; break
    return len(b)

def ptrue(S,t,rows=None):
    D=S[-1]; n=len(S)
    if rows is None: rows=rows_all(S,D)
    B=[rows[k] for k in range(1,D+1) if t-k not in set(S)]
    return rank(B)==n-1

D=2309;c=2307;t=2330
B=[r for r in range(D+1) if isp(2*r+3)]
Sset=set(B)
for r in B:
    x=c-r
    if 0<=x<=D and allowed(x): Sset.add(x)
Sset.add(D)
target=sorted(Sset)
start=S_of_m(30)
assert set(start)<=set(target)
adds=[x for x in target if x>start[-1]]
S=list(start)
print('start',len(S),S[-1],'target',len(target),'adds',len(adds),flush=True)
t0=time.time()
for i,x in enumerate(adds,1):
    rows=rows_all(S,x)
    ok=ptrue(S,x,rows)
    print(i,x,'P',ok,'time',round(time.time()-t0,1),flush=True)
    if not ok:
        print('FIRST FAIL adding',x)
        break
    S.append(x)
else:
    print('all additions P-true; testing final target')
    rows=rows_all(S,S[-1]); print('final P',ptrue(S,t,rows),'rankB',rank([rows[k] for k in range(1,S[-1]+1) if t-k not in set(S)]),'n-1',len(S)-1)
