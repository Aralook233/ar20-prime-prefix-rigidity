import sys,json
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *

def corr_mask(S,W):
    D=max(S); pos={p:i for i,p in enumerate(S)};rows=rows_all(S,D)
    wm=0
    for p in W:wm^=1<<pos[p]
    out=0
    for k in range(1,D+1):
        if (rows[k]&wm).bit_count()&1:out|=1<<k
    return out

def poly_from_indices(ind):return sum(1<<i for i in ind)
def bitlist(v):return [i for i in range(v.bit_length()) if (v>>i)&1]
def recip(v,D):
    out=0
    for i in bitlist(v):
        if i<=D:out^=1<<(D-i)
    return out

def defect_test(S,t,W):
    D=max(S); n=len(S); g=t-D; assert max(W)<=D and set(W)<=set(S)
    A=poly_from_indices(S); Wp=poly_from_indices(W); AR=recip(A,D); WR=recip(Wp,D)
    P=0
    # W(x) A(x^-1): use A(x^-1) Laurent; coefficients positive etc. Shifted centered polynomial:
    # compute C_k for k=1..D directly then C polynomial
    rows=rows_all(S,D);wm=0;pos={p:i for i,p in enumerate(S)}
    for p in W:wm^=1<<pos[p]
    C=0; T=[]
    for k in range(1,D+1):
        if (rows[k]&wm).bit_count()&1:
            T.append(k)
            s=t-k
            if s in set(S) and t-D<=s<=D:
                # U should automatically be [t-D, D]
                C^=1<<s
    # C^R defined with x^D, even if C lower degree
    # x^t C^R + x^{D-t} C; the second is C shifted down by g=t-D.
    assert C == (C<<g if False else C) or True
    assert (C & ((1<<(t-D))-1))==0, 'C not supported at exponents >= g'
    CR=recip(C,D)
    RHS=(CR<<t) ^ (C>>(t-D))
    LHS=(Wp*0)
    # multiply polynomials over F2: bit parity polynomial multiplication
    def mul(a,b):
        out=0
        for i in bitlist(a): out ^= b<<i
        return out
    LHS=mul(Wp,AR)^mul(WR,A)
    return LHS==RHS, T, bitlist(C), LHS, RHS

# D=2309 certificate
cert=json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
print('cert keys',list(cert.keys())[:20])
S=cert.get('S') or cert.get('S_list')
if S is None:
  for k,v in cert.items():
    if isinstance(v,list) and len(v)>100: print(k,len(v),v[:5])
else:
  W=cert.get('W0') or cert.get('W')
  print('S',len(S),'W',W,'Tcert',cert.get('T_w'))
  ok,T,C,_,_=defect_test(S,2330,W)
  print('D2309 defect identity',ok,'T',T,'C support',C)

# m29 failure witness one nonconstant null vector from linear algebra
S=shifted_exponents(29);D=max(S);t=step_point(29);rows=rows_all(S,D);K=bset(S,t);n=len(S)
from proper_null import rref_nullspace
ns=rref_nullspace([rows[k] for k in K],n)
v=next(x for x in ns if x!=(1<<n)-1)
W=[S[i] for i in range(n) if (v>>i)&1]
ok,T,C,_,_=defect_test(S,t,W)
print('m29 defect identity',ok,'W',W,'T',T,'C support',C)

# m30 low-support nonsymmetric examples, exact T
S=shifted_exponents(30);D=max(S);n=len(S)
for W in [[10,13,19],[2,22,35,55],[7,50]]:
 T=bitlist(corr_mask(S,W)); print('m30 W',W,'T',T,'weight',len(T),'<=n',len(T)<=n)
# m30 E
t=step_point(30); E=sorted(t-s for s in S if 1<=t-s<=D)
print('m30 n',n,'D',D,'t',t,'E',E,'|E|',len(E))
