exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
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
D=2309;c=2307;t=2330
B=[r for r in range(D+1) if isp(2*r+3)]
S=set(B)
for r in B:
    x=c-r
    if 0<=x<=D and allowed(x): S.add(x)
S.add(D)
S=sorted(S); print('S size',len(S),'member checks',D in S,len(B),'t',t)
rows=rows_all(S,D); n=len(S)
Bidx=[k for k in range(1,D+1) if t-k not in S]; Eidx=[k for k in range(1,D+1) if t-k in S]
print('B rows',len(Bidx),'rankB',rank([rows[k] for k in Bidx]),'n-1',n-1,'rankAll',rank(rows[1:]))
W0=[47,49,50,52,53,55,2252,2254,2255,2257,2258,2260]
pos={p:i for i,p in enumerate(S)}; v=0
for p in W0: v|=1<<pos[p]
T=sorted(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1))
X=sorted(t-p for p in W0)
print('W0 all in S',all(p in pos for p in W0),'wt',len(W0))
print('T size',len(T),'T subset E?',set(T)<=set(Eidx),'T∩Bidx empty?',not(set(T)&set(Bidx)))
print('T',T)
print('T==t-W?',T==X)
print('W0 support⊆[t-D,D]=[21,2309]?',all(21<=p<=2309 for p in W0),'W∩[0,20]',[p for p in W0 if p<21])
print('tautological tail: S∩[0,20]',[p for p in S if p<=20])
