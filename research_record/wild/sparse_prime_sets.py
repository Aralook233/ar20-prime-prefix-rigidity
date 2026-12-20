from ar20lib import *
core=S_of_m(30); CS=set(core)
def targets(D):
    return [t for t in range(D+1,2*D+1) if isprime(2*t+3)]
def test(S):
    S=sorted(S); D=S[-1]; n=len(S); rows=rows_all(S); SS=set(S); bad=[]
    for t in targets(D):
        rb=[rows[k] for k in range(1,D+1) if t-k not in SS]
        if rank(rb)<n-1: bad.append(t)
    return bad
# cores plus one or two later prime points up to 600
P=[x for x in range(56,1000) if isprime(2*x+3)]
for x in P[:300]:
    bad=test(CS|{x})
    if bad: print('one FAIL add',x,'D',x,'bad',bad[:20],flush=True)
print('one done')
# cores plus pairs sampled/deterministically low x
for i,x in enumerate(P[:60]):
    for y in P[i+1:60]:
        bad=test(CS|{x,y})
        if bad: print('two FAIL',x,y,'bad',bad[:10],flush=True)
print('two done')
