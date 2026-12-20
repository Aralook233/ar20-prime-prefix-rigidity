def v1(ind):
 U=list(ind)
 for j in range(max(U).bit_length()+3):
  if sum(1 for i in U if (i&j)==j)%2:return j
 return None
D=2309;B=[s-21 for s in [68,73,77,82,2273,2278,2282,2287]];R=B+[2*D-i for i in B]
print('D2309 v1 B',v1(B),'v1 R',v1(R))
D=53;B=[s-2 for s in [5,7,8,13,25,29,32,34,38,47,49,53]];R=B+[2*D-i for i in B]
print('m29 v1 B',v1(B),'v1 R',v1(R))
