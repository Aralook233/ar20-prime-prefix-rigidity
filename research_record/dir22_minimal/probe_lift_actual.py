exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
def rank(rows):
    piv={}
    for x in rows:
        while x:
            b=x.bit_length()-1
            if b in piv:x^=piv[b]
            else:piv[b]=x;break
    return len(piv)
def allnull(rows,n):
    return nullspace(rows,n)
def Res_set(a,D):
    return set(k for k in range(1,D+1) if any(k%q==(a-RQ[q])%q for q in QS))
checked=0; pred_correct=0; details=[]
for m in range(30,58):
    S=S_of_m(m); n=len(S); D=max(S); Snext=S_of_m(m+1); x=max(Snext)
    assert set(Snext)-set(S)=={x}, (m,Snext,S)
    for a in range(1155):
        if any(a%q==RQ[q] for q in QS): continue
        bas=allnull(rows_res(S,a),n)
        if len(bas)<=1: continue
        # all nonconstant kernel vectors (up to complement)
        allmask=(1<<n)-1; seen=set()
        for mask in range(1,1<<len(bas)):
            v=0
            for j in range(len(bas)):
                if mask>>j&1:v^=bas[j]
            if v in (0,allmask): continue
            w=min(v,v^allmask,key=lambda z:z.bit_count()); seen.add(w)
        for w in seen:
            W=[S[i] for i in range(n) if w>>i&1]; Rs=Res_set(a,D+100)
            liftgood = not any((p+k) in set([x]) for p in W for k in Rs)  # x not in W+Res
            # actually check x>=p+k equality
            liftgood = x not in set(p+k for p in W for k in Rs)
            # actual: w extended by zero is in kernel at Snext?
            w2=w; rows2=rows_res(Snext,a)
            actual = all((w2 & r).bit_count()%2==0 for r in rows2)
            checked+=1
            if liftgood==actual: pred_correct+=1
            else: details.append((m,x,a,w.bit_count(),liftgood,actual))
print('checked witness/class pairs',checked,'predictions correct',pred_correct,'mismatches',details[:10])

