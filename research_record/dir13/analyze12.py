from collections import Counter
rows=[eval(l) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt')]
allf={}; occ=0
for m,h,ss in rows:
    for t,e,T,sr,tr,s in ss:
        occ+=1; allf.setdefault((t,T,sr,tr,s),set()).add(m)
print('rows',len(rows),'occ',occ,'distinct factor types',len(allf))
print('degrees',sorted(Counter(t for t,T,sr,tr,s in allf)))
print('T by deg:')
for t in sorted(set(t for t,T,sr,tr,s in allf)):
    print(' ',t, sorted(Counter(T for tt,T,sr,tr,s in allf if tt==t).items()))
print('ALL orders',sorted(Counter(T for t,T,sr,tr,s in allf)))
print('T=2^t-1 count',sum(1 for t,T,sr,tr,s in allf if T==(1<<t)-1),'/',len(allf))
# selfrec classification by degree: all selfrec should T|2^(t/2)+1
bad=[(t,T,sr) for t,T,sr,tr,s in allf if sr and T!=1 and not ((1<<(t//2))+1)%T==0]
print('selfrec T|2^(t/2)+1 violations',bad[:5],len(bad))
bad2=[(t,T,sr) for t,T,sr,tr,s in allf if (not sr) and ((1<<t)-1)%T]
print('nonselfrec T|2^t-1 violations',bad2[:5],len(bad2))
print('trace counts',Counter(tr for t,T,sr,tr,s in allf))
# multiplicity distribution
mult=Counter(e for m,h,ss in rows for t,e,T,sr,tr,s in ss)
print('multiplicities',sorted(mult.items()))
# max degree
print('max factor degree',max(t for t,T,sr,tr,s in allf), 'max T',max(T for t,T,sr,tr,s in allf))
# high degree factors detail
for t,T,sr,tr,s in sorted(allf,key=lambda z:(-z[0],z[1])):
    if t>=16: print('deg',t,'T',T,'selfrec',sr,'trace',tr,s[:60])
