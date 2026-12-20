"""Directly enumerate the frozen AR20 condition on the literal prime prefixes."""
def primes_upto(N):
    s=bytearray(b'\x01')*(N+1); s[0:2]=b'\x00\x00'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(range(i*i,N+1,i)))
    return [i for i in range(N+1) if s[i]]
PR=primes_upto(200)
for m in range(9, 16):
    S=[PR[i] for i in range(1,m)]   # literal primeSet m = p_2..p_m
    n=len(S); pos={p:i for i,p in enumerate(S)}
    D=max(S)
    rows=[0]*(D+1)
    for i in range(n):
        for j in range(i+1,n):
            rows[S[j]-S[i]] ^= (1<<i)|(1<<j)
    good=[]
    for v in range(1<<n):
        ok=True
        for k in range(1,D+1):
            # crossing edges at distance k: exactly one endpoint in v
            if bin(rows[k] & v).count('1') & 1:
                ok=False; break
        if ok: good.append(v)
    const=[0,(1<<n)-1]
    print('m',m,'|S|',n,'D',D,'good',len(good),'equals {empty,full}:',sorted(good)==const)
