exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
S=S_of_m(30); n=len(S)
def Res(a,lim=200): return [k for k in range(1,lim+1) if any(k%q==(a-RQ[q])%q for q in QS)]
allmask=(1<<n)-1
bad=[]; covered=True
for aa in range(1155):
    if any(aa%q==RQ[q] for q in QS): continue
    rows=rows_res(S,aa); bas=nullspace(rows,n)
    d=n-(n-len(bas))
    if d>1:
        # check all nonzero nonconstant vectors in kernel (may be large); test basis and basis+1
        for b in bas:
            if b in (0,allmask): continue
            W=[S[i] for i in range(n) if b>>i&1]
            R=set(Res(aa))
            if 62 not in set(p+k for p in W for k in R):
                covered=False; bad.append((aa,b.bit_count()))
        # also full subspace vectors if dim small
        if d<=5:
            for mask in range(1,1<<d):
                v=0
                for j in range(d):
                    if mask>>j&1: v^=bas[j]
                if v in (0,allmask): continue
                W=[S[i] for i in range(n) if v>>i&1]
                if 62 not in set(p+k for p in W for k in set(Res(aa))):
                    covered=False; bad.append((aa,'sub',v.bit_count()))
print('closure at x=62 for all nonzero kernel vectors of all failing classes:',covered,'bad',bad[:10])
# check S31 N pass classes
S2=S+[62]
bad2=[]
for aa in range(1155):
    if any(aa%q==RQ[q] for q in QS): continue
    rows=rows_res(S2,aa); rr,piv=rref(rows,len(S2))
    if len(S2)-len(rr)>1: bad2.append((aa,len(S2)-len(rr)))
print('S31 failing classes',bad2[:20],len(bad2))
