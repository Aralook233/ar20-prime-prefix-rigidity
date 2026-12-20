# Analyze the 832-step P-true chain built in chain_cpc.py.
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
D=2309;c=2307;t=2330
B=[r for r in range(D+1) if isp(2*r+3)]
Sset=set(B)
for r in B:
    x=c-r
    if 0<=x<=D and allowed(x): Sset.add(x)
Sset.add(D)
target=sorted(Sset)
start=S_of_m(30)
adds=[x for x in target if x>start[-1]]
actualset=set(start)
for x in adds:
    if isp(2*x+3): actualset.add(x)
extra=[x for x in adds if not isp(2*x+3)]
print('start_size',len(start),'D30',start[-1])
print('adds',len(adds),'first',adds[:12],'last',adds[-5:])
print('composite extras',len(extra),'first',extra[:20])
# actual prime exponents interleaved count and first non-actual target
first_bad=None
for i,x in enumerate(adds,1):
    # x is an actual next shifted prime exponent iff all earlier elements of adds that are prime
    # have already occurred and x itself is prime-exponent
    if x in extra and first_bad is None: first_bad=(i,x)
print('first nonprime-exponent addition',first_bad)
print('prime-exponent additions',sum(isp(2*x+3) for x in adds),'composite extras',len(extra))
W0={47,49,50,52,53,55,2252,2254,2255,2257,2258,2260}
print('W0 subset target',W0<=set(target),'W0 first six in S30',sorted(W0 & set(start)))
print('W0 all prime exponents?',all(isp(2*x+3) for x in W0))

# incremental T for fixed W0
S=list(start)
W=W0 & set(S)
# initial T via pair enumeration
T=0
for i,p in enumerate(S):
    for q in S[i+1:]:
        if (p in W0) ^ (q in W0):
            T ^= 1 << (q-p)
maxD=S[-1]
def Ebits(S,t):
    sb=0
    for q in S:
        k=t-q
        if 1<=k<=S[-1]: sb |= 1<<k
    return sb
outside_count=[]
for i in range(len(adds)):
    x=adds[i]
    Ep=Ebits(S,x)
    out=T & ~Ep
    outside_count.append(out.bit_count())
    # P truth for this step is witnessed by the fixed restriction if T not subset E
    if out==0:
        print('UNEXPECTED subset at stage',i,'target',x)
        break
    # transition add x: pairs (p,x) contribute w(p) XOR w(x)
    c = 1 if x in W0 else 0
    for p in S:
        if ((p in W) ^ c):
            T ^= 1 << (x-p)
    if c: W.add(x)
    S.append(x)
# final test target t
Et=Ebits(S,t)
out=T & ~Et
print('fixed witness restricted: stages checked',len(outside_count),'all witnesses P-true?',all(v>0 for v in outside_count))
print('min/max number of outside-E defects along chain',min(outside_count),max(outside_count))
print('final T subset E?',out==0,'T weight',T.bit_count(),'E weight',Et.bit_count())
Tlist=[k for k in range(1,S[-1]+1) if T>>k&1]
print('final T',Tlist)
print('final t-W0',sorted(t-p for p in W0))
print('tight?',set(Tlist)==set(t-p for p in W0))
# Last stage outside defects and first stage etc
print('outside counts first20',outside_count[:20])
print('outside counts last20',outside_count[-20:])
