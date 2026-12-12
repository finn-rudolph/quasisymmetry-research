"""Internal cross-check of (30),(31) from a direct scalar Frenet expansion.

No use of the A,C,K matrix trace identities. Work on the y!=0 chart (torsion
not identically zero here because alpha!=0). Use arclength jets x1,x2,x3 as
free data and eliminate y' by the scalar energy equation only after checking
it. Homogeneous blocks have exact planar degree. L is absent, its derivative
in the leading potential is one.
"""
import sympy as sp
import sys
from functools import lru_cache
z,t=sp.symbols('z t') # physical Frenet normal and binormal coordinates
k,x,y,x1,x2,x3,y1,m,n,np = sp.symbols("k x y x1 x2 x3 y1 m n np")
y2=sp.Symbol("y2")
al,b,c,d,g,h0,k0=sp.symbols('al b c d g h0 k0')
w=k**2
u=1/w
r=x*x+y*y
E=r+w/4
motion={k:k*x,x:x1,x1:x2,x2:x3,y:y1,y1:y2,m:al+2*u*y,n:np}


def D(f):
    return sp.expand(sum(sp.diff(f,q)*dq for q,dq in motion.items()))


def T(f):
    return sp.expand(D(f)+y*(t*sp.diff(f,z)-z*sp.diff(f,t)))


def planar(f):
    return sp.expand(sp.diff(f,z,2)+sp.diff(f,t,2))


def prod(f,h):
    return sp.expand(sp.diff(f,z)*sp.diff(h,z)+sp.diff(f,t)*sp.diff(h,t))


def check(label,f):
    rem=sp.expand(f)
    if rem!=0:
        raise ValueError((label,rem))
    print("PASS",label,flush=True)


def mult(f,h,j):
    return sp.expand(sum(f[i]*h[j-i] for i in range(j+1)))


def solve_for(f,var):
    cof=sp.expand(f).coeff(var)
    assert cof and not cof.has(var)
    return sp.expand(-f.subs(var,0)/cof)


class Field:
    def __init__(self,phi,through):
        self.phi=phi # phi[j] homogeneous of degree j
        self.j=through
        assert len(phi)>=through+1
        fac=[(k*z)**j for j in range(through+1)]
        tchi=[sp.S.One]+[T(phi[j]) for j in range(1,through+1)]
        self.tan=[mult(tchi,fac,j) for j in range(through+1)]
        self.speed=[mult(self.tan,fac,j) for j in range(through+1)]
        self.F=[mult(self.tan,self.tan,j)+sum(prod(phi[i+1],phi[j-i+1]) for i in range(1,j))
                for j in range(through+1)]

    def lap(self,j):
        assert j<=self.j and j+2<len(self.phi)
        return sp.expand(planar(self.phi[j+2])+sum((k*z)**(j-i)*(
            T(self.tan[i])-k*sp.diff(self.phi[i+1],z)) for i in range(j+1)))

    def B(self,f,j):
        assert len(f)>j and self.j>=j and j+1<len(self.phi)
        return sp.expand(sum(self.speed[i]*T(f[j-i]) for i in range(j+1))+
                         sum(prod(self.phi[i+1],f[j-i+1]) for i in range(1,j+1)))


def harmonic(chi,j):
    # Complete arbitrary homogeneous block by solving the planar Laplacian.
    phi=chi.copy()
    co=sp.symbols('a%d_0:%d'%(j,j+1))
    phi.append(sum(co[i]*z**i*t**(j-i) for i in range(j+1)))
    for i in range(j-1):
        lap=Field(phi,j-2).lap(j-2)
        val=solve_for(lap.coeff(z,i).coeff(t,j-2-i),co[i+2])
        phi[j]=sp.expand(phi[j].subs(co[i+2],val))
    return phi,co[:2]


