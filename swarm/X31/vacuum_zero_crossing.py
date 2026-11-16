"""Exploratory exact low jets at an isolated zero of the quadrupole."""
import sys,time
sys.path.insert(0,'swarm/M23')
from flint import fmpq
from engine2 import Engine2
E=Engine2(pmax=12);E.setB();E.first_order();_,Q2=E.level(2);c3,Q3=E.level(3)
vs={'k0':1,'L':1,'k1':0,'nu':1,'nui':1,'b20':fmpq(1,2),'b11':0,'b02':0,'P0':0,'T0':0,'P1':fmpq(-1,4),'c21':0,'c03':0}
vs.update({f'P{i}':0 for i in range(2,13,2)});vs.update({f'T{i}':0 for i in range(1,13,2)})
for name,F in [('Q2',Q2),('C3',c3[2]),('Q3',Q3)]:
 for j in range(5):
  if j%2==0:
   p=E.red(F.subs(vs));print(name,j,'terms',len(p),':',p,flush=True)
  F=E.dphi(F)
