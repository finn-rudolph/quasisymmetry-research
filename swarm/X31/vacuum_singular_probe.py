import sys,time
sys.path.insert(0,'swarm/M23')
from engine2 import Engine2
from flint import fmpq
E=Engine2();E.setB();E.first_order();c2,Q2=E.level(2);c3,Q3=E.level(3)
for name,p in [('Q2',Q2),('C3',c3[2]),('Q3',Q3)]:
 p=E.red(p.subs({f'T{i}':0 for i in range(8)}))
 print(name,'terms',len(p),'orders',E.orders(p),flush=True)
 if len(p)<90: print(p,flush=True)
for name,p in [('Q2',Q2),('C3',c3[2]),('Q3',Q3)]:
 p=E.red(p.subs({**{f'P{i}':0 for i in range(1,8)},**{f'T{i}':0 for i in range(1,8)}}))
 print('constant quadrupole',name,'terms',len(p),'k1 degree',p.degrees()[E.idx['k1']],flush=True)
 print(p,flush=True)
