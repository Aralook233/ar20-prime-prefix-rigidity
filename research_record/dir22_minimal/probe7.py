exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
S=S_of_m(30); a=68; n=len(S); D=55; rows=rows_res(S,a); basis=nullspace(rows,n); allmask=(1<<n)-1
w=min([b for b in basis if b not in (0,allmask)],key=lambda b:b.bit_count())
W={S[i] for i in range(n) if w>>i&1}; C=set(S)-W
Res={k for k in range(1,D+1) if any(k%q==(a-RQ[q])%q for q in QS)}
print('Res',sorted(Res))
cut={}
for k in range(1,D+1):
    cp=sum(1 for x in W for y in C if abs(x-y)==k)*2  # unordered pairs double count? W-C pairs abs diff
    cp=sum(1 for x in W for y in C if abs(x-y)==k)
    cut[k]=cp
print('k:cutcounts')
for k in range(1,D+1): print(k,cut[k],'T' if cut[k]%2 else '', 'Res' if k in Res else '')
print('singleton T_e_p hits Res:')
for p in sorted(W):
    hp=[]
    for k in sorted(Res):
        val=((p-k in set(S)) ^ (p+k in set(S)))
        if val: hp.append(k)
    print(p,hp[:15],len(hp))
print('pairs within W: distances that are in Res and cut parity? all cut even on Res by solution')
