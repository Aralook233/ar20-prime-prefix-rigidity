# Check necessary conditions for w=e_x+e_y on actual prefix m: C1,C2 over all q in S_{m-2}
# need primes up to enough for m<=3000
def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(200000)
def S_m(m): return [(PR[i]-3)//2 for i in range(1,m)]
surv=[]; cnt={1:0,2:0}; test=[]
for m in range(8,3001):
    S=S_m(m); S0=S[:-2]; x=S[-2]; y=S[-1]; z=(PR[m]-3)//2
    a=y-x; g=z-y; h=a+g
    ok=True
    for q in S0:
        if q+a not in S0 and q+h not in S: ok=False;break
    if ok:
        for q in S0:
            if q-a not in S0 and q+g not in S: ok=False;break
    if ok:
        surv.append((m,a,g,h)); 
    if a in cnt: cnt[a]+=1
print('m=8..3000 with top-two support necessary conditions satisfied:',surv[:20],'count',len(surv))
print('counts a=1,2 among m',cnt)
