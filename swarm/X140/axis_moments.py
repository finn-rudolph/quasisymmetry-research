"""General dG=0 case, independent scalar audit using the existing Frenet calculation."""
import sys
import sympy as sp
from frenet_audit import (k,x,y,m,n,np,al,b,w,u,r,E,z,t,x1,y1,y2,motion,
                          D,Field,harmonic,solve_for,check,planar)

a,c,A3,B3,C3,D3,P0=sp.symbols('a c A3 B3 C3 D3 P0')
M=m*m+u*u
P=a+2*b*m+c*M
L=b+c*m
K=c*u

def main():
    zero=sp.S.Zero
    print('SymPy',sp.__version__,flush=True)
    chi=[zero,zero,-x*(z*z-t*t)/2-y*z*t]
    chi,free=harmonic(chi,3)
    H=Field(chi,2)
    X=k*z
    Y=t/k+m*X
    G2=2*a*X*X+4*b*X*Y+2*c*Y*Y
    dif=sp.expand(H.B(H.F,2)-G2)
    for j in range(2):
        val=solve_for(dif.coeff(z,j).coeff(t,2-j),free[1-j])
        chi[3]=sp.expand(chi[3].subs(free[1-j],val))
        dif=sp.expand(dif.subs(free[1-j],val))
    check('trace energy from G2',dif-4*(D(E)-w*P/2)*z**2)
    ydot=solve_for(D(E)-w*P/2,y1)
    motion[y]=ydot
    chi[3]=sp.expand(chi[3].subs({y1:ydot, y2:D(ydot)}))
    chi,free=harmonic(chi,4)
    H=Field(chi,3)
    for j in range(3):
        check('Laplacian degree %d'%j,H.lap(j))
    check('G1',H.B(H.F,1))
    check('G2',H.B(H.F,2)-G2)
    X2=sp.expand(H.F[2]/2)
    G3=H.B(H.F,3)
    p=x1-2*y**2
    q=motion[y]+2*x*y
    S=x*q-y*p+w*y/4
    D11,D12,D22=3*w+r-p,-q,r+p
    T11=w*(n-13*m/2-u**2*q)+m*D11
    T12,T22=1-u*D11+m*D12,-u*D12+m*D22
    Y2=T11*z*z/2+T12*z*t+T22*t*t/2
    def jac(f,h):
        return sp.diff(f,z)*sp.diff(h,t)-sp.diff(f,t)*sp.diff(h,z)
    check('area density',jac(X,Y2)+jac(X2,Y)-k*z)
    Dy2=H.B([zero,Y,Y2],2)
    field_target=al*X2+3*P0*X**2-2*a*X*Y-b*Y**2+2*al*X**2
    nlaw=6*P0+13*al/2-6*a*m-6*b*m*m-2*c*m**3-u*u*(4*S+8*E*y+2*L)
    check('Y transport degree one',H.B([zero,Y],1)-al*X)
    check('Y transport degree two',Dy2-field_target-w*z*z*(np-nlaw)/2)
    pred=(4*a*X*X2+4*b*(X*Y2+Y*X2)+4*c*Y*Y2+
          A3*X**3+B3*X**2*Y+C3*X*Y**2+D3*Y**3)
    lap=planar(sp.expand(G3-pred))
    check('free harmonic quartic cancels',sum(sp.diff(lap,qq)**2 for qq in free))
    ep=w*P/2
    Bphys=-4*D(D(S))+8*D(y*ep)-8*D(L*x+K*y)+6*w*L
    Bcoord=w*(B3/2+C3*m+3*D3*M/2-2*P*q+b*(-2+2*u*r+4*u*p)+c*(n+2*u*m*(r+2*p)-17*m/2+4*u*u*q))
    check('binormal equation',k*lap.coeff(t)-4*(Bphys-Bcoord))
    Hinv=2*E**2+w**2/16-p**2-q**2
    Nphys=D(27*E-4*u*Hinv-u*(8*x*ep+2*D(ep))+8*u*(K*x-L*y))
    Nphys=Nphys+8*u*y*D(S)-16*u*y*y*ep+16*u*y*(L*x+K*y)-6*K
    RD=3*D11+D22
    RT=3*T11+T22
    Ncoord=w*(3*A3+3*m*B3+(M+2*m*m)*C3+3*m*M*D3)/2
    Ncoord=Ncoord+a*(RD-w)+b*(RT+m*RD+2*u*D12-2*w*m)+c*(m*RT+2*u*T12-m*m*w)
    check('normal equation',lap.coeff(z)/k-4*(Nphys-Ncoord))
    print('PASS general dG=0 equations, no sign assumed.')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc(limit=2)
        print('INCOMPLETE:',str(exc)[:800],file=sys.stderr)
        sys.exit(3)
