from collections import Counter
base=r'F:\GoldBach\markel-lean\ar20_work\dir1'
for fn in ['hvals_1000.txt','hvals_17000.txt','hvals_30000.txt']:
    v=[tuple(map(int,l.split())) for l in open(base+'\\'+fn)]
    hs=Counter(h for m,h in v)
    print(fn, 'n',len(v),'mrange',v[0][0],v[-1][0],'maxh',max(hs),'count>=14',sum(c for h,c in hs.items() if h>=14),'>=19',sum(c for h,c in hs.items() if h>=19))
    print(' hist>=18', sorted((h,c) for h,c in hs.items() if h>=18))
