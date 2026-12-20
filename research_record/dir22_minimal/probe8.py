exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
def rank(rows):
    piv={}
    for x in rows:
        while x:
            b=x.bit_length()-1
            if b in piv:x^=piv[b]
            else:piv[b]=x;break
    return len(piv)
def Rbad(S):
    D=max(S); Sm=0
    for p in S: Sm|=1<<p
    n=len(S); dk=[0]*(D+1)
    for k in range(1,D+1): dk[k]=((Sm>>k)^(Sm<<k))&Sm
    bad=[]
    for a in range(1155):
        if any(a%q==RQ[q] for q in QS): continue
        ks=[k for k in range(1,D+1) if any(k%q==(a-RQ[q])%q for q in QS)]
        r=rank([dk[k] for k in ks])
        if r!=n-1: bad.append((a,n-1-r))
    return bad
for m in range(30,66):
    S=S_of_m(m); b=Rbad(S)
    print(m,max(S),len(S),'Rfailclasses',len(b),'first',b[:8])
