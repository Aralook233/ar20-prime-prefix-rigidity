import re
from collections import Counter
rows=[]
for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir1\high_factorizations.txt'):
    m=int(l.split()[0]); h=int(re.search(r'h=(\d+)',l).group(1)); rows.append((m,h))
print('count',len(rows),'max h',max(h for m,h in rows),'h hist',sorted(Counter(h for m,h in rows).items()))
print('m range',min(m for m,h in rows),max(m for m,h in rows))
print([ (m,h) for m,h in rows if h>=19])
