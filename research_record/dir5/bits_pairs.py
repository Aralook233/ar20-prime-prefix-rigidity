pairs=[(12,0x1fbf,0xdf6),(12,0x1249,0x6ac),(12,0x1aeb,0xe4e),(12,0x19f3,0xa0),(16,0x1b39b,0xaaaa),(18,0x7b26f,0x6fb0),(18,0x4cd99,0x1dadc),(22,0x405d01,0x2a9caa),(22,0x527f25,0x3988ce),(28,0x1169b2d1,0xaf9f3ea)]
def bits(v,h): return [ (v>>i)&1 for i in range(h+1)]
for h,H,G in pairs:
    t=(G&-G).bit_length()-1; k=h-2*t
    print('='*70); print('h',h,'H',hex(H),'G',hex(G),'t',t,'k',k)
    print(' Hhalf', ''.join(map(str,bits(H,h)[:h//2+1])))
    print(' Ghalf', ''.join(map(str,bits(G,h)[:h//2+1])))
    print(' xor  ', ''.join(map(str,[a^b for a,b in zip(bits(H,h),bits(G,h))][:h//2+1])))
    U=G>>t
    print(' U    ', ''.join(map(str,bits(U,k))))
