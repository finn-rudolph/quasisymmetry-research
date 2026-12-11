"""X116 brief: in the frozen field file, D_u = A + e - u^2 and D_v = A - e - v^2 exactly (so the referee engine's
C3 = (r_2 + s_2)/2 - A is the field residual of v once e is defined from the u-equation)."""
import os
import re
import sympy as sp

ROWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M146', 'attach', 'rows')
txt = open(os.path.join(ROWS, 'field.txt')).read()
P = {m.group(1): m.group(2) for m in re.finditer(r'poly\s+(\w+)\s*=\s*([^;]*);', txt)}
ex = {k: sp.sympify(v.replace('^', '**')) for k, v in P.items()}
u, v, e = sp.symbols('u v e')
print('D_u - (A + e - u^2) =', sp.expand(ex['D_u'] - (ex['A'] + e - u**2)))
print('D_v - (A - e - v^2) =', sp.expand(ex['D_v'] - (ex['A'] - e - v**2)))
