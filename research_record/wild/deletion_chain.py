from ar20lib import *
import time

def isp(n):
    d=2
    while d*d<=n:
        if n%d==0:return n==d
        d+= (1 if d==2 else 2)
    return n>=2
D=2309;c=2307;t=2330
B=[r for r in range(D+1) if isp(2*r+3)]
allowed=lambda x: all(x%q!={3:0,5:1,7:2,11:4}[q] or x<={3:0,5:1,7:2,11:4}[q] for q in (3,5,7,11))
Sset=set(B)
for r in B:
    x=c-r
    if 0<=x<=D and allowed(x): Sset.add(x)
Sset.add(D)
S=sorted(Sset)
print('S',len(S),S[-1])
def ptest(S):
    D=S[-1]; rows=rows_all(S); n=len(S); t=2330
    Bidx=[k for k in range(1,D+1) if t-k not in set(S)]
    return rank([rows[k] for k in Bidx]),n-1,len(Bidx)
print('full',ptest(S))
for delset in [[2254],[83],[2254,83],[2309]]:
    Q=[x for x in S if x not in delset]
    if Q[-1]<D: # target may need > max; still rank definition t fixed and B k<=max Q only
        pass
    st=time.time(); print('delete',delset,'n',len(Q),'D',Q[-1],'res',ptest(Q),'time',time.time()-st)
