import sympy as sy
from pathlib import Path
u,v,H,w=sy.symbols('u v H w')
L=[sy.sympify(line[2:]) for line in Path(__file__).with_name('low.txt').read_text().splitlines() if line.startswith('0 ')]
L=[L[0],*L[2:4]]
for f in L:
 print(sy.factor(f.subs(H,w-(u*u+7*v*v)/3)))
for y in [u,v]:
 eq=[f.subs(y,1) for f in L]
 print(sy.groebner(eq,H,v if y==u else u,order='lex'))
