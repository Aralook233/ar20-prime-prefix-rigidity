exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
def isp(n):
    if n<2:return False
    d=2
    while d*d<=n:
        if n%d==0:return False
        d+=1
    return True
tot=0
for D in range(56,201):
    if not allowed(D): continue
    rough=[r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
    base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
    if D in base: k=sum(1 for r in rough if r<D)
    else: k=sum(1 for r in rough if r<D)
    tot+=1<<k
    if D in (60,80,100,120,150,200): print('D',D,'roughcount',len([r for r in rough if r<D]),'sets',1<<k)
print('total',tot)
