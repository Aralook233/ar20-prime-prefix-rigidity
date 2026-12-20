exec(open('explore1.py').read().split("print('a first 60'")[0])
badcnt=0; viol_eq=0; total=0
for h in range(2,19):
    N=2*h
    for mask in range(1<<(h//2)):
        H=pal(h,mask)
        es=kernel(H,h,N)
        if len(es)<=1: continue
        for G in es:
            if G==0 or G==H: continue
            t=(G&-G).bit_length()-1
            total+=1
            # compute E up to N and compare E == a
            a0=a0list(H,h,N)
            gf=[(G>>i)&1 for i in range(h+1)]
            ok=True; eq=True
            for n in range(N+1):
                e=0
                for j in range(0,min(n,h)+1): e^=a0[n-j]*gf[j]
                if e and a[n]==0: ok=False
                if e!=a[n]: eq=False
            if t>=1:
                badcnt+=1
                if eq: viol_eq+=1
                else:
                    # find first n where e!=a
                    for n in range(N+1):
                        e=0
                        for j in range(0,min(n,h)+1): e^=a0[n-j]*gf[j]
                        if e!=a[n]:
                            print('counter: h',h,'H',hex(H),'G',hex(G),'t',t,'first diff',n,'e',e,'a',a[n]); break
            else:
                pass
print('total extras',total,'val>=1 extras',badcnt,'with E==a through N:',viol_eq)
