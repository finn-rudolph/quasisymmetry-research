"""Independent exact end-to-end pressure P4 control in a circular Frenet frame.
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/pressure_control.py
All scalars/vectors are homogeneous transverse polynomials; stdout only.
"""
import sympy as s
u,v=s.symbols('u v'); q=u*u+v*v
j=s.symbols('j'); alpha,beta,gamma=s.symbols('alpha beta gamma')
c30,c21,c12,c03=s.symbols('c30 c21 c12 c03')
zero=s.zeros(3,1); et=s.Matrix([0,0,1]); eb=s.Matrix([0,1,0])

def T(p):
    if isinstance(p,s.MatrixBase): return p.applyfunc(T)
    return s.expand(-v*s.diff(p,u)+u*s.diff(p,v))
def F(w):
    X,Y,Z=w; return s.Matrix([Z,0,-X]) # g=kappa=1, tau=0, phi-independent coefficients

def homogeneous(p,n):
    pp=s.Poly(s.expand(p),u,v)
    return s.Add(*(coef*u**a*v**b for (a,b),coef in pp.terms() if a+b==n))
def divq(p):
    quotient,remainder=s.div(s.Poly(s.expand(p),u,v),s.Poly(q,u,v))
    assert remainder.is_zero,remainder
    return quotient.as_expr()
def conv(A,B,n): return s.expand(sum(A.get(k,0)*B.get(n-k,0) for k in range(n+1)))
def invT(p,n):
    coeff=s.symbols('z:'+str(n+1)); ans=sum(coeff[k]*u**(n-k)*v**k for k in range(n+1))
    eq=s.Poly(T(ans)-p,u,v)
    sol=s.solve(eq.coeffs(),coeff,dict=True)
    assert len(sol)==1
    return s.expand(ans.subs(sol[0]))

B={0:s.S.One,1:u,2:alpha*u*u+beta*u*v+gamma*v*v,
   3:c30*u**3+c21*u*u*v+c12*u*v*v+c03*v**3,4:s.S.Zero}
G4=(alpha+gamma-1-2*j)/4
G={0:s.S.One,2:-s.Rational(3,2)*q,4:G4*q*q}
I={2:q}; io={0:s.S.One,2:j*q}
Q={0:s.S.One}
Bsq={n:conv(B,B,n) for n in range(5)}
for n in range(1,5): Q[n]=s.expand(-sum(Bsq[k]*Q[n-k] for k in range(1,n+1)))
GI={n:s.expand(G.get(n,0)+conv(io,I,n)) for n in range(5)}
S={n:conv(GI,Q,n) for n in range(5)}
GS={n:conv(G,S,n) for n in range(5)}; IS={n:conv(I,S,n) for n in range(5)}
be={0:s.S.Zero,1:-2*v,2:(s.Rational(3,2)-alpha+gamma)*u*v+(beta/2)*(u*u-v*v)}
be[3]=invT(S[3]-j*q*T(be[1]),3)
beS={n:conv(be,S,n) for n in range(4)}
V={1:s.Matrix([u,v,0])}
def D(n):
    if n==0: return et
    return F(V[n])+T(V[n])+(j*q*T(V[n-2]) if n>=3 else zero)
def C(N):
    z=sum((a*D(a).dot(T(V[b]))-b*T(D(a)).dot(V[b]) for a in range(1,N) for b in [N-a]),s.S.Zero)
    return s.expand(divq(z)/N-divq(IS[N])+T(beS[N-2])/N)
def reconstruct(n):
    Z=s.expand((q*beS[n-2]-sum(k*D(n-k).dot(V[k]) for k in range(1,n)))/n)
    extra=j*q*T(V[n-2][2]) if n>=3 else 0
    X=s.expand((T(Z)+sum(D(k).dot(F(V[n-k])) for k in range(1,n))+extra-GS[n])/2)
    W=sum((V[k] for k in range(1,n)),zero)
    WP=et+sum((F(V[k]) for k in range(1,n)),zero)
    Jlow=homogeneous(s.det(s.Matrix.hstack(W.diff(u),W.diff(v),WP)),n-1)
    Y=s.integrate(s.expand(S[n-1]-Jlow-s.diff(X,u)),(v,0,v))
    return s.Matrix([X,Y,Z]).applyfunc(s.expand)

