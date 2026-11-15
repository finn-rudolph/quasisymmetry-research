"""Independent symbolic strain-system and U-guard audit for Theorem V1."""
import json
from pathlib import Path
import sympy as s
R,z,d=s.symbols('R z d',real=True,nonzero=True)
p=s.Function('p')(R,z);q=s.Function('q')(R,z);r=s.Function('r')(R,z)
A=d/R-R;D=2*z
B=s.Matrix([A,1/R,D])
S=s.Matrix([[s.diff(p,R),R*s.diff(q,R)/2,(s.diff(p,z)+s.diff(r,R))/2],
            [R*s.diff(q,R)/2,p/R,R*s.diff(q,z)/2],
            [(s.diff(p,z)+s.diff(r,R))/2,R*s.diff(q,z)/2,s.diff(r,z)]])
eqs=[R*s.diff(p,R)+p+R*s.diff(r,z),
     2*(d-R**2)*s.diff(p,R)+R*s.diff(q,R)+2*R*z*(s.diff(p,z)+s.diff(r,R)),
     (d-R**2)*(s.diff(p,z)+s.diff(r,R))+R*s.diff(q,z)+4*R*z*s.diff(r,z),
     R**2*(d-R**2)*s.diff(q,R)+2*R**3*z*s.diff(q,z)+2*p]
physical=[R*s.trace(S),2*R*(S*B)[0],2*R*(S*B)[2],2*R**2*(S*B)[1]]
assert all(s.expand(a-b)==0 for a,b in zip(eqs,physical))
F=s.expand(B.dot(B));G=s.expand(A*s.diff(F,R)+D*s.diff(F,z))
W=s.factor((s.diff(F,z)*s.diff(G,R)-s.diff(F,R)*s.diff(G,z))/R)
expectedF=R**2-2*d+(d*d+1)/R**2+4*z*z
expectedG=-2*R**2+2*d+2*(d*d+1)/R**2-2*d*(d*d+1)/R**4+16*z*z
expectedW=32*z*(-3*R**6+(d*d+1)*R**2+2*d*(d*d+1))/R**6
assert s.expand(F-expectedF)==s.expand(G-expectedG)==s.expand(W-expectedW)==0
data=dict(arithmetic='exact symbolic Q',strain_system=True,F=str(expectedF),G=str(expectedG),W=str(expectedW),passed=True)
Path('swarm/X23/runs').mkdir(exist_ok=True)
Path('swarm/X23/runs/vacuum_separable_check.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
