import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def rigid(S):
    D=S[-1]; rows=rows_of_S(S,D)
    return rank_rows(rows)==len(S)-1

t_start=time.time()
M=22
allowed=[0]+[i for i in range(1,M+1) if i%3!=0]
# find rigid S and t>max(S) with t%3!=0 such that S+[t] nonrigid
fails=[]
cnt=0
for mask in range(1<<len(allowed)):
    if not (mask&1): continue
    S=[allowed[i] for i in range(len(allowed)) if (mask>>i)&1]
    if len(S)<3 or len(S)>12: continue
    if not rigid(S): continue
    cnt+=1
    D=S[-1]
    for t in allowed:
        if t<=D or t>D+15: continue
        # also require t such that adding t would be plausible prime-exponent-wise: t not mult3 already
        if not rigid(S+[t]):
            fails.append((tuple(S),t)); break
print('M',M,'rigid tested',cnt,'rigid->nonrigid extension count',len(fails))
for x in fails[:30]: print(x)
print('elapsed',time.time()-t_start)
