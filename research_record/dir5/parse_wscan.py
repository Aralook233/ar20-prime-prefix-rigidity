import re
for line in open('wscan2_52.log'):
    m=re.match(r'h=(\d+) total=(\d+) never=(\d+) maxneed=(-?\d+) argmax=([0-9a-f]+) hist=(.*?) elapsed',line)
    if not m: continue
    h=int(m.group(1))
    if h%2==0 and h>=18:
        print('h=%2d total=%9d never=%s maxneed=%3d argmax=%s  2h=%d  gap=%d'%(h,int(m.group(2)),m.group(3),int(m.group(4)),m.group(5),2*h,2*h-int(m.group(4))))
