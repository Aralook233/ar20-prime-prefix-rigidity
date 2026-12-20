import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from stats1 import analyze
for h in [20,22,24,26,28]:
    r,_=analyze(h,56,verbose=False)
    print('h',h,'N56 Wmax',r['wmax'],'argmax',hex(r['argmax']),'distinct greedy row sets',r['n_distinct_greedy_rows'],'distinct col seqs',r['n_distinct_greedy_cols'],'coloopH',sum(v for k,v in r['coloop_hist'].items() if int(k)>0),'Wvals',len([k for k in r['wh'] if k!='None']),flush=True)
