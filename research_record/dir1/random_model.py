import sys
from fractions import Fraction
# exact random-polynomial model for H = gcd(A, A^rev), A uniform monic deg D, const 1, D -> infinity
# factor counts over F2
def mobius(n):
    x=n; p=2; cnt=0
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
Hmax=120
# series as floats, index = h-degree
# self-reciprocal irreducible counts S_k; non-self-reciprocal pairs P_k
I=[0]*(Hmax+1); S=[0]*(Hmax+1)
for k in range(1,Hmax+1):
    I[k]=sum(mobius(d)*(2**(k//d)) for d in divisors(k))//k
S[1]=1
for k in range(2,Hmax+1,2):
    m=k//2
    S[k]=sum(mobius(d)*(2**(m//d)) for d in divisors(m) if d%2==1)//k
P=[(I[k]-S[k])//2 for k in range(Hmax+1)]
print('S',S[:31])
print('P',P[:21])
F=[0.0]*(Hmax+1); F[0]=1.0
def mul_geom(F,a,k,step):
    # multiply by (1-a)/(1-a z^step) truncated; here a=2^-k etc
    if a==0: return F
    G=[0.0]*(Hmax+1)
    # (1-a) sum_j a^j F shifted j*step
    pw=1.0
    j=0
    while j*step<=Hmax:
        c=(1-a)*pw
        sh=j*step
        for i in range(0,Hmax+1-sh):
            G[i+sh]+=c*F[i]
        pw*=a; j+=1
    return G
for k in range(1,Hmax+1):
    if S[k]:
        F=mul_geom(F,2.0**(-k),k,k)
    if P[k]:
        F=mul_geom(F,2.0**(-2*k),k,2*k)
print('sum',sum(F))
mean=sum(i*F[i] for i in range(Hmax+1))
print('mean h',mean)
c=0
for i in range(Hmax,0,-1):
    c+=F[i]
    if i%2==0: print('P(h>=%d) = %.6e'%(i,c))
# expected number among N consecutive m
for N in [1000,10000,17000,50000,100000,1000000]:
    print('N',N,'expected count h>=29 %.3f, h>=31 %.3f, h>=33 %.3f, h>=35 %.3f, h>=37 %.3f'%(N*sum(F[29:]),N*sum(F[31:]),N*sum(F[33:]),N*sum(F[35:]),N*sum(F[37:])))
print('top distribution:')
for i in range(0,41): print(i, '%.4e'%F[i])
