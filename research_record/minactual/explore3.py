exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\explore2.py',encoding='utf-8').read().split('def analyze')[0])
for m in range(2,31):
    S=S_of_m(m); D=S[-1] if S else 0; n=len(S); t=(PR[m]-3)//2
    rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]
    rb=rank([rows[k] for k in B]); rall=rank(rows[1:]) if D>0 else 0
    print('m',m,'S',S,'D',D,'n',n,'t',t,'rP',rb,'n-1',n-1,'P',rb==n-1,'rall',rall,'Rigid',rall==n-1)
