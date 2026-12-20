import json
cert=json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
W=set(cert['W0']);C=set([68,73,77,82,2273,2278,2282,2287]);B=set(s-21 for s in C)
print('W',sorted(W));print('B',sorted(B));print('B-W',sorted(B-W),'W-B',sorted(W-B));print('B&W',sorted(B&W))
