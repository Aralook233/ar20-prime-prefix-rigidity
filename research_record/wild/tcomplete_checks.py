from ar20lib import *

def allowed(x):
    for q in (3,5,7,11):
        r=(q-3)//2
        if x>r and x%q==r:return False
    return True

def next_exp_after(D):
    p=2*D+5
    while not isprime(p):p+=2
    return (p-3)//2

def ptest(S,t):
    D=S[-1]; SS=set(S); rows=rows_all(S)
    return rank([rows[k] for k in range(1,D+1) if t-k not in SS]),len(S)-1

def audit_set():
    D=2309;c=2307
    B=[x for x in range(D+1) if isprime(2*x+3)]
    return sorted(set(B)|{c-r for r in B if 0<=c-r<=D and allowed(c-r)}|{D})

if __name__=='__main__':
    t=2330; S=audit_set(); D=S[-1]
    between=[x for x in range(D+1,t+1) if isprime(2*x+3)]
    print('audit S n,D',len(S),D,'rank/n-1 at t=2330',ptest(S,t))
    print('true prime exponents in (D,t)',between[:-1],'; target in list',between[-1])
    t0=between[0]
    print('audit S at immediate-next target',t0,ptest(S,t0))
    Q=sorted(set(S)|{t0})
    print('audit S + first skipped true point, at t=2330',ptest(Q,t))
    Q2=sorted(set(S)|set(between[:-1]))
    print('audit S + all skipped true points below t, at t=2330',ptest(Q2,t))
    A=[x for x in range(t) if allowed(x)]
    print('all Allowed exponents <t (dense endpoint A_t): n,D',len(A),A[-1],'rank/n-1 at t',ptest(A,t))
