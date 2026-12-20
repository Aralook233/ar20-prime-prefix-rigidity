rows=[eval(l) for l in open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt')]
for m,h,ss in rows:
    for t,e,T,sr,tr,s in ss:
        if T==2049 or (t==22):
            print('m',m,'h',h,'t',t,'e',e,'T',T,'sr',sr,'poly',s)
