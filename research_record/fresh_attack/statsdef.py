import sys,json
sys.path.insert(0,r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
def vdeg(v):return v.bit_length()-1
def modp(a,b):
 while a and vdeg(a)>=vdeg(b): a^=b<<(vdeg(a)-vdeg(b))
 return a
def gcd(a,b):
 while b:a,b=b,modp(a,b)
 return a
def bit(S,W=None):
 v=0
 for s in (S if W is None else W):v^=1<<s
 return v
def stats(name,S,t,W):
 D=max(S);n=len(S);U=[s for s in S if t-D<=s<=D];E={t-s for s in U}
 rows=rows_all(S,D);pos={p:i for i,p in enumerate(S)};wm=0
 for p in W:wm^=1<<pos[p]
 C=[]
 for k in E:
  if (rows[k]&wm).bit_count()&1:C.append(t-k)
 Wp=bit(W);Cp=bit(C);A=bit(S)
 print(name,'n',n,'D',D,'t',t,'g',t-D,'|U|',len(U),'W',len(W),'minmax',min(W),max(W),'sum',min(W)+max(W),'C',len(C),'minmaxC',min(C),max(C))
 print(' gcd(W,A)deg',vdeg(gcd(Wp,A)),'gcd(W,C)deg',vdeg(gcd(Wp,Cp)),'gcd(W,A^R)deg',vdeg(gcd(Wp,bit([D-s for s in S]))),'gcd(C,A)deg',vdeg(gcd(Cp,A)))
 # v at 1 via binomial coefficients mod2: multiplicity min j s.t hasse deriv nonzero
 def v1(poly):
  # multiplicity at x=1
  r=0
  while poly:
   if poly&1: break
   # derivative char2: nodes: divide? test multiplicity by g=(x+1)
   poly=modp(poly,3) # 3=x+1
   r+=1
  return r
 print(' v1(A),v1(A^R),v1(W),v1(C),v1(W+const?)', [v1(z) for z in [A,bit([D-s for s in S]),Wp,Cp]])

cert=json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
stats('D2309',cert['S'],2330,cert['W0'])
S=shifted_exponents(29);D=max(S);t=step_point(29);rows=rows_all(S,D);K=bset(S,t);n=len(S)
from proper_null import rref_nullspace
ns=rref_nullspace([rows[k] for k in K],n);v=next(v for v in ns if v!=(1<<n)-1);W=[S[i] for i in range(n) if (v>>i)&1]
stats('m29 W',S,t,W);stats('m29 W+1',S,t,[s for s in S if s not in W])
