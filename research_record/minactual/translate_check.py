QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]
def res_allowed(r):
    return all(not (r%q==RQ[q] and r>RQ[q]) for q in QS)
# for large numbers the residue forbidden criterion is r%q==RQ[q]
def forbid(r): return any(r%q==RQ[q] for q in QS)
good=[]
for h in range(1155):
    if all(not forbid(h+q) for q in S30): good.append(h)
print('h residues mod1155 with S30+h all allowed:',good[:20],'count',len(good))
# without S30, just S_30? same. Use smaller S30 maybe all contain 0,1,2,4,5,7,8
# Check h where even {0,1,2,4,5,7,8}+h all Allowed
for base in [S30[:5],S30[:8],S30[:12]]:
    gg=[h for h in range(1155) if all(not forbid(h+q) for q in base)]
    print('base size',len(base),'good h count',len(gg),gg[:20])
