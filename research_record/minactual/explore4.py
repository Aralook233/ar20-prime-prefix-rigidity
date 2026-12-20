exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\explore2.py',encoding='utf-8').read().split('def analyze')[0])
def rowsD(S,D): return rows_all(S,D)
def normvecs(bas,n):
    full=(1<<n)-1; out=[]
    for mask in range(1,1<<len(bas)):
        v=0
        for j in range(len(bas)):
            if mask>>j&1:v^=bas[j]
        if v==0:continue
        if v&1:v^=full
        if v==0:continue
        if v not in out:out.append(v)
    return out
def details(m):
    S=S_of_m(m); D=S[-1]; n=len(S); t=(PR[m]-3)//2
    rows=rows_all(S,D); B=[k for k in range(1,D+1) if t-k not in S]; E=[k for k in range(1,D+1) if t-k in S]
    bas=rref_null([rows[k] for k in B],n); vecs=normvecs(bas,n)
    print('=== m',m,'S',S,'D',D,'t',t,'g',t-D,'B',B,'E',E,'nullityB',len(bas),'normvecs',len(vecs))
    for v in vecs:
        W=sorted(S[i] for i in range(n) if v>>i&1)
        T=sorted(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1))
        X=sorted(t-p for p in W)
        print('  W',W,'|W|',len(W),'T',T,'t-W',X,'eq',T==X,'T subset E',set(T)<=set(E))
    return S,D,t,rows,vecs
# m=26
S,D,t,rows,vecs=details(26)
# r=restriction to S25; S25 = S[:-1] (since S sorted and last is D)
S1=S[:-1]; D1=S1[-1]; n1=len(S1); rows1=rows_all(S1,D1); u=D
B1=[k for k in range(1,D1+1) if u-k not in S1]; E1=[k for k in range(1,D1+1) if u-k in S1]
print('S25',S1,'D1',D1,'u',D,'B1',B1,'E1',E1)
for v in vecs:
    v1=v & ((1<<n1)-1)
    if v1&1: v1^=(1<<n1)-1
    W1=[S1[i] for i in range(n1) if v1>>i&1]
    T1=[k for k in range(1,D1+1) if ((rows1[k]&v1).bit_count()&1)]
    const = all(((v1>>i)&1)==((v1>>0)&1) for i in range(n1))
    print(' v full W',[S[i] for i in range(len(S)) if v>>i&1],'restriction w1 W(normalized)',W1,'const?',const,'defects wrt P25 B1',T1)
    print('   defects in B1∩E(S,D,t):',[k for k in T1 if k in B1 and (t-k in S)],'B1∩E=',[k for k in B1 if (t-k in S) and k<=D])
# m=3
S,D,t,rows,vecs=details(3)
print('m=3 normalized witnesses on S:',[[S[i] for i in range(len(S)) if v>>i&1] for v in vecs], 'S1',S[:-1],'w1 const?', [all(((v&((1<<(len(S)-1))-1))>>i&1)==(v&1) for i in range(len(S)-1)) for v in vecs])
# S30 N-failure t=68 from dir22
S30=S_of_m(31)  # m=31 gives 30 elements? S_m has m-1 elements. S_31 has 30 elements = S30 base of dir22 (the set with 30 elems? they list 29 elems!)
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]
print('len S30',len(S30),'S_30?',S_of_m(30)==S30,'S_31',S_of_m(31))
D30=max(S30); n30=len(S30); tt=68
rows30=rows_all(S30,D30)
E30=[k for k in range(1,D30+1) if tt-k in S30]; B30=[k for k in range(1,D30+1) if tt-k not in S30]
print('S30 n',n30,'D',D30,'t',tt,'g',tt-D30,'E30',E30,'B30',B30)
# kernel of rows E30 (since N fail: T_w ⊆ E30 means orthog to B30? N-fail witness is orthogonal to Res(68), not to B. But T_w⊆E30 iff orthog all B30 rows.)
bas=rref_null([rows30[k] for k in B30],n30)
print('nullity rows B30',len(bas),'rank',n30-len(bas))
for b in bas:
    W=[S30[i] for i in range(n30) if b>>i&1]; T=[k for k in range(1,D30+1) if ((rows30[k]&b).bit_count()&1)]
    print(' basis W',W,'T',T)

