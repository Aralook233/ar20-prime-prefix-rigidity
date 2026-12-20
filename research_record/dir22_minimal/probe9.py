exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
def nullity_vectors(S,a):
    n=len(S); bas=nullspace(rows_res(S,a),n); allmask=(1<<n)-1
    mn=None;mw=None
    for mask in range(1,1<<len(bas)):
        v=0
        for j in range(len(bas)):
            if mask>>j&1: v^=bas[j]
        if v in (0,allmask): continue
        wt=min(v.bit_count(),n-v.bit_count())
        if mn is None or wt<mn: mn=wt; mw=v if v.bit_count()<=n-v.bit_count() else v^allmask
    return len(bas)-1,mn,mw
for m,a in [(33,64),(34,893),(38,67),(38,802),(39,487),(39,802),(41,655)]:
    S=S_of_m(m); d,mn,w=nullity_vectors(S,a); n=len(S)
    W=[S[i] for i in range(n) if w>>i&1]
    print('m',m,'D',max(S),'n',n,'a',a,'dim_nonconst',d,'minwt',mn,'W',W)
