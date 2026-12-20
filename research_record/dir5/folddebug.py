def pmul(a,b):
    r=0
    while b:
        lb=b&-b; i=lb.bit_length()-1; r^=a<<i; b^=lb
    return r
def fold_debug(H,h):
    m=h//2; rem=H; p=0
    print('H bits',bin(H))
    for j in range(m,-1,-1):
        cur=1
        for _ in range(j): cur=pmul(cur,5)
        term=cur<<(m-j)
        d=m+j
        print(' j',j,'degterm',term.bit_length()-1,'coef at d',(rem>>d)&1)
        if (rem>>d)&1:
            p|=1<<j; rem^=term
    print('rem',hex(rem),'p',hex(p))
fold_debug(0xdf6,12)
fold_debug(0x162,6)  # test H=1+x^2? 
