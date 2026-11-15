"""Independently compare moving-frame U guards against raw f-jet determinants."""
from pathlib import Path
import sympy as s
out=Path('swarm/X16/runs')
p,a,b,v,k=s.symbols('p a b v k',real=True)
c=s.symbols('c0:8');d=s.symbols('d0:8')
env={str(x):x for x in (p,a,b,v,k)+c+d}
A=s.sympify((out/'translation_frame_A.txt').read_text(),locals=env)
R=1+p*p;K=R+k*b
subs={c[0]:1,c[1]:p,d[0]:0,c[2]:p*p+a,d[1]:b,
      c[3]:p**3+3*p*a+A-2*b*b/p,
      d[2]:v+2*p*b+b*(R+2*a)/p}
g=s.sympify((out/'translation_g.txt').read_text(),locals=env)
W=s.sympify((out/'translation_w.txt').read_text(),locals=env)
gdiff=s.cancel(g.subs(subs)-2*(R*R+p*p*a))
Wdiff=s.cancel(W.subs(subs)-4*p*p*a*(R*p*v-a*b*(p*p-2))/K)
print('G guard difference:',gdiff)
print('W guard difference:',Wdiff)
assert gdiff==Wdiff==0
