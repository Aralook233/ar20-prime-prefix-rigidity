import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir12')
from core import *

a = a_seq(300)

# sanity: listed boundary orbits have W = 2h
for (h, H, G) in [(12,0x1fbf,0xdf6),(16,0x1b39b,0xaaaa),(18,0x7b26f,0x6fb0),
                  (22,0x405d01,0x2a9caa),(22,0x527f25,0x3988ce),(28,0x1169b2d1,0xaf9f3ea)]:
    print('boundary', h, hex(H), 'W=', W_of(h, H, a, Nmax=80))

# max W per even h (exhaustive little range)
for h in range(2, 31, 2):
    t0 = time.time()
    best = -1; arg = 0
    for H in all_H(h):
        w = W_of(h, H, a, Nmax=max(60, 2*h))
        if w is None:
            w = 10**6
        if w > best:
            best = w; arg = H
    print('h', h, 'maxW', best, 'argmax', hex(arg), 'time %.1f' % (time.time()-t0))
