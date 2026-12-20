exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
def failing(S,lo,hi):
    out=[]
    for t in range(lo+1,hi+1):
        if not allowed(t): continue
        rows=rows_res(S,t); rr,piv=rref(rows,len(S))
        d=len(S)-len(rr)
        if d>1: out.append((t,d))
    return out
S=S_of_m(30); print('S30 failing t in 56..110:',failing(S,55,110))
S31=S+[62]; print('S31 failing t in 63..124:',failing(S31,62,124))
# also all residue classes a in 0..1154 failing for S30: filter those with admissible representative in (55,110]
ff=[(a,d) for a,d in [(a,len(S)-len(rref(rows_res(S,a),len(S))[0])) for a in range(1155) if not any(a%q==RQ[q] for q in QS)] if d>1]
print('S30 all failing classes count',len(ff),'among interval',[x for x in ff if 56<=x[0]<=110])
