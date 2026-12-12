"""Exact checks on the changes of variables (22)-(25), (41),(42),(46),(48).

For the high-energy formulas use the arclength derivation of high_audit,
in the rational parametrization X=U+R/(4U), iY=U-R/(4U).
Check identities before taking any leading coefficients.
"""
import sys
import sympy as sp

def check(label,f):
    v=sp.factor(sp.cancel(sp.expand(f)))
    if v!=0: raise ValueError((label,v))
    print("PASS",label,flush=True)

def constant_energy():
    w,E,N,Y,h,m,a,al,c,d,g,k=sp.symbols("w E N Y h m a al c d g k")
    i=sp.I
    r=E-w/4
    S=r*h+Y/4
    H=2*E**2-h*S
    def P(t):
        return k+3*c*t-3*d*t**2/2-g*t**3/2
    ph=w*(c-d*m-g*(m**2+w**-2)/2)
    vel=(N,h*N,a/r,al+Y/w**2,ph)
    def D(expr):
        return sum(sp.diff(expr,t)*q for t,q in zip((w,Y,h,m,a),vel))
    T=H/w-m*a+al*S
    Xi=D(T)+m*ph
    check("S and a",D(S)-a)
    check("(22) shifted companion",Xi-(D(H/w)-Y*a/w**2))
    check("(23)",Xi/w+2*(N*H/(2*w)+(r*h+E*Y/(2*w))*a/r)/w**2)
    xi=w*P(m)-(d+g*m)/(2*w)
    check("(22) T prime",(xi-m*ph)/w-(k+2*m*c-d*(m*m+w**-2)/2))
    dot=lambda q:-4*D(q)/N
    z=m-i/w
    vel0=-4*(Y/N+i)/w**2
    A=-i*N*r*dot(dot(Y))
    J=32*E**2+dot(Y)*(Y-r*dot(Y))+A
    check("zeta velocity",dot(z)-(vel0-4*al/N))
    check("A definition",A+16*i*a)
    check("J definition",J-16*(H-i*a))
    check("(25) dot A",dot(A)-64*i*ph/N)
    check("(25) dot(J/w) before companion",
          dot(J/w)+64*(w*P(z)+2*i*(c-d*z-g*z**2/2))/N-i*vel0*A+64*(Xi-xi)/N)
    # A second substitution for the affine normalization in the proof.
    U,B,B1=sp.symbols("U B B1")
    V=-32*E**2/U
    Y=U+V*r
    Z=U-V*r
    def dr(q):
        return -4*sp.diff(q,w)+sp.diff(q,U)*U*B/Z**2+sp.diff(q,B)*B1
    check("affine dot Y",dr(Y)-V-B/Z)
    check("affine second derivative",dr(V+B/Z)-B1/Z+Y*B*B/Z**4)
    check("affine J",32*E**2+dr(Y)*(Y-r*dr(Y))-B+r*B*B/Z**2)

