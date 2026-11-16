"""Second-order QS on kappa^2=A+B*cos(2om*s), sigma=kappa'/(om*kappa)."""
from pressure_ellipse_class import EngineEllipse
import sympy as s

E=EngineEllipse(frequency=True)
E.setB();E.first_order()
assert E.terminal(2)==0
_,Q=E.level(2)
symbols={n:s.Symbol(n) for n in E.names}
print('R2=0')
for key,p in sorted(E.collect(Q).items()):
    expr=s.sympify(str(p),locals=symbols).subs({symbols['omi']:1/symbols['om'],symbols['nui']:1/symbols['nu']})
    print(key,s.factor(expr),flush=True)
