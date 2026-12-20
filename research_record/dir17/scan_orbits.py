# Orbit scan of root-order occurrence in A_m and H_m for all m <= MM.
# F_{2^t}* is represented by exp/log tables from a generator g.
# For each T | 2^t-1 with ord_T(2)=t, the primitive T-th roots alpha^k
# (k unit mod T) split into Frobenius orbits = irreducible factors of Phi_T.
# r[orbit] = A_m(alpha^k), updated by XOR of (alpha^k)^{n_m}, n_m=(q_m-3)/2.
# H-occurrence: r[orbit]==0 and r[partner(orbit)]==0 (partner = orbit of -k).
import sys, time, math
from collections import defaultdict
from sympy import primerange, divisors, n_order, factorint

TMAX = int(sys.argv[1]) if len(sys.argv)>1 else 12
MM   = int(sys.argv[2]) if len(sys.argv)>2 else 30000
OUT  = sys.argv[3] if len(sys.argv)>3 else r'F:\GoldBach\markel-lean\ar20_work\dir17\scan_orbits.out'

# primes: p_m is the m-th prime.  A_m uses odd primes <= p_m, i.e. first m-1 odd primes.
plist = list(primerange(2, 400000))
# find first index with enough primes
plist = plist[:MM]
assert len(plist)==MM
nlist = [(plist[m-1]-3)//2 for m in range(2, MM+1)]  # n for odd prime p_m, m=2..MM

def _pmulmod(a,b,f):
    # multiply a,b mod f (ints, low->high)
    df=f.bit_length()-1
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>df: a^=f
    return r

def _ppowmod(a,e,f):
    r=1
    while e:
        if e&1: r=_pmulmod(r,a,f)
        a=_pmulmod(a,a,f); e>>=1
    return r

def _pgcd(a,b):
    while b:
        db=b.bit_length()-1
        while a and a.bit_length()-1>=db: a^=b<<(a.bit_length()-1-db)
        a,b=b,a
    return a

def irreducible(t):
    # random monic irreducible degree-t polynomial over F2, as int bitset incl x^t
    import random
    while True:
        val=(1<<t)|(random.getrandbits(t-1)<<1)|1   # monic, nonzero constant
        if val.bit_length()-1!=t: continue
        # irreducible iff x^(2^t)=x mod f and gcd(x^(2^(t/q))-x,f)=1 for q|t
        if _ppowmod(2,1<<t,val)!=2: continue
        ok=True
        for q in factorint(t):
            if _pgcd(_ppowmod(2,1<<(t//q),val)^2,val)!=1: ok=False; break
        if ok: return val

def find_generator(t, mod):
    N=(1<<t)-1
    fs=list(factorint(N))
    import random
    def mul(a,b):
        r=0
        while b:
            if b&1: r^=a
            b>>=1; a<<=1
            if a>>t: a^=mod
        return r
    def pw(a,e):
        r=1
        while e:
            if e&1: r=mul(r,a)
            a=mul(a,a); e>>=1
        return r
    cands=list(range(2,1<<t)) if t<=6 else [random.randrange(2,1<<t) for _ in range(100)]
    for a in cands:
        if a==0: continue
        ok=True
        for q in fs:
            if pw(a,N//q)==1: ok=False; break
        if ok: return a
    raise RuntimeError('no generator')

def make_tables(t):
    mod=irreducible(t)
    g=find_generator(t,mod)
    N=(1<<t)-1
    exp=[0]*(N+1); log=[0]*(1<<t)
    cur=1
    for i in range(N):
        exp[i]=cur; log[cur]=i
        # multiply cur by g modulo mod
        a=cur; b=g; r=0
        while b:
            if b&1: r^=a
            b>>=1; a<<=1
            if a>>t: a^=mod
        cur=r
    exp[N]=1
    # verify cyclic
    assert len(set(exp[:N]))==N
    return exp,log,N,mod

def main():
    out=open(OUT,'w')
    t0=time.time()
    # per T metadata; orbits list per T
    Ts_by_t=defaultdict(list)
    for t in range(1,TMAX+1):
        N=(1<<t)-1
        if t==1: continue
        if N > 10**9: continue
        for T in divisors(N):
            if T>1 and int(n_order(2,int(T)))==t:
                Ts_by_t[t].append(int(T))
    print('candidate T count by t:',[(t,len(v)) for t,v in sorted(Ts_by_t.items())])
    # global orbit list: entries (T, rep_k, b, partner_global_or_None)
    orbits=[]   # dict-like arrays
    T_orbit_idx=defaultdict(list)
    for t in sorted(Ts_by_t):
        exp,log,N,mod=make_tables(t)
        for T in Ts_by_t[t]:
            e=N//T
            units=[k for k in range(1,T) if math.gcd(k,T)==1]
            seen=set()
            orb_reps=[]
            for k in units:
                if k in seen: continue
                orb=[]
                cur=k
                while cur not in seen:
                    seen.add(cur); orb.append(cur); cur=(cur*2)%T
                assert len(orb)==t,(T,k,len(orb))
                orb_reps.append(k)
            # map unit -> local orbit index
            unit2orb={}
            for i,k in enumerate(orb_reps):
                cur=k
                for _ in range(t):
                    unit2orb[cur]=i; cur=(cur*2)%T
            for i,k in enumerate(orb_reps):
                b=(e*k)%N
                partner_local=unit2orb[(-k)%T]
                orbits.append([T,t,k,b,partner_local,i,len(orb_reps)])
                T_orbit_idx[T].append(len(orbits)-1)
    print('total orbits',len(orbits),'time',round(time.time()-t0,1))
    # We need exp table per t at update time; store function get exp for each t.
    tabs={}
    for t in sorted(Ts_by_t):
        tabs[t]=make_tables(t)
    # arrays for r values
    r=[0]*len(orbits)
    # partner global index: partner_local + offset of T block
    off={}
    for T,idxs in T_orbit_idx.items():
        off[T]=idxs[0]
    partner=[off[o[0]]+o[4] for o in orbits]
    # for H occurrence, pair orbits: only consider pairs i<=partner[i] and selfrec
    pairs=[]
    for T,idxs in T_orbit_idx.items():
        done=set()
        for gi in idxs:
            if gi in done: continue
            gj=partner[gi]
            done.add(gi); done.add(gj)
            pairs.append((T,gi,gj))
    # group pairs by T
    pairs_by_T=defaultdict(list)
    for T,gi,gj in pairs: pairs_by_T[T].append((gi,gj))
    cntA=defaultdict(int); cntH=defaultdict(int)
    bitsH=defaultdict(int); bitsA=defaultdict(int)
    firstA={}; firstH={}
    # records of occurrences (list of (T,m)) can be large; store compact: count + first/last + runs
    lastA={}; lastH={}; runsA=defaultdict(int); runsH=defaultdict(int)
    # T=1 handled separately: X+1 | A iff m odd; H too
    for m in range(2, MM+1):
        n=nlist[m-2]
        # update all orbits
        for i,o in enumerate(orbits):
            T=o[0]; t=o[1]; b=o[3]
            exp=tabs[t][0]; N=tabs[t][2]
            r[i]^=exp[(b*(n%T))%N]   # n mod T enough
        # T=1
        m_odd = (m%2==1)
        if m_odd:
            cntA[1]+=1; cntH[1]+=1
            bitsA[1] |= (1<<m); bitsH[1] |= (1<<m)
            firstA.setdefault(1,m); firstH.setdefault(1,m)
            if lastA.get(1,None)!=m-1: runsA[1]+=1
            if lastH.get(1,None)!=m-1: runsH[1]+=1
            lastA[1]=m; lastH[1]=m
        for T,plist2 in pairs_by_T.items():
            oka=False; okh=False
            for gi,gj in plist2:
                if r[gi]==0 or r[gj]==0: oka=True
                if r[gi]==0 and r[gj]==0: okh=True
                # if gi==gj (selfreciprocal orbit) the two tests coincide
            if oka:
                cntA[T]+=1; bitsA[T] |= (1<<m)
                if firstA.get(T) is None: firstA[T]=m
                if lastA.get(T,None)!=m-1: runsA[T]+=1
                lastA[T]=m
            if okh:
                cntH[T]+=1; bitsH[T] |= (1<<m)
                if firstH.get(T) is None: firstH[T]=m
                if lastH.get(T,None)!=m-1: runsH[T]+=1
                lastH[T]=m
        if m%500==0:
            print('m',m,'t',round(time.time()-t0,1),flush=True)
    # write summary
    out.write('TMAX %d MM %d\n'%(TMAX,MM))
    out.write('T t norb selfrec_pairs cntA cntH firstA firstH lastA lastH runsA runsH\n')
    for T in sorted(T_orbit_idx, key=lambda x:(orbits[T_orbit_idx[x][0]][1],x)):
        norb=len(T_orbit_idx[T])
        # count selfrec orbits / pairs
        selfn=sum(1 for gi in T_orbit_idx[T] if partner[gi]==gi)
        out.write(f'{T} {orbits[T_orbit_idx[T][0]][1]} {norb} {selfn} {cntA.get(T,0)} {cntH.get(T,0)} {firstA.get(T)} {firstH.get(T)} {lastA.get(T)} {lastH.get(T)} {runsA.get(T,0)} {runsH.get(T,0)}\n')
    out.write(f'1 1 1 1 {cntA.get(1,0)} {cntH.get(1,0)} {firstA.get(1)} {firstH.get(1)} {lastA.get(1)} {lastH.get(1)} {runsA.get(1,0)} {runsH.get(1,0)}\n')
    out.close()
    import pickle
    meta={'TMAX':TMAX,'MM':MM,'t_of':{T:orbits[T_orbit_idx[T][0]][1] for T in T_orbit_idx},
          'norb':{T:len(T_orbit_idx[T]) for T in T_orbit_idx},
          'selfrec':{T:sum(1 for gi in T_orbit_idx[T] if partner[gi]==gi) for T in T_orbit_idx},
          'cntA':dict(cntA),'cntH':dict(cntH),'bitsA':dict(bitsA),'bitsH':dict(bitsH)}
    with open(OUT+'.pkl','wb') as f: pickle.dump(meta,f)
    print('done',round(time.time()-t0,1))

if __name__=='__main__':
    main()
