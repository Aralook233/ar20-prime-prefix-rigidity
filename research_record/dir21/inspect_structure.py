import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from sym_construction import build, allowed, isp
from lib19 import QS, RQ
D=2309; c=2307
S,base=build(D); Sset=set(S); Bset=set(base)
print('S size',len(S),'base',len(base),'D in base',D in Bset)
print('base > c',[x for x in base if x>c])
R=lambda p:c-p
notmirror=[p for p in S if (R(p) not in Sset)]
print('S not R-closed count',len(notmirror),'vals',notmirror)
notinS_image=[p for p in S if p>c]
print('p>c',notinS_image)
# S vs reflected S
RS={c-p for p in S}
print('S\\RS',sorted(Sset-RS)[:100],'count',len(Sset-RS))
print('RS\\S',sorted(RS-Sset)[:100],'count',len(RS-Sset))
# misses of c-rq etc
print('c-rq',[(q,RQ[q],c-RQ[q],allowed(c-RQ[q]), (c-RQ[q]) in Sset, (c-RQ[q]) in Bset) for q in QS])
# range of S and allowed check
print('minmax',min(S),max(S),'nonallowed',[x for x in S if not allowed(x)][:5])
print('D allowed',allowed(D),'2308 allowed',allowed(2308),'2308 base',2308 in Bset, '2309 base',2309 in Bset)
