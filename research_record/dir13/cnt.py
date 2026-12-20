from collections import Counter
v=[tuple(map(int,l.split())) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir1\hvals_30000.txt')]
for cut in [10,12,14,16]:
    print(cut, sum(1 for m,h in v if h>=cut))
