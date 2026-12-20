import json
for h in [26,28,30]:
    N=56 if h<30 else 60
    d=json.load(open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\commonbasis_h{h}_N{N}.json'))
    print('h',h,'FcapL',d.get('F_cap_L'))
    lw=d.get('loops_witness',{}); cw=d.get('coloops_witness',{})
    for r in d.get('F_cap_L',[])[:6]:
        print('  row',r,'loop H=',hex(int(lw[str(r)])),'coloop H=',hex(int(cw[str(r)])))
