import pickle,sys,math
base=r'F:\GoldBach\markel-lean\ar20_work\dir17'
fn=sys.argv[1] if len(sys.argv)>1 else 'scan_t14.out.pkl'
meta=pickle.load(open(base+'\\'+fn,'rb'))
t_of=meta['t_of']; norb=meta['norb']; selfrec=meta['selfrec']; cntH=meta['cntH']; cntA=meta['cntA']; MM=meta['MM']
print('Model: each orbit is a uniform random nonzero-additive walk state in F_{2^t}, zero rate 2^-t.')
print('T t norb sr nselfrecOrbits pairs cntA predA  cntH predH z_H ratioH')
rows=[]
for T in sorted(t_of,key=lambda T:(t_of[T],T)):
    if T==1: continue
    t=t_of[T]; nb=norb[T]; sr=selfrec[T]
    expA=MM*nb/(2**t)
    if sr:
        pairs=0; neff=nb
        pH=1-(1-2.0**(-t))**nb
    else:
        pairs=nb//2; neff=0
        pH=1-(1-2.0**(-2*t))**pairs
    expH=MM*pH
    obsH=cntH.get(T,0)
    var=MM*pH*(1-pH)
    z=(obsH-expH)/math.sqrt(var) if var>0 else 0
    rows.append((T,t,nb,sr,neff,pairs,cntA.get(T,0),expA,obsH,expH,z))
    print(f'{T:5d} {t:2d} {nb:4d} {sr:2d} {neff:4d} {pairs:4d} {cntA.get(T,0):5d} {expA:8.1f} {obsH:4d} {expH:8.2f} {z:6.2f} {obsH/expH if expH else 0:6.2f}')
print('\nCounts with obsH>0: ratio stats')
rs=[r[8]/r[9] for r in rows if r[8]>0 and r[9]>0]
import statistics
print('n',len(rs),'median ratio',statistics.median(rs),'mean',sum(rs)/len(rs),'min',min(rs),'max',max(rs))
print('z: mean',sum(r[10] for r in rows)/len(rows),'sd',statistics.pstdev([r[10] for r in rows]))
# aggregate chi-square over cells obs>0 or exp>1
chi=0; dof=0
for r in rows:
    obsH,expH=r[8],r[9]
    if expH>=1 or obsH>=1:
        chi+=(obsH-expH)**2/expH; dof+=1
print('aggregate chi2',chi,'cells',dof)
