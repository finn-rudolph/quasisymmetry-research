"""Remaining fourth-order equations on the necessary divisor nu=2*omega."""
from pressure_ellipse_class import EngineEllipse
import sympy as s,json,time
from pathlib import Path

class EngineDouble(EngineEllipse):
    def __init__(self):super().__init__(frequency=True,D_one=True)
    def red(self,p):
        while True:
            old=p
            p=super().red(p)
            p=divmod(p,self.g['nu']-2*self.g['om'])[1]
            p=divmod(p,self.g['nui']-self.g['omi']/2)[1]
            if p==old:return p

t0=time.monotonic()
E=EngineDouble();E.setB();E.first_order();E.level(2);E.level(3);c4,q4=E.level(4)
print('engine seconds',time.monotonic()-t0,flush=True)
z={n:s.Symbol(n) for n in E.names};J=s.Symbol('J')
A,nu,om,I=[z[n] for n in ['A','nu','om','I2']]
d=json.loads(Path('swarm/X31/runs/pressure_frequency_solutions.json').read_text())
profiles={s.Symbol(k):s.factor(s.sympify(v).subs(nu,2*om)) for group in ['Q2','Q3'] for k,v in d[group].items()}
profiles[z['c21']]=0;profiles[z['c03']]=0
H=s.factor(s.sympify(d['residuals'][0]).subs(nu,2*om)/om)
print('H=',H,flush=True)
rows=[];labels=[];saved={}
vs=[z[n] for n in ['e40','e31','e22','e13','e04','pp2']]
for name,poly in [('C42',c4[2]),('C43',c4[3]),('Q4',q4)]:
    for key,p in sorted(E.collect(poly).items()):
        expr=s.sympify(str(p),locals=z).subs({z['omi']:1/om,z['nui']:1/(2*om),nu:2*om,I:J+om*A})
        expr=s.factor(expr.subs(profiles))
        if not expr:continue
        labels.append((name,key));rows.append(expr)
        saved[name+str(key)]=str(expr)
        if not any(expr.has(v) for v in vs):
            print('PROFILE_FREE',name,key,s.factor(expr),flush=True)
M,b=s.linear_eq_to_matrix(rows,vs)
pick=M.T.rref()[1]
print('rows',labels,'pivots',pick,flush=True)
MM=M[list(pick),:];bb=b[list(pick),:]
print('det=',s.factor(MM.det()),flush=True)
values=MM.inv()*bb
solution={v:s.factor(val) for v,val in zip(vs,values)}
print('solution',solution,flush=True)
residuals=[]
for label,row in zip(labels,rows):
    r=s.factor(row.subs(solution))
    if r:
        print('RESIDUAL',label,r,flush=True);residuals.append(r)
Path('swarm/X31/runs/pressure_frequency_double.json').write_text(json.dumps({'H':str(H),'rows':saved,'solutions':{str(k):str(v) for k,v in solution.items()},'residuals':[str(r) for r in residuals]},indent=2))
print('seconds',time.monotonic()-t0,flush=True)
