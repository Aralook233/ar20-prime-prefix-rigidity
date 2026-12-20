exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def rows_res(S,a):
    D=max(S); dk=rows_all(S,D); return [k for k in range(1,D+1) if any(k%q==(a-RQ[q])%q for q in QS)]
def describe_generic(name,S,rowidx,label):
    # rowidx list of rows k (within 1..D) that w must be orthogonal to
    S=sorted(S); n=len(S); D=S[-1]; rows=rows_all(S,D)
    bas=rref_null([rows[k] for k in rowidx],n); ws=norm_witnesses([rows[k] for k in rowidx],n)
    print('OBJECT',name); print('  S',S)
    print('  n',n,'D',D,'num rows',len(rowidx),'rank',n-len(bas),'nullity',len(bas),'norm_nonconst',len(ws))
    for v in ws:
        W=sorted(S[i] for i in range(n) if v>>i&1); T=sorted(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)
        )
        print('   witness W',W,'wt',len(W)); print('     T',T)
        for tt in ([68] if 'N' in label else [1234]):
            pass
    return rows,ws
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]
D=55; t=68
idx=rows_res(S30,t); rows,ws=describe_generic('S30 N-failure t=68 (Res rows)',S30,idx,'N')
for v in ws:
    W=sorted(S30[i] for i in range(len(S30)) if v>>i&1); T=set(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)); X=set(t-p for p in W)
    E=set(k for k in range(1,D+1) if t-k in S30); Bset=set(range(1,D+1))-E
    print('   W',W,'|W|',len(W),'|T|',len(T),'T',sorted(T))
    print('     T∩Res=∅?',T&set(idx)==set(),'T==t-W?',T==X,'t-W',sorted(X),'T⊆E?',T<=E)
    print('     supp⊆[t-D,D]=[13,55]?',all(13<=p<=55 for p in W),' W∩[0,12]',sorted(p for p in W if p<13))
