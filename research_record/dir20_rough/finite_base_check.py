import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, admissible_t, Fstar_set, QS, RQ, S_of_m

def t_adm_residue(a):
    # for a residue mod 1155 corresponding to an actual t>D>=5
    return all(a % q != RQ[q] for q in QS)
RES=[a for a in range(1155) if t_adm_residue(a)]

def Res(D,t):
    return [k for k in range(1,D+1) if any((k-(t-RQ[q]))%q==0 for q in QS)]

def near_rep(D,a):
    t=a
    if t<=D: t += ((D-a)//1155+1)*1155
    return t

if __name__=='__main__':
    print('admissible residue classes mod1155:',len(RES))
    for m in [30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,50]:
        S=S_of_m(m); D=S[-1]; n=len(S); rows=rows_all(S,D)
        Rfail=[a for a in RES if rank_sub(rows,Res(D,a))!=n-1]
        Nfail=[]
        for a in RES:
            t=near_rep(D,a)
            if t<=2*D and rank_sub(rows,Res(D,t))!=n-1: Nfail.append(a)
        print('m',m,'D',D,'n',n,'Rfail',Rfail[:10],'Nfail',Nfail[:10],flush=True)
    # S30 F* target for all admissible gaps g=1..D; t>2D has F*=all rows
    S=S_of_m(30); D=S[-1]; n=len(S); rows=rows_all(S,D)
    bad=[]; count=0
    for g in range(1,D+1):
        t=D+g
        if not admissible_t(t): continue
        count+=1
        if rank_sub(rows,Fstar_set(D,t,g))!=n-1: bad.append((g,t))
    print('S30 F* admissible gaps checked',count,'bad',bad)
    print('S30 all-rows rank',rank_sub(rows,list(range(1,D+1))),'target',n-1)
    # S42 N all gaps target count
    S=S_of_m(42); D=S[-1]; n=len(S); rows=rows_all(S,D)
    bad=[]; count=0
    for g in range(1,D+1):
        t=D+g
        if not admissible_t(t): continue
        count+=1
        if rank_sub(rows,Fstar_set(D,t,g))!=n-1: bad.append((g,t))
    print('S42 F* admissible gaps checked',count,'bad',bad)
