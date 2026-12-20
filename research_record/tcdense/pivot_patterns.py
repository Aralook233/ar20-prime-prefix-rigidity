"""Record which B rows are dependent when processed in increasing k,
for admissible t, and look for a pattern in the skipped k."""
import sys
from collections import Counter
import dense_scan as d
M=1155

def analyze(t):
    S=d.A_t(t); n=len(S); D=S[-1]; Sset=set(S)
    B=[k for k in range(1,D+1) if t-k not in Sset]
    piv={}; rank=0; skipped=[]; accepted=[]
    for k in B:
        r=0
        for i,p in enumerate(S):
            if ((p+k in Sset) ^ (p-k in Sset)): r ^= 1<<i
        rr=r
        while rr:
            p=rr.bit_length()-1
            if p in piv: rr^=piv[p]
            else:
                piv[p]=rr; rank+=1; accepted.append(k); break
        if rr==0: skipped.append(k)
    print('t',t,'n',n,'B',len(B),'rank',rank,'accepted',len(accepted),'skipped',len(skipped))
    print(' skipped first 100:',skipped[:100])
    print(' skipped mod M counter:',Counter(k%M for k in skipped).most_common(15))
    print(' accepted mod M counter:',Counter(k%M for k in accepted).most_common(15))
    return accepted,skipped

if __name__=='__main__':
    for t in [int(x) for x in sys.argv[1:]]:
        analyze(t)
