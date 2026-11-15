"""Bounded rank-one translation-invariant constant-Beltrami ansatz.

lambda=1; planar field B=(H_y,-H_x), B_z=H. Coordinates (H,w)
have B(w)=1, area Jacobian constant, W=|grad H|^2=q(w)-H^2,
T=grad H.grad w=H*w+F(H). Flatness is necessary and sufficient
for the planar metric, W>0. This script tests only affine F/quadratic q.
"""
import sympy as s
H,w=s.symbols('H w');f0,f1,q0,q1,q2=s.symbols('f0 f1 q0 q1 q2')
q=q0+q1*w+q2*w*w;F=f0+f1*H;W=q-H*H;T=H*w+F
qp=s.diff(q,w)
N=s.expand(qp*s.diff(T,H)*W**2+4*H*T*qp*W+(1+T*T)*(W*s.diff(q,w,2)-2*qp*qp))
eq=s.Poly(N,H,w).coeffs()
gb=s.groebner(eq,f0,f1,q0,q1,q2)
print('flatness equations',len(eq),'Groebner generators',len(gb.polys),flush=True)
for p in gb.polys:print(s.factor(p.as_expr()),flush=True)
print('qprime nonzero possibilities require reading the exact ideal; no universal claim.',flush=True)
