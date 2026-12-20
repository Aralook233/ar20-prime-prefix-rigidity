exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
for m in [4,8]:
    Sbase=S_of_m(m-1); t=D_of_m(m)
    print('--- Rigid m=%d: P_{m-1} on base S_{m-1} with t=D_m'%(m,))
    describe('Rigid-failure m=%d, base S_%d, t=D_%d'%(m,m-1,m),Sbase,t)
