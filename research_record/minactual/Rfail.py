exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def rows_res(S,a):
    D=max(S); return [k for k in range(1,D+1) if any(k%q==(a-RQ[q])%q for q in QS)]
for m in range(30,43):
    S=S_of_m(m); D=S[-1]; rows=rows_all(S,D); bad=[]
    for a in range(1155):
        if any(a%q==RQ[q] for q in QS): continue
        idx=[k for k in range(1,D+1) if any(k%q==(a-RQ[q])%q for q in QS)]
        if rank([rows[k] for k in idx])!=len(S)-1: bad.append((a,len(S)-1-rank([rows[k] for k in idx])))
    print('m',m,'D',D,'Rbad',bad[:10], 'count',len(bad))
