"""Independent field-component computation. No fit to the potential, no 3-tensors.
Run via SW_THREADS=1 swarm/sw run X140 swarm/X140/review/normal.py
"""
from sympy import symbols, expand, diff, solve, Rational as Q
import sys

k,x,y,x1,x2,x3,y1,y2,y3,m,n,n1,al=symbols('k x y x1 x2 x3 y1 y2 y3 m n n1 alpha')
a,b,c,A,B,C,D,P0=symbols('a b c A B C D P0')
s,t=symbols('s t') # physical normal displacements
w=k**2
u=1/w
jet={k:k*x,x:x1,x1:x2,x2:x3,y:y1,y1:y2,y2:y3,m:al+2*u*y,n:n1}
def prime(f):
    if f.has(n1,*symbols("x4 y4 bpp cpp")): raise ValueError('jet too short')
    return expand(sum(diff(f,z)*dz for z,dz in jet.items()))
def horizontal(f):
    return expand(prime(f)+y*(t*diff(f,s)-s*diff(f,t)))
def dot(U,V,f):
    return expand(U*diff(f,s)+V*diff(f,t))
def lap(f):
    return expand(diff(f,s,2)+diff(f,t,2))
def check(name, *expr):
    for z in expr:
        v=expand(z)
        if v!=0: raise ArithmeticError(name,v)
    print('PASS',name,flush=True)
