exec(open('explore1.py').read().split("print('a first 60'")[0])
def ispal(v):
    if v==0: return True
    d=deg(v); return all(((v>>i)&1)==((v>>(d-i))&1) for i in range(d+1))
pairs=[(12,0x1249,0x6ac),(12,0x1fbf,0xdf6),(12,0x1aeb,0xe4e),(12,0x19f3,0xa0),(16,0x1b39b,0xaaaa),(18,0x7b26f,0x6fb0),(18,0x4cd99,0x1dadc),(22,0x405d01,0x2a9caa),(22,0x527f25,0x3988ce),(28,0x1169b2d1,0xaf9f3ea)]
for h,H,G in pairs:
    t=(G&-G).bit_length()-1; U=G>>t
    print('='*70); print('h',h,'H',hex(H),'U',hex(U))
    a_,b_=H,U; idx=0
    while b_:
        q,r=polydivmod(a_,b_)
        if r==0: break
        s=(r&-r).bit_length()-1; P=r>>s
        print('  r[%d] deg%d val%d P=%x degP=%d pal=%s'%(idx,deg(r),s,P,deg(P),ispal(P)))
        a_,b_=b_,r; idx+=1
