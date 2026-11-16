"""Exact lower-profile elimination on frequency-shifted D=1 ellipse class."""
from pressure_ellipse_class import EngineEllipse
import sympy as s
import time,json
from pathlib import Path
t0=time.monotonic()
E=EngineEllipse(frequency=True,D_one=True)
E.setB();E.first_order()
_,Q2=E.level(2);C3,Q3=E.level(3)
z={n:s.Symbol(n) for n in E.names}
nu,om,A,I,J=[s.Symbol(n) for n in ['nu','om','A','I2','J']]
def expr(p):
    return s.factor(s.sympify(str(p),locals=z).subs({z['omi']:1/om,z['nui']:1/nu,I:J+(nu-om)*A}))
q2={key:expr(p) for key,p in E.collect(Q2).items()}
sol=s.solve(list(q2.values()),[z[n] for n in ['b11','b20','b02','pp']],dict=True)[0]
sol={k:s.factor(v) for k,v in sol.items()}
print('Q2sol',sol,flush=True)
rows=[];labels=[]
for name,poly in [('C3',C3[2]),('Q3',Q3)]:
    for key,p in sorted(E.collect(poly).items()):
        e=s.factor(expr(p).subs(sol).subs({z['c21']:z['c03']}))
        if e:
            labels.append((name,key));rows.append(e)
vs=[z[n] for n in ['c30','c12','j2','I4']]
M,b=s.linear_eq_to_matrix(rows,vs)
pivots=M.T.rref()[1]
print('labels',labels,'pivot rows',pivots,flush=True)
assert len(pivots)==4
MM=M[list(pivots),:];bb=b[list(pivots),:]
print('pivot determinant',s.factor(MM.det()),flush=True)
values=MM.inv()*bb
sol3={v:s.factor(val) for v,val in zip(vs,values)}
print('sol3',sol3,flush=True)
res=[]
for label,e in zip(labels,rows):
    r=s.factor(e.subs(sol3))
    print('residual',label,r,flush=True)
    if r:res.append(r)
Path('swarm/X31/runs/pressure_frequency_solutions.json').write_text(json.dumps({'Q2':{str(k):str(v) for k,v in sol.items()},'Q3':{str(k):str(v) for k,v in sol3.items()},'residuals':[str(r) for r in res]},indent=2))
print('seconds',time.monotonic()-t0,flush=True)
