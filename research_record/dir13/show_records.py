from collections import defaultdict
rows=[eval(l) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt')]
for l in rows:
    m,h,ss=l
    for t,e,T,sr,tr,s in ss:
        if T in (2049,513,171,63,73,93): print('T',T,'m',m,'h',h,'deg',t,'mult',e,'selfrec',sr,'s',s)
