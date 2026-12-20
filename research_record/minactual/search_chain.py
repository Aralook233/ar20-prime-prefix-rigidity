import itertools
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
def Ptrue(S,t):
    D=S[-1]; rows=rows_all(S,D); n=len(S)
    B=[k for k in range(1,D+1) if t-k not in S]
    return rank([rows[k] for k in B])==n-1
allowed=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35]
# all subsets S of allowed[0:K] containing 0, size>=3; extensions by t in allowed later
K=12
A=allowed[:K]
found=[]
for mask in range(1,1<<K):
    if not(mask&1): continue
    S=[A[i] for i in range(K) if mask>>i&1]
    if len(S)<4: continue
    D=S[-1]
    later=[t for t in allowed if t>D]
    # first step P(S,t)
    good1=[t for t in later if Ptrue(S,t)]
    if not good1: continue
    for t in good1:
        S1=S+[t]
        later1=[tt for tt in allowed if tt>t]
        for u in later1:
            if Ptrue(S1,u):
                S2=S1+[u]
                for v in allowed:
                    if v<=u: continue
                    if not Ptrue(S2,v):
                        found.append((S,t,u,v)); break
                if found and found[-1][0]==S and found[-1][1]==t and found[-1][2]==u: break
        if found and found[-1][0]==S: break
    if found and found[-1][0]==S: break
    if len(found)>=5: break
print('found',len(found))
for x in found[:10]: print(x)
