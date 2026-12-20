from ar20lib import *

def firstfull(S,rows,n,allowed):
    b={}
    for k in allowed:
        r=rows[k]
        while r:
            p=r.bit_length()-1
            if p in b:r^=b[p]
            else:b[p]=r;break
        if len(b)>=n-1:return k,len(b)
    return None,len(b)

for m in [30,31,32,33,34,35,40,50,75,100,150,200]:
    S,D,t,rows,B,rb=pdata(m); n=len(S); E=set(t-x for x in S if 1<=t-x<=D)
    K1,r1=firstfull(S,rows,n,range(1,D+1))
    K2,r2=firstfull(S,rows,n,[k for k in B])
    K3,r3=firstfull(S,rows,n,[k for k in B if k<=D//2])
    # ranks at selected prefixes
    def rankpref(K,allowed=None):
        arr=[rows[k] for k in range(1,min(K,D)+1) if (allowed is None or k in allowed)]
        return rank(arr)
    print('m',m,'n',n,'D',D,'t',t,'g',t-D,'first_all',K1,r1,'first_B',K2,r2,'first_B_half',K3,r3,'rank B<=D/2',rankpref(D//2,set(B)),'Ecount',len(E),'E<=n?',sum(k<=n for k in E))