def high_energy():
    import high_audit as q
    e,l,v,m,z,X,Z,R=q.e,q.l,q.v,q.m,q.z,q.X,q.Z,q.R
    F,T,H,A=q.F,q.T,q.H,q.A
    D,verify=q.D,q.check
    i=sp.I
    b,al,c,d,g=q.b,q.al,q.c,q.d,q.g
    pt=lambda f:e*D(f)
    Y,s,h,a=-i*Z,-i*T,-i*H,-i*A
    HS=e**4*q.Hr
    verify("v and R",(v+4*R-4)+D(v)+4*D(R))
    verify("(41) motion v",pt(v)-2*v*X+e*l*v**2)
    verify("(41) motion e",pt(e)+e**2*l*v/2)
    verify("(41) motion m",pt(m)-e*al-2*e**2*Y/v)
    verify("(41) motion X",pt(X)-(2*Y-h)*Y+v/4-e*l*v**2*X/(8*R))
    verify("(41) motion Y",pt(Y)-(h-2*Y)*X-e*l*v**2*Y/(8*R))
    verify("(41) motion s",pt(s)-a-e*l*v*(3*Y-3*s/2)+3*b*e**3*X)
    rhsA=-e**2*b*al*v*Y+e**3*(v*(c-d*m-g*m*m/2)-b*R/2)-e**7*g/(2*v)
    verify("(41) motion a",pt(a)+2*e*l*v*a-rhsA)
    verify("(41) invariant H",HS-2+h*s-e*l*v**2*(X-e*l)/(4*R))
    verify("(42)",pt(s)-R*pt(h)-e*l*v**2*((h-2*Y)/4+v*Y/(16*R)))
    Dx=(H-2*Z)*Z-v/4+e*l*v*X/(2*R)
    Dz=(H-2*Z)*X+e*l*v*Z/(2*R)
    verify("D_x",Dx-pt(X)-e*l*v*X/2)
    verify("D_z",Dz-pt(Z)-e*l*v*Z/2)
    B=(-q.P+(d+g*m)*e**4/(2*v*v)
       +b*(-13*m/8+2*m*R/v+2*m*Dx/v-2*i*e**2*Dz/v**2+3*al*e*X/v))
    verify("(41) companion",q.calc*v**2-pt(HS)-(2*e*l*v-2*X)*HS+2*Y*a-e*v**2*B)
    N=X-e*l*v/2
    dotN=lambda f:-2*pt(f)/v
    verify("(46) dot R",dotN(R)-N)
    verify("(46) dot e",dotN(e)-e**2*l)
    verify("(46) dot m",dotN(m)-4*i*e**2*Z/v**2+2*e*al/v)
    verify("(46) dot F",dotN(F)+N*H+e*l*(v*H/2+F*(v/(4*R)-2)))
    verify("(46) dot T",dotN(T)+2*A/v-e*l*(3*T-6*Z)-6*i*b*e**3*X/v)
    verify("(46) dot H",R*dotN(H)-dotN(T)+dotN(F)+N*H)
    RA=i*rhsA
    verify("(46) dot A",dotN(A)-4*e*l*A+2*RA/v)
    K=HS-A
    verify("(46) dot K/v",dotN(K/v)-2*e*l*K/v-4*(Z-X)*A/v**2-2*RA/v**2-2*e*B+2*q.calc)
    # These two motions hold modulo the companion equation.
    h0,cb,dn=sp.symbols('h0 cb dn')
    verify("(41) n prime",h0-6*b*m**2-q.u**2*(4*q.S+8*q.E*q.y+2*b)
           -(h0-6*b*m**2-e*(4*s+8*Y)/v**2-2*b*e**4/v**2))
    cprime=e*(q.de*cb+e*(-3*b*dn/4))
    verify("(41) motion C",cprime+e*l*v*e*cb/2+3*b*e**2*dn/4)
    verify("(46) dot C",-2*cprime/v-e*l*e*cb-3*b*e**2*dn/(2*v))

def square_shape():
    t,nu,k,l=sp.symbols("t nu k l")
    r=t*t
    v=4*(1-r)
    dr=lambda f:sp.diff(f,t)/(2*t)
    V=nu*(-sp.Rational(1,2)-r+r*r/14)+2*k*l*(1/t-7*t)
    U=-2*r*dr(V)
    check("(48) square root Euler solution",dr(U)+V/r+nu*v**2/(32*r)-k*l*t*(r**-2-7/r))
    J=2*nu-V+4*k*l*t
    check("(48) pole +",J.subs(t,1)-24*nu/7-16*k*l)
    check("(48) pole -",J.subs(t,-1)-24*nu/7+16*k*l)

if __name__=='__main__':
    try:
        constant_energy()
        high_energy()
        square_shape()
        print('PASS all changes of variables.')
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',str(exc)[:500],file=sys.stderr)
        sys.exit(3)
