"""Exact SymPy audit of vacuum_reduction.md on a nonclosed helical formal control.
Run only: PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/vacuum_constant_control.py
Writes stdout only; no network or third-party files.
"""
import sympy as s
u,v=s.symbols('u v'); q=u*u+v*v
j=s.symbols('j')
c30,c21,c12,c03=s.symbols('c30 c21 c12 c03')
et=s.Matrix([0,0,1]); eb=s.Matrix([0,1,0])
zero=s.zeros(3,1)

def T(p):
    if isinstance(p,s.MatrixBase): return p.applyfunc(T)
    return s.expand(-v*s.diff(p,u)+u*s.diff(p,v))
def O(w):
    X,Y,Z=w; return s.Matrix([Y+Z,-X,-X])
def F(w): return O(w)
def homogeneous(p,n):
    p=s.Poly(s.expand(p),u,v)
    return s.Add(*(coef*u**a*v**b for (a,b),coef in p.terms() if a+b==n))
def divq(p):
    out,rem=s.div(s.Poly(s.expand(p),u,v),s.Poly(q,u,v))
    assert rem.is_zero,rem
    return out.as_expr()
def D(n):
    if n==0: return et
    return F(V[n])+T(V[n])+(j*q*T(V[n-2]) if n>=3 else zero)
def C(N):
    z=sum((a*D(a).dot(T(V[b]))-b*T(D(a)).dot(V[b]) for a in range(1,N) for b in [N-a]),s.S.Zero)
    return s.expand(divq(z)/N)
B={0:s.S.One,1:u,2:v*v/2,3:c30*u**3+c21*u*u*v+c12*u*v*v+c03*v**3,4:s.S.Zero}
Q={0:s.S.One}
Bsq={n:s.expand(sum(B[k]*B[n-k] for k in range(n+1))) for n in range(5)}
for n in range(1,5): Q[n]=s.expand(-sum(Bsq[k]*Q[n-k] for k in range(1,n+1)))
V={1:s.Matrix([u,v,0])}
def reconstruct(n):
    Z=s.expand(-sum(k*D(n-k).dot(V[k]) for k in range(1,n))/n)
    extra=j*q*T(V[n-2][2]) if n>=3 else 0
    X=s.expand((T(Z)+sum(D(k).dot(F(V[n-k])) for k in range(1,n))+extra-Q[n])/2)
    W=sum((V[k] for k in range(1,n)),zero)
    WP=et+sum((F(V[k]) for k in range(1,n)),zero)
    Jlow=homogeneous(s.det(s.Matrix.hstack(W.diff(u),W.diff(v),WP)),n-1)
    H=s.expand(Q[n-1]-Jlow-s.diff(X,u))
    Y=s.integrate(H,(v,0,v))
    return s.Matrix([X,Y,Z]).applyfunc(s.expand)
V[2]=reconstruct(2)
R3=C(3)
assert R3==0,R3
V[3]=reconstruct(3)
R4=C(4)
coeff=[s.expand(R4).coeff(u,2).coeff(v,0),s.expand(R4).coeff(u,1).coeff(v,1),s.expand(R4).coeff(u,0).coeff(v,2)]
print('Control g=kappa=eta=nu=1, tau=-1, sigma=0 (nonclosed helix).')
print('V2:',list(V[2]))
print('R3 exactly zero:',R3==0)
print('R4 baseline [u2,uv,v2]:',coeff)
solutions=s.solve([coeff[0],coeff[2]],[j,c30],dict=True)
assert solutions, 'No third-order control found.'
sol=solutions[0]
# Choose the remaining QS B3 coefficients zero for one rational control.
sol={k:s.simplify(w.subs({c21:0,c12:0,c03:0})) for k,w in sol.items()}
sol.update({c21:0,c12:0,c03:0})
print('Chosen control constants:',sol)
f3=s.expand(s.Rational(2,3)*coeff[1])
V[3]+=f3*u**3*eb
V={n:vec.subs(sol).applyfunc(s.simplify) for n,vec in V.items()}
B={n:bn.subs(sol) for n,bn in B.items()}; Q={n:qn.subs(sol) for n,qn in Q.items()}
j=sol[j]
assert C(4)==0,C(4)
V[4]=reconstruct(4)
print('V3:',list(V[3])); print('V4:',list(V[4]))
Ftab={0:et,**{n:F(V[n]) for n in range(1,5)}}
for n in range(1,5):
    E1=s.expand(sum(b*D(n-b).dot(V[b]) for b in range(1,n+1)))
    E2=s.expand(sum(D(n-b).dot(T(V[b])) for b in range(1,n+1)))
    E3=s.expand(sum(D(k).dot(Ftab[n-k]) for k in range(n+1))-Q[n])
    W=sum((V[k] for k in range(1,5)),zero)
    WP=et+sum((Ftab[k] for k in range(1,5)),zero)
    E4=s.expand(homogeneous(s.det(s.Matrix.hstack(W.diff(u),W.diff(v),WP)),n-1)-Q[n-1])
    assert all(expr==0 for expr in [E1,E2,E3,E4]),(n,E1,E2,E3,E4)
    print('P4 equation blocks at physical coefficient',n,'all exactly zero')
print('PASS: exact finite formal P4 control; nonclosed axis, Euclidean helical symmetry, not a candidate.')
