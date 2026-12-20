import sys
exec(open('explore1.py').read().split("print('a first 60'")[0])
pairs=[(12,0x1249,0x6ac),(12,0x1fbf,0xdf6),(12,0x1aeb,0xe4e),(12,0x19f3,0xa0),(16,0x1b39b,0xaaaa),(18,0x7b26f,0x6fb0),(18,0x4cd99,0x1dadc),(22,0x405d01,0x2a9caa),(22,0x527f25,0x3988ce),(28,0x1169b2d1,0xaf9f3ea)]
for h,H,G in pairs:
    t=(G&-G).bit_length()-1; U=G>>t
    # Euclid on H,U
    a_,b_=H,U
    print('='*60); print('h',h,'H',hex(H),'U',hex(U),'degU',deg(U))
    while b_:
        q,r=polydivmod(a_,b_)
        print('  div deg%d by deg%d -> q=%x (deg %d) r=%x deg %d'%(deg(a_),deg(b_),q,deg(q),r,deg(r) if r else -1))
        a_,b_=b_,r
