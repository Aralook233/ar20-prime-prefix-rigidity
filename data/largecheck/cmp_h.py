h={}
for line in open(r'F:\GoldBach\markel-lean\ar20_work\dir1\hvals_30000.txt'):
    a=line.split(); h[int(a[0])]=int(a[1])
bad=0; n=0
for line in open(r'F:\GoldBach\ar20_largecheck\bench_out\chunk_17001_17100.txt'):
    a=line.split(); m=int(a[0]); hh=int(a[1]); n+=1
    if h.get(m)!=hh: bad+=1; print('mismatch',m,hh,h.get(m))
print('compared',n,'mismatches',bad)
