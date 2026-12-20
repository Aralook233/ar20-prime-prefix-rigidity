# Candidate obstructions for a minimal actual-prefix P/Rigid counterexample: numerical tests
import sys

def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(200000)
def S_of_m(m): return [(PR[i]-3)//2 for i in range(1,m)]
def D_of_m(m): return S_of_m(m)[-1]
def t_of_m(m): return (PR[m]-3)//2   # =D_{m+1}

def rows_all(S,D):
    rows=[0]*(D+1)
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            rows[S[j]-S[i]]^=(1<<i)^(1<<j)
    return rows
def rank(rows):
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b:r^=b[p]
            else:b[p]=r;break
    return len(b)
def rref_null(rows,n):
    rr=list(rows); piv=[]; row=0
    for col in range(n):
        idx=None
        for i in range(row,len(rr)):
            if (rr[i]>>col)&1: idx=i;break
        if idx is None: continue
        rr[row],rr[idx]=rr[idx],rr[row]
        for i in range(len(rr)):
            if i!=row and ((rr[i]>>col)&1): rr[i]^=rr[row]
        piv.append(col); row+=1
        if row==len(rr):break
    pset=set(piv); basis=[]
    for f in range(n):
        if f in pset:continue
        v=1<<f
        for r,c in zip(rr,piv):
            if (r>>f)&1:v|=1<<c
        basis.append(v)
    return basis
def norm_witnesses(rows,n):
    bas=rref_null(rows,n); full=(1<<n)-1; out=[]
    for mask in range(1,1<<len(bas)):
        v=0
        for j in range(len(bas)):
            if mask>>j&1:v^=bas[j]
        if v==0: continue
        if v&1: v^=full
        if v==0: continue
        if v not in out: out.append(v)
    return out

def describe(name,S,t):
    S=sorted(S); n=len(S); D=S[-1]; rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]
    E=[k for k in range(1,D+1) if t-k in S]
    rb=rank([rows[k] for k in B]); rall=rank(rows[1:])
    bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
    print('OBJECT',name); print('  S',S); print('  n',n,'D',D,'t',t,'g',t-D,'|B|',len(B),'rankB',rb,'n-1',n-1,'P',rb==n-1,'rankAll',rall,'Rigid',rall==n-1,'nullityB',len(bas),'norm_nonconst',len(ws))
    if rb==n-1: return
    full_E=set(E)
    # summarize candidates over all normalized witnesses
    c_const=0; c_tight=0; c_suppU=0; c_tail=0; c_both=0; c_nonconstR=0
    for v in ws:
        W=set(S[i] for i in range(n) if v>>i&1)
        T=set(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1))
        X=set(t-p for p in W)
        if W <= set(S[i] for i in range(n) if 1<=t-S[i]<=D): c_suppU+=1
        if not any(q<t-D for q in W): c_tail+=1
        if W <= set(S[i] for i in range(n) if 1<=t-S[i]<=D) and not any(q<t-D for q in W): c_both+=1
        if T==X: c_tight+=1
        # w1 constant (restriction to S without D)
        S1=S[:-1]; n1=len(S1)
        w1=v & ((1<<n1)-1)
        if w1==0 or w1==(1<<n1)-1: c_nonconstR+=1
    # constant restriction is the same for all? use w1==0 since normalized w(0)=0 implies constant =>0
    # compute per-witness list abbreviated
    print('  counts over',len(ws),'normalized witnesses: w1==0:',c_nonconstR,'tight(T=t-W):',c_tight,'supp⊆U:',c_suppU,'tail-zero:',c_tail,'both:',c_both)
    # print first/min witnesses
    v=min(ws,key=lambda z:z.bit_count()) if ws else None
    if v is not None:
        W=sorted(S[i] for i in range(n) if v>>i&1); T=sorted(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)); X=sorted(t-p for p in W)
        print('  min-weight normalized witness: W',W,'wt',len(W))
        print('    T',T,'|T|',len(T),'t-W',X,'T==t-W',T==X,'T<=E',set(T)<=full_E)
        print('    W⊆[t-D,D]:',all(t-p<=D for p in W),' W∩[0,t-D-1]:',sorted(p for p in W if p<t-D))
    return S,D,t,rows,ws

# actual minimal local P failures and nearby
for m in [3,26]:
    S=S_of_m(m); describe('actual prefix m=%d (P_{m-1} %s, P_m false)'%(m,'true' if m in (3,26) else '?'),S,t_of_m(m))
# Rigid failures
for m in [4,8]:
    S=S_of_m(m); describe('actual prefix m=%d Rigid-failure'%m,S,S[-1])
# chain example with two consecutive P-truths then failure
S0=[0,1,2,4]; print('chain P(S0,13)=',end=''); 
def Pt(S,t):
    S=sorted(S); D=S[-1]; rows=rows_all(S,D); return rank([rows[k] for k in range(1,D+1) if t-k not in S])==len(S)-1
print(Pt(S0,13),'P(S0+13,22)=',Pt(S0+[13],22),'P(S0+13+22,25)=',Pt(S0+[13,22],25))
describe('chain S=[0,1,2,4]->13->22->25 final',S0+[13,22],25)