def substitute(sol):
    global B,Q,G,I,io,GI,S,GS,IS,be,beS,V,G4
    for name in ['B','Q','G','I','io','GI','S','GS','IS','be','beS']:
        globals()[name]={n:s.sympify(pol).subs(sol).expand() for n,pol in globals()[name].items()}
    V={n:vec.subs(sol).applyfunc(s.expand) for n,vec in V.items()}
    G4=s.expand(G4.subs(sol))

print('Circular control g=kappa=eta=nu=I2=P=1, tau=sigma=I4=P2=0, G2=-3/2.')
V[2]=reconstruct(2)
r3=C(3); A2=r3.coeff(u,1).coeff(v,0); B2=r3.coeff(u,0).coeff(v,1)
print('Second-order baseline R3:',r3)
V[2]+=s.Rational(3,2)*B2*u*u*eb
sol2=s.solve([A2],[alpha],dict=True)[0]
sol2={k:s.expand(x.subs({beta:0,gamma:0})) for k,x in sol2.items()}; sol2.update({beta:0,gamma:0})
print('Chosen B2 coefficients:',sol2)
substitute(sol2)
assert C(3)==0,C(3)
V[3]=reconstruct(3)
r4=C(4); A3=r4.coeff(u,2).coeff(v,0); B3=r4.coeff(u,1).coeff(v,1); C3=r4.coeff(u,0).coeff(v,2)
print('Third-order baseline R4:',r4)
V[3]+=s.Rational(2,3)*B3*u**3*eb
sol3=s.solve([A3,C3],[j,c30],dict=True)[0]
sol3={k:s.expand(x.subs({c21:0,c12:0,c03:0})) for k,x in sol3.items()}; sol3.update({c21:0,c12:0,c03:0})
print('Chosen shear/B3 coefficients:',sol3)
substitute(sol3); j=sol3[j]
assert C(4)==0,C(4)
V[4]=reconstruct(4)
for n in range(1,5): print('V'+str(n)+':',list(V[n]))
print('G4:',G4); print('beta coefficients:',be)
FT={0:et,**{n:F(V[n]) for n in range(1,5)}}
W=sum((V[k] for k in range(1,5)),zero)
WP=et+sum((FT[k] for k in range(1,5)),zero)
Jac=s.det(s.Matrix.hstack(W.diff(u),W.diff(v),WP))
for n in range(1,5):
    E1=s.expand(sum(k*D(n-k).dot(V[k]) for k in range(1,n+1))-(q*beS[n-2] if n>=2 else 0))
    E2=s.expand(sum(D(n-k).dot(T(V[k])) for k in range(1,n+1))-IS[n])
    E3=s.expand(sum(D(k).dot(FT[n-k]) for k in range(n+1))-GS[n])
    E4=s.expand(homogeneous(Jac,n-1)-S[n-1])
    assert all(x==0 for x in [E1,E2,E3,E4]),(n,E1,E2,E3,E4)
    print('E1-E4 at coefficient',n,'exactly zero')
# Independent scalar force-balance blocks, including flux-derivative factors.
Gpsi={0:-3,2:4*G4*q}; Ipsi={0:s.Integer(2)}
for k in range(4):
    Db=T(be[k])+(j*q*T(be[k-2]) if k>=2 else 0)
    E5=s.expand(Db-Gpsi.get(k,0)-conv(io,Ipsi,k)-S[k])
    assert E5==0,(k,E5)
    print('E5 at coefficient',k,'exactly zero')
print('PASS: exact rational pressure P4 control on a closed circular axis; Euclidean axisymmetry, no candidate.')
