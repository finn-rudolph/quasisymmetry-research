from disk import Disk
from collections import Counter
r=Disk('L',4,'R M S U q')
r.run()
for key,v in r.rows.items():
    z=r.sub(v,d=0,h=1)
    print(key,len(z),[(j,int(i)) for j,i in zip(r.names,z.degrees()) if i>0])
    if key[0]==4:
        print('f2',len(r.diff(z,'f2')),str(r.diff(z,'f2'))[:400])
        print('f3',len(r.diff(z,'f3')),str(r.diff(z,'f3'))[:400])
        print('K^-1 factors',Counter([m[r.idx['K']]-m[r.idx['r']] for m in z.to_dict()]))
