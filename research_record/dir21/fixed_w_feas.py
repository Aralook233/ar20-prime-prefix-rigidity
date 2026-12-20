"""For a fixed w determine whether optional rough choices can make a residue-row kernel."""
import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import QS, RQ

def sieve_upto(N):
    s=bytearray(b'\x01')*(N+1); s[0:2]=b'\x00\x00'
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=b'\x00'*(((N-i*i)//i)+1)
    return s

VS=sieve_upto(6000)
def isprime(x): return x<len(VS) and bool(VS[x])
def allowed(x): return all(not (x>RQ[q] and x%q==RQ[q]) for q in QS)
def rank_mod(rows,ncols):
    bas={}
    for r in rows:
        rhs=0
        if r<0: r=~r; rhs=1
        while r:
            p=r.bit_length()-1
            if p in bas:
                r^=bas[p]
            else:
                bas[p]=r; break
        if not r and rhs: return False
    return True

def feasible(D,w,verbose=False):
    pos={p:i for i,p in enumerate(w)} # w dict pos->1
    base=[r for r in range(D+1) if allowed(r) and isprime(2*r+3)]
    base_set=set(base)
    opt=[r for r in range(D+1) if allowed(r) and r not in base_set]
    for p in w:
        if p not in base_set: raise ValueError(('w on optional unsupported',p))
    vix={s:i for i,s in enumerate(opt)}
    # a_s=1 for base, and for optional variable x_s; D option fixed later externally
    bad=[]
    for a in range(1155):
        if not all(a%q!=RQ[q] for q in QS): continue
        rows=[]; incons=False
        for k in range(1,D+1):
            if not any((k-(a-RQ[q]))%q==0 for q in QS): continue
            mask=0; rhs=0
            # sum over p in w: a_{p-k}+a_{p+k}
            for p in w:
                for s in (p-k,p+k):
                    if s<0 or s>D: continue
                    if s in vix:
                        mask ^= 1<<vix[s]
                    else:
                        # mandatory or nonallowed/nonmember -> only base contributes
                        if s in base_set: rhs ^= 1
                        # optional candidates include all allowed nonprime; s is allowed if base candidate? if disallowed a_s=0
            if mask==0 and rhs:
                incons=True; break
            if mask: rows.append(mask | (rhs<<len(opt)))
        if incons:
            continue
        # solve augmented inconsistent check
        bas={}
        ok=True
        for row in rows:
            rhs=(row>>len(opt))&1; m=row & ((1<<len(opt))-1)
            while m:
                p=m.bit_length()-1
                if p in bas:
                    mm,rr=bas[p]; m^=mm; rhs^=rr
                else:
                    bas[p]=(m,rhs); break
            if not m and rhs: ok=False; break
        if ok:
            bad.append((a,len(rows)))
    if verbose: print('D',D,'|base|',len(base),'|opt|',len(opt),'bad count',len(bad),'first',bad[:10])
    return len(opt),len(base),bad

if __name__=='__main__':
    W=[0,8,10,14,19,20,25,29,38,43,47,49,50,53]
    for D in [1155,1161,1165,1210]:
        print('test',D,'allowed',allowed(D),'prime',isprime(2*D+3),flush=True)
        feasible(D,W,True)
