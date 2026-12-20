QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def allowed(x): return all(not(RQ[q]<x and x%q==RQ[q]) for q in QS)
G=[h for h in range(0,20001) if all(allowed(h+q) for q in [0,1,2,4,5])]
print('h in 0..20000 with h+{0,1,2,4,5} all Allowed:',G[:30],len(G))
# Check which subsets of {0,1,2,4,5} can be translated into Allowed residues: minimal size forcing no h
import itertools
for k in range(1,6):
    for sub in itertools.combinations([0,1,2,4,5],k):
        gg=[h for h in range(1155) if all(not any((h+q)%p==RQ[p] for p in QS) for q in sub)]
        if not gg:
            print('minimal obstructing subset',sub); break
    else: continue
    break
