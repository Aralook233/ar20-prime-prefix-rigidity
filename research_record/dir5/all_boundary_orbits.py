import re,sys
exec(open('explore1.py').read().split("print('a first 60'")[0])
# parse all boundary H per h from bscan log
H_by_h={}; h=None
for line in open('bscan_52.log'):
    m=re.match(r'h=(\d+) boundaryBadH',line)
    if m: h=int(m.group(1)); continue
    m=re.match(r'\s+H=([0-9a-f]+)',line)
    if m: H_by_h.setdefault(h,[]).append(int(m.group(1),16))
print({k:len(v) for k,v in H_by_h.items() if v})
allorb={}
for h in sorted(H_by_h):
    if h>30: continue
    orbits=[]
    for H in H_by_h[h]:
        es=kernel(H,h,2*h-1)
        # es is a basis of the full kernel (including H)
        hv=0
        for i in range(h//2+1):
            if (H>>i)&1: hv|=1<<i
        # enumerate all linear combinations of es
        n=len(es)
        for mask in range(1,1<<n):
            z=0
            for i in range(n):
                if (mask>>i)&1: z^=es[i]
            if z==0 or z==H: continue
            # canonical: choose val>=1 rep
            G=z
            if G&1: G^=H
            if G==0: continue
            # avoid duplicates: use set
            orbits.append(G)
    orbits=sorted(set(orbits))
    prim=[]
    for G in orbits:
        if polygcd(H0:=0,G) if False else False: pass
    prim=[]
    Hlist=[]
    for H in H_by_h[h]:
        for G in orbits:
            # only consider G supported symmetric; need check G belongs kernel for this H: recompute membership cheaply
            pass
    # do per H
    out=[]
    for H in H_by_h[h]:
        es=kernel(H,h,2*h-1); hv=0
        for i in range(h//2+1):
            if (H>>i)&1: hv|=1<<i
        seen=set()
        n=len(es)
        for mask in range(1,1<<n):
            z=0
            for i in range(n):
                if (mask>>i)&1: z^=es[i]
            if z==0 or z==H: continue
            G=z
            if G&1: G^=H
            if G==0 or G in seen: continue
            seen.add(G)
            if polygcd(H,G)==1:
                t=(G&-G).bit_length()-1
                F=viol(H,G,h,4*h+40)
                out.append((H,G,t,F))
    allorb[h]=out
    from collections import Counter
    c=Counter((t,F) for _,_,t,F in out)
    print('h=%d: #H=%d #primitive orbits(t>=1)=%d'%(h,len(H_by_h[h]),len(out)),' (t,F) counts:',dict(sorted(c.items())))
    for H,G,t,F in out[:12]:
        print('   H=%x G=%x t=%d k=%d F=%d'%(H,G,t,h-2*t,F))
import pickle
pickle.dump(allorb,open('prim_boundary_orbits.pkl','wb'))
