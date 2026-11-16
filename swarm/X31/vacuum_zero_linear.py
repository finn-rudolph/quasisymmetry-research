import sys
sys.path.insert(0,'swarm/M23')
from engine2 import Engine2
from flint import fmpq
E=Engine2();E.setB();E.first_order();_,Q2=E.level(2);c3,Q3=E.level(3)
v={'k0':1,'L':1,'k1':0,'nu':1,'nui':1,'b20':fmpq(1,2),'b11':0,'b02':0,'c21':0,'c03':0,'j2':fmpq(-1,4)}
v.update({f'P{i}':0 for i in range(8)});v.update({f'T{i}':0 for i in range(8)})
for name,F in [('Q2',Q2),('C3',c3[2]),('Q3',Q3)]:
 weight=max(sum(i*(m[E.idx[f'P{i}']]+m[E.idx[f'T{i}']]) for i in range(8)) for m in F.to_dict())
 print(name,'max total jet derivative weight',weight)
 if name in ('Q2','C3'):assert weight <= {'Q2':2,'C3':4}[name]
 assert F.degrees()[E.idx['c30']]<=1
 F=E.red(F.subs({'c30':0})+F.derivative(E.idx['c30'])*(E.ctx.constant(fmpq(1,2))-E.g['c12']*fmpq(1,3)))
 print(name,'base',E.red(F.subs(v)))
 for n in ['k0','k1']+[f'P{i}' for i in range(8)]+[f'T{i}' for i in range(8)]:
  d=F.derivative(E.idx[n]);
  if n=='k0':d-=E.g['L']**2*F.derivative(E.idx['L'])
  a=E.red(d.subs(v))
  if a:print(n,':',a)
