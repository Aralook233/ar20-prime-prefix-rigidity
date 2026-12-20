exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
def isp(n):
    if n<2:return False
    d=2
    while d*d<=n:
        if n%d==0:return False
        d+=1
    return True
for D in [200,220,230,240,250,260,280,300,350,400]:
    rough=[r for r in range(D) if allowed(r) and not isp(2*r+3)]
    print(D,len(rough), 'log2sets',len(rough))