def main():
    zero=sp.S.Zero
    print("SymPy",sp.__version__)
    chi,quad=harmonic([zero,zero],2)
    H=Field(chi,1)
    g1=H.B(H.F,1)
    chi[2]=sp.expand(chi[2].subs({quad[0]:x/2,quad[1]:-y}))
    H=Field(chi,1)
    check('G1',H.B(H.F,1))
    check('quadratic potential',chi[2]+x*(z*z-t*t)/2+y*z*t)
    chi,free=harmonic(chi,3)
    H=Field(chi,2)
    X=k*z
    Y=t/k+m*X
    G2=4*b*X*Y
    dif=sp.expand(H.B(H.F,2)-G2)
    for j in range(2):
        val=solve_for(dif.coeff(z,j).coeff(t,2-j),free[1-j])
        chi[3]=sp.expand(chi[3].subs(free[1-j],val))
        dif=sp.expand(dif.subs(free[1-j],val))
    check('trace energy from G2',dif-4*(D(E)-b*w*m)*z**2)
    ydot=solve_for(D(E)-b*w*m,y1)
    motion[y]=ydot
    chi[3]=sp.expand(chi[3].subs({y1:ydot, y2:D(ydot)}))
    chi,free=harmonic(chi,4)
    H=Field(chi,3)
    for j in range(3):
        check('Laplacian degree %d'%j,H.lap(j))
    check('G2',H.B(H.F,2)-G2)
    X2=sp.expand(H.F[2]/2)
    G3=H.B(H.F,3)
    # X and Y are canonical. F*u_sym=B+grad(Psi) cross B, so normal
    # Jacobian to order one is 1+k*z. Solve that directly rather than (32).
    tt,zz,zt=sp.symbols('tt zz zt')
    Y2=tt*t*t/2+zz*z*z/2+zt*z*t
    def jac(f,h):
        return sp.diff(f,z)*sp.diff(h,t)-sp.diff(f,t)*sp.diff(h,z)
    jr=sp.expand(jac(X,Y2)+jac(X2,Y)-k*z)
    for v,var in [(t,tt),(z,zt)]:
        val=solve_for(jr.coeff(v),var)
        jr=sp.expand(jr.subs(var,val))
        Y2=sp.expand(Y2.subs(var,val))
    check('area density',jr)
    p=x1-2*y**2
    q=motion[y]+2*x*y
    S=x*q-y*p+w*y/4
    A=D(S)-3*b*(w*m*y-x)
    Hinv=2*E**2+w**2/16-p**2-q**2
    zz_n=solve_for(n-(u*(zz-m*sp.diff(X2,z,2))+u**2*q+13*m/2),zz)
    Y2=sp.expand(Y2.subs(zz,zz_n))
    P0=(h0-13*al/2)/6
    Dy2=H.B([zero,Y,Y2],2)
    field_target=al*X2+3*P0*X**2-b*Y**2+2*al*X**2
    nlaw=h0-6*b*m*m-u*u*(4*S+8*E*y+2*b)
    check('Y transport degree one',H.B([zero,Y],1)-al*X)
    check('Y transport degree two',Dy2-field_target-w*z*z*(np-nlaw)/2)
    pred=4*b*(X*Y2+Y*X2)-8*k0*X**3/3+(16*b-8*c)*X**2*Y+4*d*X*Y**2+4*g*Y**3/3
    diff=sp.expand(G3-pred)
    lap=planar(diff)
    check('free harmonic quartic cancels',sum(sp.diff(lap,qq)**2 for qq in free))
    lawA=w*(c-d*m-g*(m*m+u*u)/2-b*(u*r/2+al*y))
    check('binormal residual',k*lap.coeff(t)+16*(D(A)-lawA))
    P=k0+3*c*m-3*d*m*m/2-g*m**3/2
    calB=(u*(D(u*Hinv)-2*u*y*A)-P+(d+g*m)*u*u/2
          +b*(-13*m/8+2*m*u*r+2*u*m*x1+2*u*u*motion[y]+3*al*u*x))
    check('normal residual',lap.coeff(z)/k+16*w*(calB+3*b*n/4))
    print('All polynomial residuals zero. No rank-one moment equation assumed in the two cubic traces.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',str(exc)[:800],file=sys.stderr)
        sys.exit(3)
