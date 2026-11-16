"""Third-order equations on D=1 but curvature frequency om independent of nu."""
from pressure_ellipse_class import EngineEllipse
import sympy as s
import time

t0=time.monotonic()
E=EngineEllipse(frequency=True,D_one=True)
E.setB();E.first_order()
assert E.terminal(2)==0
_,Q=E.level(2)
c3,Q3=E.level(3)
names={n:s.Symbol(n) for n in E.names}
nu,om=names['nu'],names['om']
def expr(p):
    return s.factor(s.sympify(str(p),locals=names).subs({names['omi']:1/om,names['nui']:1/nu}))
q2={key:expr(p) for key,p in E.collect(Q).items()}
print('Q2',q2,flush=True)
sol=s.solve(list(q2.values()),[names[n] for n in ['b11','b20','b02','pp']],dict=True)
print('Q2sol',sol,flush=True)
for name,poly in [('C3',c3[2]),('Q3',Q3)]:
    print(name,flush=True)
    for key,p in sorted(E.collect(poly).items()):
        e=expr(p)
        if sol:
            e=s.factor(e.subs(sol[0]))
        print(key,e,flush=True)
print('seconds',time.monotonic()-t0,flush=True)