def main():
    # With field components (T,U,V) let h=1-ks. Curl says
    # grad_perp(h T)=(horizontal(U)-y V, horizontal(V)+y U)
    # and U_t=V_s. The divergence equation is h div_perp=k U-horizontal(T).
    T1=k*s
    l,j=symbols('l j')
    U1=l*s+j*t
    F1=2*T1
    lin=solve([diff(horizontal(F1)+2*k*U1,v) for v in (s,t)],[l,j],dict=True)
    check('first normal velocity',lin[0][l]+x,lin[0][j]+y)
    U1=-x*s-y*t
    V1=-y*s+x*t
    def tangential(U,V,last,i):
        ds=horizontal(U)-y*V
        dt=horizontal(V)+y*U
        v=expand((s*ds+t*dt)/i)
        check('curl degree '+str(i-1),diff(v,s)-ds,diff(v,t)-dt)
        return expand(T1*last+v)
    T2=tangential(U1,V1,T1,2)
    F2=expand(T1**2+2*T2+U1**2+V1**2)
    def B0(f): return expand(horizontal(f)+dot(U1,V1,f))
    # Choose U2 directly by solving B(F) in degree 2. Its s^2
    # coefficient in G is left free, to enforce divergence identically.
    X=k*s
    Y=t/k+m*X
    target=expand(2*(a*X**2+2*b*X*Y+c*Y**2))
    low=expand(B0(F2)+2*T1*horizontal(F1))
    U2=expand((target-low)/(2*k))
    source=k*U1-horizontal(T1)
    U2=expand(U2+s*s*(diff(source,s)-lap(U2))/2)
    V2=expand((s*diff(U2,t)+t*(source-diff(U2,s)))/2)
    check('transverse equations',diff(U2,t)-diff(V2,s),diff(U2,s)+diff(V2,t)-source)
    r=x*x+y*y
    E=r+w/4
    p=x1-2*y*y
    q=y1+2*x*y
    S=x*q-y*p+w*y/4
    H=2*E**2+w**2/16-p**2-q**2
    M=m*m+u*u
    P=a+2*b*m+c*M
    L=b+c*m
    K=c*u
    G2=expand(low+2*k*U2)
    err=prime(E)-w*P/2
    check('quadratic, before using energy',G2-target-4*s*s*err,lap(G2)-8*prime(E))
    # Allow b,c to vary temporarily to test the scalar residual.
    bp,cp=symbols("bp cp")
    jet.update(dict(zip([b,c,x3,y3,bp,cp],[bp,cp,*symbols("x4 y4 bpp cpp")])))
    T3=tangential(U2,V2,T2,3)
    F3=expand(2*(T3+T1*T2+U1*U2+V1*V2))
    # Never need U3 itself. Delta_perp U3 = d_s div_perp(U3,V3).
    G3low=B0(F3)+2*T1*horizontal(F2)+(T2+2*T1**2)*horizontal(F1)+dot(U2,V2,F2)
    source2=k*U2-horizontal(T2)+T1*source
    trace=expand(lap(G3low)+2*k*diff(source2,s)-k*diff(G2,s))
    DJ=expand(k*diff(trace,t)/4)
    DN=expand(diff(trace,s)/(4*k))
    check('binormal, arbitrary torsion and unconstrained E',
          DJ+4*prime(prime(S))-8*prime(y*prime(E))+8*prime(L*x+K*y)-6*w*L)
    check('companion, unconstrained E',
          DN-prime(27*E-4*u*H-u*(8*x*prime(E)+2*prime(prime(E)))+8*u*(K*x-L*y))
          -8*u*y*prime(S)+16*u*y*y*prime(E)-16*u*y*(L*x+K*y)+6*K)
    # In the brief's branch impose G2=4 E' t^2 instead.
    special={b:-2*w*prime(E)*m,c:2*w*prime(E)}
    special.update({bp:prime(special[b]),cp:prime(special[c])})
    check("brief residual",DJ.subs(special)+4*prime(prime(S))+8*prime(y*prime(E)))
    jet.pop(b)
    jet.pop(c)
    # Canonical Y from its area equation and the definition of n.
    X2=F2/2
    D11,D12,D22=diff(X2,s,2),diff(X2,s,t),diff(X2,t,2)
    T11=w*(n-u*u*q-13*m/2)+m*D11
    T12,T22=symbols('T12 T22')
    Y2=(T11*s*s+2*T12*s*t+T22*t*t)/2
    area=expand(k*diff(Y2,t)+diff(X2,s)/k-m*k*diff(X2,t)-T1)
    sol=solve([diff(area,z) for z in (s,t)],[T12,T22],dict=True)[0]
    T12,T22=sol[T12],sol[T22]
    Y2=expand(Y2.subs(sol))
    check('area and Y transport, linear',area.subs(sol),B0(Y)-al*X)
    tr=B0(Y2)+2*T1*horizontal(Y)+dot(U2,V2,Y)
    expected=al*X2+(3*P0+2*al)*X**2-2*a*X*Y-b*Y**2
    law=6*P0+13*al/2-6*a*m-6*b*m*m-2*c*m**3-u*u*(4*S+8*E*y+2*L)
    check('Y transport (82), with energy residual',tr-expected-w*s*s*(n1-law)/2-2*m*err*s*s+4*u*s*t*err)
    model=A*X**3+B*X**2*Y+C*X*Y**2+D*Y**3+4*(a*X*X2+b*(X*Y2+Y*X2)+c*Y*Y2)
    comp=expand((lap(model)-k*diff(target,s))/4)
    RD=3*D11+D22
    RT=3*T11+T22
    check('cubic forms (83),(84)',
        u*k*diff(comp,t)-(B/2+C*m+3*D*M/2-2*P*q+b*(-2+2*u*(r+2*p))
                         +c*(n+2*u*m*(r+2*p)-17*m/2+4*u*u*q)),
        diff(comp,s)/k-w*(3*A+3*m*B+(M+2*m*m)*C+3*m*M*D)/2
        -a*(RD-w)-b*(RT+m*RD+2*u*D12-2*w*m)-c*(m*RT+2*u*T12-m*m*w))
    # In canonical coordinates dPsi=i_u i_B(dt dX dY/F). Solve for
    # B^X,B^Y from the primitive itself, then act on F=1+2X.
    const,d,g,k0=symbols('C0 d g k0')
    Xc,Yc,Bx,By,cpot,P1=symbols('Xc Yc Bx By cpot P1')
    F=1+2*Xc
    psi=al*Xc**2/2+P0*Xc**3-b*Xc*Yc**2+P1*Xc**4+4*k0*Xc**3*Yc/3
    psi+=2*cpot*Xc**2*Yc**2-2*d*Xc*Yc**3/3-g*Yc**4/6
    vel=solve([By/F-diff(psi,Xc),-Bx/F-diff(psi,Yc)], [Bx,By],dict=True)[0]
    strength=expand(vel[Bx]*diff(F,Xc)+vel[By]*diff(F,Yc))
    def cf(poly,i,j):
        return expand(poly).coeff(Xc,i).coeff(Yc,j)
    check('canonical G, error in (18) at X^2 Y',
          strength+2*F*diff(psi,Yc),cf(strength+2*F**2*diff(psi,Yc),2,1)+8*b)
    check('repaired mixed sign test (29)',
          expand(psi.subs(Xc,b*Yc**2/al)).coeff(Yc,4)+(3*b*b+al*g)/(6*al))
    # c in (31) is cpot+b, a bijective translation. Derive the
    # four coefficients used below directly from this corrected G.
    strength=strength.subs(cpot,const-b)
    repl={a:0,c:0}
    repl.update({v:cf(strength,3-i,i) for i,v in enumerate((A,B,C,D))})
    check('cubic after c=cpot+b',
          cf(strength,1,1)-4*b,repl[A]+8*k0/3,repl[B]-16*b+8*const,
          repl[C]-4*d,repl[D]-4*g/3)
    # Mixed case with E' substituted as a named jet and prolonged.
    ep=w*b*m
    aa=prime(S)-3*b*(w*m*y-x)
    phi=w*(const-d*m-g*M/2-b*(u*r/2+al*y))
    cal=u*(prime(u*H)-2*u*y*aa)-k0-3*const*m+3*d*m*m/2+g*m**3/2+(d+g*m)*u*u/2
    cal+=b*(-13*m/8+2*m*u*r+2*u*m*x1+2*u*u*y1+3*al*u*x)+3*b*n/4
    normal=27*ep+prime(-4*u*H-u*(8*x*ep+2*prime(ep))-8*u*b*y)
    normal+=8*u*y*prime(S)-16*u*y*y*ep+16*u*y*b*x
    check('mixed equations (31) modulo E and its derivatives',
          -4*prime(prime(S))+8*prime(y*ep)-8*b*x1+6*w*b-k*diff(comp,t).subs(repl)+4*(prime(aa)-phi),
          normal-diff(comp,s).subs(repl)/k+4*w*cal)
if __name__=='__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE',file=sys.stderr)
        sys.exit(3)
