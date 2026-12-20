import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

for M in [12, 15, 16]:
    bad=[]; mxratio=0; best=None
    for mask in range(1, 1<<(M+1), 2):  #
        S=[i for i in range(M+1) if (mask>>i)&1]
        if len(S)<2: continue
        D=S[-1]; rows=rows_of_S(S,D)
        if rank_rows(rows) < len(S)-1:
            ratio=D/len(S)
            if ratio>mxratio: mxratio=ratio; best=(tuple(S),rank_rows(rows),len(S)-1)
            bad.append(tuple(S))
    print('M',M,'num bad',len(bad),'max D/n',round(mxratio,3),'best',best,flush=True)
    # examples with large D
    ex=sorted(bad,key=lambda S:-(max(S)/len(S)))[:10]
    print(' top',ex)
