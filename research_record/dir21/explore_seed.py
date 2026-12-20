"""Extend the S30 bad w by zero and inspect correlation against residue rows."""
import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, admissible_t

def primes_upto(N):
    s=bytearray(b'\x01')*(N+1); s[0:2]=b'\x00\x00'
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=b'\x00'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]

def S_m(m,pr): return [(pr[i]-3)//2 for i in range(1,m)]
def Res(D,a): return [k for k in range(1,D+1) if any((k-(a-RQ[q]))%q==0 for q in QS)]

pr=primes_upto(6000)
S30=S_m(30,pr); D0=max(S30)
print('S30',S30,'D0',D0)
# w support from report
W=[0,8,10,14,19,20,25,29,38,43,47,49,50,53]
for m in [30,31,35,45,60,90,150,250,345,360]:
    S=S_m(m,pr); D=max(S)
    ind={p:i for i,p in enumerate(S)}
    w=0
    for p in W:
        if p in ind: w ^= 1<<ind[p]
        else: print('missing seed',p,'at m',m)
    rows=rows_all(S,D)
    bad=[]
    for a in range(1155):
        if not all(a%q!=RQ[q] for q in QS): continue
        R=Res(D,a)
        viol=sum((rows[k]&w).bit_count()&1 for k in R)
        if viol==0: bad.append(a)
    print('m',m,'D',D,'n',len(S),'|T_w|',sum((rows[k]&w).bit_count()&1 for k in range(1,D+1)),'bad',bad[:10],len(bad),flush=True)
