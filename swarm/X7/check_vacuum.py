"""Exact Cartesian checks for the vacuum S_b example, no external writes."""
import sympy as s
x,y,z,a,c=s.symbols('x y z a c', nonzero=True, real=True)
xyz=(x,y,z); r2=x*x+y*y
q=z-c*r2/(2*a)
F=1+q+q*q  # a concrete non-Killing member
B=s.Matrix([a*x/r2,a*y/r2,c])
u=s.Matrix([-y*F,x*F,1/c])
def simp(v): return v.applyfunc(s.simplify) if isinstance(v,s.MatrixBase) else s.simplify(v)
def grad(v): return s.Matrix([s.diff(v,t) for t in xyz])
def curl(v): return s.Matrix([s.diff(v[2],y)-s.diff(v[1],z),s.diff(v[0],z)-s.diff(v[2],x),s.diff(v[1],x)-s.diff(v[0],y)])
def div(v): return sum(s.diff(v[i],xyz[i]) for i in range(3))
gu=u.jacobian(xyz); strain=(gu+gu.T)/2
psi_grad=a*F*grad(q)-a/c*s.Matrix([-y/r2,x/r2,0])
b=simp(B.dot(B));G=simp(B.dot(grad(b)))
checks={'curlB':curl(B),'divB':div(B),'divu':div(u),
        'bracket':B.jacobian(xyz)*u-gu*B,'dot':u.dot(B)-1,
        'cross':B.cross(u)-psi_grad,'strainB':strain*B,
        'ub':u.dot(grad(b)),'rank_one':grad(b).cross(grad(G))}
for name,value in checks.items():
    out=simp(value); ok=out==s.zeros(*out.shape) if isinstance(out,s.MatrixBase) else out==0
    print(name,ok,flush=True);assert ok
assert simp(strain.subs({x:1,y:0,z:1,a:1,c:1}))!=s.zeros(3)
assert simp(G+2*a**3/r2**2)==0
print('All exact checks passed; non-Killing vacuum witness, G nonzero, invariant rank one.',flush=True)
