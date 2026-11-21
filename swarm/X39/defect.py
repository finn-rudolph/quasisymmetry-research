# Last updated 2026-11-21 14:14 by X39 (Codex)
"""Factor the symbolic failure of the stage-10 fifth row pulled to stage 9.
Run with swarm/sw run X39 swarm/X39/defect.py.
"""
from pathlib import Path
import sympy as sp
ns = {'__name__': 'prior_definitions'}
src = Path('swarm/X39/prior/p1_line_derivative.py').read_text()
exec(compile(src.split("print('engine head executed")[0], 'prior_definitions', 'exec'), ns)
E = type('Prior', (), ns)
c, h, g, s, zero = E.cst, E.h, E.g, E.s, E.ZERO
q, uy, ux, chi = E.E.q_, E.E.uy_x2, E.E.ux_xy, E.E.chi_x2y
Om = (-c(13440)*h*uy-c(20160)*h*ux+c(53760)*s*chi
      +q*(c(134400)*h*h+c(134400)*h*s-c(107520)*s*s)
      +c(967680)*h**3*s-c(436800)*h*h*g*s+c(322560)*h*h*s*s
      -c(430080)*h*g*s*s-c(967680)*h*s**3-c(40320)*h*s+c(3360)*g*s)
P,H=c(2240)*h*s,h+c(2)*s
from fractions import Fraction as F
row={(2,2,1):P*c(F(1,3)),(0,4,1):c(2)*P,(2,1,2):-c(F(2,3))*H*P,
     (0,3,2):c(2)*H*P,(2,0,3):-Om*c(F(1,3))}
cols,zt=E.columns(9)
for name in E.DIRS:
    val=sum((a*cols[name].get(m,zero) for m,a in row.items()),zero)
    print('pulled scaled l5 on',name,'=',sp.factor(sp.sympify(str(val))),flush=True)
print('DONE')
