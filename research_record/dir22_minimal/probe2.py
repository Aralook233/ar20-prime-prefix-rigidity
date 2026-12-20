exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])

S=S_of_m(30); n=len(S); a=68; D=max(S)
rows=rows_res(S,a); basis=nullspace(rows,n)
# choose minimal weight nonconstant
w=min([b for b in basis if b != (1<<n)-1], key=lambda b: b.bit_count())
print('w',w.bit_count(),[S[i] for i in range(n) if w>>i&1])
W=[S[i] for i in range(n) if w>>i&1]
Dset=set(S)
T=[k for k in range(1,D+1) if sum(w>>i&1 for i,p in enumerate(S) if (((p-k in Dset)^(p+k in Dset))))%2==1]
print('T',T,'len',len(T))
for q in QS:
    print('q',q,'T residues',sorted(set(k%q for k in T)),'missing',sorted(set(range(1,q))-set(k%q for k in T)))
Res=[k for k in range(1,200) if any(k%q==(a-RQ[q])%q for q in QS)]
print('small Res',Res[:30])
WRes=sorted(set(p+k for p in W for k in Res if p+k<=130))
print('W+Res <=130:',WRes[:80])
cands=[x for x in range(56,63) if allowed(x)]
print('allowed in (55,62]',cands)
for x in cands:
    print('x',x,'in W+Res?',x in WRes)
    S2=S+[x]; D2=max(S2); rows2=rows_res(S2,a)
    rr,piv=rref(rows2,len(S2))
    print('  S2 n',len(S2),'rank',len(rr),'nullity',len(S2)-len(rr))
