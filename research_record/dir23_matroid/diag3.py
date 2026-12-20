import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir15")
from gf2 import prime_list, S_of_m, rank_rows
PR=prime_list(1000000)
def rows_for(S):
    D=max(S); pos=set(S); out=[]
    for k in range(1,D+1):
        r=0
        for i,p in enumerate(S):
            v=((p-k) in pos)^((p+k) in pos)
            if v: r|=1<<i
        out.append(r)
    return out
for m in [9,12,20,30,31,40,60]:
    S=S_of_m(m); D=max(S); rows=rows_for(S); n=len(S)
    pref=[]; cur=[]
    for i,r in enumerate(rows):
        cur.append(r); pref.append(rank_rows(cur))
    # increments positions
    inc=[i+1 for i in range(len(pref)) if i==0 or pref[i]>pref[i-1]]
    print("m",m,"n-1",n-1,"D",D,"prefix rank increments at k:",inc)
    print("   sizes of gaps between increments:",[inc[i+1]-inc[i] for i in range(len(inc)-1)])
