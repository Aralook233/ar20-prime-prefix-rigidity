import glob, os, collections, json, sys

def load_chunks(pattern):
    rows={}
    for fn in glob.glob(pattern):
        for line in open(fn):
            a=line.split()
            if len(a)!=5: raise Exception('bad line '+line)
            m=int(a[0]); h=int(a[1]); d=int(a[2]); rank=int(a[3]); st=a[4]
            if m in rows: raise Exception('duplicate m '+str(m))
            rows[m]=(h,d,rank,st)
    return rows

main=load_chunks(r'F:\GoldBach\ar20_largecheck\main_out\chunk_*.txt')
print('main range count',len(main),min(main),max(main))
status=collections.Counter(v[3] for v in main.values())
print('status',status)
hs=collections.Counter(v[0] for v in main.values())
print('hist',sorted(hs.items()))
print('max h',max((v[0],m) for m,v in main.items()))
print('top h entries',sorted(((v[0],m) for m,v in main.items()),reverse=True)[:20])
print('sum candidates 2^d',sum(1<<v[1] for v in main.values()))
print('max d',max(v[1] for v in main.values()))
# overlap check with hvals
hv={}
for line in open(r'F:\GoldBach\markel-lean\ar20_work\dir1\hvals_30000.txt'):
    a=line.split(); hv[int(a[0])]=int(a[1])
mis=[(m,main[m][0],hv.get(m)) for m in main if hv.get(m)!=main[m][0]]
print('hvals mismatches',len(mis),mis[:5])
# all OK requires rank == d-1
bad=[(m,v) for m,v in main.items() if not (v[3]=='OK' and v[2]==v[1]-1)]
print('not rank-optimal OK',len(bad),bad[:5])
# counts h≥ thresholds
for T in (12,16,18,20,22,24,26,28):
    print('h>=',T,sum(1 for v in main.values() if v[0]>=T))
