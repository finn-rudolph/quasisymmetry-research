"""Restricted stellarator-symmetric quadrupole-zero crossing, exact elimination."""
import sys,time,json
sys.path.insert(0,'swarm/M23')
import sympy as s
from flint import fmpq
from engine2 import Engine2
N=int(sys.argv[1]) if len(sys.argv)>1 else 8
branch=sys.argv[2] if len(sys.argv)>2 else 'cross'
assert branch in ('cross','flat')
E=Engine2(pmax=N+7);E.setB();E.first_order();_,Q2=E.level(2);c3,Q3=E.level(3)
vs={'k0':1,'L':1,'k1':0,'nu':1,'nui':1,'b20':fmpq(1,2),'b11':0,'b02':0,'P0':0,'T0':0,'P1':fmpq(-1,4) if branch=='cross' else 0,'c21':0,'c03':0}
vs.update({f'P{i}':0 for i in range(2,N+8,2)});vs.update({f'T{i}':0 for i in range(1,N+8,2)})
loc={n:s.Symbol(n) for n in E.names};D={};t0=time.time()
for name,F in [('Q2',Q2),('C3',c3[2]),('Q3',Q3)]:
 for j in range(N+1):
  if j%2==0:
   p=E.red(F.subs(vs));D[name,j]=s.sympify(str(p).replace('^','**'),locals=loc);print('built',name,j,'terms',len(p),'t',round(time.time()-t0,2),flush=True)
  if j<N:F=E.dphi(F)
json.dump({f'{n}_{j}':str(v) for (n,j),v in D.items()},open(f'swarm/X31/runs/vacuum_zero_{branch}_equations.json','w'),indent=2)
sol={};t=loc['T2'];pivots=[]
def reduce(f):return s.factor(f.subs(sol,simultaneous=True))
def record(var,value):
 for key in sol:sol[key]=s.factor(sol[key].subs(var,value))
 sol[var]=s.factor(value)
def fix(key,var):
 f=reduce(D[key]);var=loc[var];a=s.diff(f,var);assert not a.has(var);pivots.append((str(key),str(var),str(s.factor(a)),str(f)));record(var,-f.subs(var,0)/a);print('solve',key,str(var),'pivot',s.factor(a),'=',sol[var],flush=True)
fix(('Q2',2),'P3');
x=s.solve([reduce(D['C3',0]),reduce(D['Q3',0])],[loc['j2'],loc['c30']]);
for k,v in x.items():record(k,v)
print('base',x,flush=True)
fix(('Q2',4),'P5');fix(('C3',2),'T4');fix(('Q3',2),'c12')
print('through next:',sol,flush=True)
conds=[]
for j in range(4,N-1,2):
 fix(('Q2',j+2),f'P{j+3}');fix(('C3',j),f'T{j+2}')
 f=reduce(D['Q3',j]);num,den=s.fraction(f);conds.append(s.Poly(num,t));print('remaining',j,s.factor(num),'den',s.factor(den),flush=True)
 if len(conds)>1:print('gcd',s.gcd(conds[-2],conds[-1]),flush=True)
json.dump({'branch':branch,'pivots':pivots,'solutions':{str(k):str(v) for k,v in sol.items()},'conditions':[str(f.as_expr()) for f in conds]},open(f'swarm/X31/runs/vacuum_zero_{branch}_elimination.json','w'),indent=2)
