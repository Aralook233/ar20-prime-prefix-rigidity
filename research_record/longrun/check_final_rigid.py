# Check full-row rigidity of the final chain set and of its extension by the failing target.
def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(20000)
def isp(n):
    if n<2:return False
    if n%2==0:return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True
QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def allowed(x): return all(not(RQ[q]<x and x%q==RQ[q]) for q in QS)
D=2309;c=2307
B=[r for r in range(D+1) if isp(2*r+3)]
Ss=set(B)
for r in B:
    x=c-r
    if 0<=x<=D and allowed(x): Ss.add(x)
Ss.add(D)
S=sorted(Ss)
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
print('final n',len(S),'rankAll',rank(rows_all(S,D)[1:]),'n-1',len(S)-1)
St=sorted(S+[2330]); rr=rows_all(St,2330); print('extended n',len(St),'rankAll',rank(rr[1:]),'n-1',len(St)-1,'Rigid',rank(rr[1:])==len(St)-1)
Bidx=[k for k in range(1,2330) if 2330-k not in St]
print('P(target) rankB',rank([rr[k] for k in Bidx]),'n-1(old)',len(St)-2)
