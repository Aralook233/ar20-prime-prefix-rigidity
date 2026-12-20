"""Quasi-reflection construction around c=2307 (the unique allowed-to-allowed residue axis)."""
import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, admissible_t

def sieve(N):
    s=bytearray(b'\x01')*(N+1); s[0:2]=b'\x00\x00'
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=b'\x00'*(((N-i*i)//i)+1)
    return s
SP=sieve(8000)
def isp(x): return x<len(SP) and bool(SP[x])
def allowed(x): return all(not (x>RQ[q] and x%q==RQ[q]) for q in QS)
def Res(D,a): return [k for k in range(1,D+1) if any((k-(a-RQ[q]))%q==0 for q in QS)]

def build(D,c=2307):
    base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
    S=set(base)
    for p in list(base):
        z=c-p
        if 0<=z<=D and allowed(z): S.add(z)
    S.add(D)  # D must be allowed and serves max
    return sorted(S),base

if __name__=='__main__':
    for D in [2309,2312,2320]:
        if not allowed(D): print('D disallowed',D); continue
        t0=time.time(); S,base=build(D)
        print('D',D,'allowed',allowed(D),'n',len(S),'base',len(base),'build',time.time()-t0,flush=True)
        Dmax=max(S); rows=rows_all(S,Dmax); print('rows done',time.time()-t0)
        bad=[]; minr=10**9
        for a in range(1155):
            if not all(a%q!=RQ[q] for q in QS): continue
            R=Res(Dmax,a); rr=rank_sub(rows,R)
            deficiency=len(S)-1-rr
            minr=min(minr,rr)
            if deficiency: bad.append((a,deficiency,rr))
        print('bad',bad[:30],'count',len(bad),'minrank',minr,'target',len(S)-1,'time',time.time()-t0,flush=True)
