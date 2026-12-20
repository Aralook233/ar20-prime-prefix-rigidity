import re
lines=open(r"F:\GoldBach\ar20_largecheck\main_out\progress.log").read().splitlines()
recs=[]
for l in lines:
    mm=re.match(r"chunk (\d+)-(\d+) done=.*maxh=(\d+) maxd=(\d+) fails=(\d+) cands=(\d+) rows=(\d+) maxrows=(\d+) chunksec=([\d.]+) wallsec=([\d.]+)",l)
    if mm: recs.append((int(mm.group(1)),int(mm.group(2)),int(mm.group(3)),int(mm.group(4)),int(mm.group(5)),int(mm.group(6)),int(mm.group(7)),int(mm.group(8)),float(mm.group(9)),float(mm.group(10))))
print("chunks",len(recs))
for lo,hi,label in [(9,17000,"9..17000"),(17001,30000,"17001..30000"),(30001,40000,"30001..40000"),(40001,50000,"40001..50000"),(50001,60000,"50001..60000"),(60001,70000,"60001..70000"),(70001,80000,"70001..80000"),(80001,90000,"80001..90000"),(90001,100000,"90001..100000"),(60001,100000,"60001..100000")]:
    sub=[r for r in recs if lo<=r[0]<=hi]
    print(label,"chunks",len(sub),"maxwall",max((r[9] for r in sub),default=0),"sumcand",sum(r[5] for r in sub),"sumrows",sum(r[6] for r in sub),"maxmaxh",max((r[2] for r in sub),default=0),"fails",sum(r[4] for r in sub))
