import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
for m in [30,31,32,35,40,50,100,300]:
 S=shifted_exponents(m);n=len(S);D=max(S);t=step_point(m);g=t-D;K=set(bset(S,t));rows=rows_all(S,D)
 fam={
  'allB':[k for k in K],
  'B_high':[k for k in K if 2*k>D],
  'B_low':[k for k in K if 2*k<=D],
  'B_ge_n':[k for k in K if k>=n-1],
  'B_small':[k for k in K if k<=max(3*n,D//2)],
  'DminusS':[D-a for a in S if D-a in K and D-a>D//2],
  'DminusSmallS':[D-a for a in S if D-a in K and a<=D//2],
 }
 print('m',m,'n',n,'D',D,'g',g,'|B|',len(K),{a:(len(v),rank_rows([rows[k] for k in v])) for a,v in fam.items()})
