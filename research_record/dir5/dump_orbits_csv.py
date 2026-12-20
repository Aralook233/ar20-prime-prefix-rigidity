import pickle,csv
d=pickle.load(open('prim_boundary_orbits.pkl','rb'))
rows=[]
for h in sorted(d):
    for H,G,t,F in d[h]:
        rows.append((h,H,G,t,h-2*t,F))
with open('primitive_boundary_orbits.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['h','H','G','t','k=h-2t','F'])
    for h,H,G,t,k,F in rows:
        w.writerow([h,hex(H),hex(G),t,k,F])
print('rows',len(rows),'heights',sorted(set(r[0] for r in rows)))
for r in rows: print(r[0],hex(r[1]),hex(r[2]),r[3],r[4],r[5])
