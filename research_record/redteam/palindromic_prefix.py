from comb_explore import sieve
N=2000000
bs=sieve(N+10)
pr=[p for p in range(3,N+1,2) if bs[p]]
print('primes',len(pr))
cand=[]
for P in pr:
    N2=P+3
    ok=True
    for q in pr:
        if q>=P: break
        if not bs[N2-q]:
            ok=False; break
    if ok: cand.append(P)
print('palindromic initial segments P=',cand[:50],len(cand))
