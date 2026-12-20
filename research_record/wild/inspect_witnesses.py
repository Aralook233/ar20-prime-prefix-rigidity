from ar20lib import *
import itertools

def defect(S,w,t=None):
    D=S[-1]; rows=rows_all(S); out=[]
    for k in range(1,D+1):
        if (rows[k]&w).bit_count()&1: out.append(k)
    return out

for m in range(9,30):
    S,D,t,rows,B,rb=pdata(m)
    n=len(S); ns=nullspace_basis(rb,n)
    # normalize w(0)=0 by adding constant if needed; constant vector all bits
    allmask=(1<<n)-1
    norm=[]
    for v in ns:
        if v&1: v^=allmask
        if v: norm.append(v)
    if not norm:
        print('m',m,'P true'); continue
    # canonical minimal weight nonzero
    v=min(norm,key=int.bit_count)
    W=[S[i] for i in range(n) if (v>>i)&1]
    T=defect(S,v)
    E=set(t-x for x in S if x<=D)
    # dual support intersection involution
    ts=set(t-x for x in W)
    print('m',m,'dim',len(ns),'normdim',len(norm),'minwt',len(W),'W',W)
    print('   T',T,'Esize',len(E),'TsubsetE?',set(T)<=E,'inter W,t-W',sorted(set(W)&ts),'Wsize',len(W),'tWsize',len(ts),'union',len(set(W)|ts))
    # whether W disjoint complement in S
    comp=[x for x in S if x not in set(W)]
    print('   W subset t-W?',ts<=set(W),'t-W subset W?',set(W)<=ts,'complement==t-W?',set(comp)==ts)
