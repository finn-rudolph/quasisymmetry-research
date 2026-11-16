"""Build exact-Q dimension computation for the remaining fourth-order family."""
import json,sympy as s
from pathlib import Path
d=json.load(open('swarm/X31/runs/pressure_double_reduced.json'))
z,A,r,x=s.symbols('z A r x')
I=[s.sympify(row['poly']) for row in d]+[z*x*A*(A*A-1)-1]
def ss(p):return str(s.expand(p)).replace('**','^')
source='ring R=0,(z,A,r,x),dp;\nideal I='+','.join(ss(p) for p in I)+';\n'
source+='option(redSB);\nideal G=std(I);\nprint("BASIS_SIZE");\nprint(size(G));\nprint("QUOTIENT_DIMENSION");\nprint(vdim(G));\nif(vdim(G)==58){print("EXACT_Q_DIMENSION58_PASS");}\nquit;\n'
Path('swarm/X31/fourth_complete_dimension.sing').write_text(source)
print('DIMENSION_INPUT_WRITTEN')
