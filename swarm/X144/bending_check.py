"""Exact identity checks of X144 bending.md and bending-series.md."""
import sympy as s

def zero(v):
    x=s.cancel(v)
    assert x==0,x

def virial():
    R,R0,Z,br,bt,bz=s.symbols('R R0 Z br bt bz')
    U=(R+R0)/(2*R)
    W=-Z/(2*R)
    zero(s.diff(R*U,R)/R+s.diff(W,Z))
    grad=s.Matrix([[s.diff(U,R),0,0],[0,U/R,0],[s.diff(W,R),0,s.diff(W,Z)]])
    B=s.Matrix([br,bt,bz])
    zero(-B.dot(grad*B)-(R0*br**2+R*bz**2-(R+R0)*bt**2-Z*br*bz)/(2*R**2))
    print('virial test field and pointwise stress passed')

def modes():
    f,h,r,j,n,y,c,d1,f1,h1=s.symbols('f h r j n y c d1 f1 h1')
    i=s.I
    D=j**2/r**2+n**2
    q=j*h+n*f
    d=(d1+i*j*c)/r
    Q=r**2*h**2+f**2
    p1=-f*f1-2*r*h**2-r**2*h*h1
    Bt=i*q*c-h1*y-r*h*d
    Bz=-f1*y/r-f*d
    P=-p1*y/r+r*h*Bt+f*Bz
    zero(P-2*h**2*y-i*q*r*h*c+Q*d)
    Et=i*q*(Bt+(r*h1+2*h)*y/r)-i*j*P/r
    Ez=i*q*(Bz+f1*y/r)-i*n*P
    zero(Et+f**2*D*c-i*f*(2*n*h*y/r+(j*f/r-n*r*h)*d1/r))
    zero(r*h*Et+f*Ez)
    c0=i*(2*n*h*y/r+(j*f/r-n*r*h)*d1/r)/(f*D)
    zero(P.subs(c,c0)+q**2*d1/(r*D)-2*j*h*q*y/(r**2*D))
    T=lambda g:s.diff(g,r)+s.diff(g,h)*h1+s.diff(g,f)*f1
    P0=P.subs({j:0,n:0,c:0})
    Br0=Bt.subs({j:0,n:0,c:0})
    zero(-2*h*Br0-T(P0)-s.diff(P0,y)*d1-T(Q/r)*d1+2*h*h1*y)
    print('Lagrangian variations, tangential elimination and mean mode passed')

def bend():
    r=s.Symbol('r',positive=True)
    h,f,x=[s.Function(u)(r) for u in ('h','f','x')]
    D=lambda u:s.diff(u,r)
    Q=r**2*h**2+f**2
    p1=-f*D(f)-2*r*h**2-r**2*h*D(h)
    ut=-D(r*h*x)-r**2*h
    P=r*h**2*x-r**2*h**2*D(x)-r*Q
    zero(P-r*h*(ut+(r*D(h)+2*h)*x)+r*f**2)
    rad=D(P)+h**2*x+2*h*ut+f**2
    residual=D(r**3*h**2*D(x))-2*r**2*p1+r**3*h**2
    zero(r*rad+residual)
    zero(D(r*(P-r*h**2*x))+residual-(r**3*h**2-2*r*f**2))
    b=s.Function('b')(r)
    a=1/(1+r**2*b**2)
    zero(-a*D(a)-2*r*(a*b)**2-r**2*(a*b)*D(a*b)-r**2*b*D(b)*a**2)
    b0=s.Symbol('b0',positive=True)
    t=1+r**2*b0**2
    E=(s.log(t)+3/t-3)/(2*b0**2)
    zero(D(E)-r*(r**2*b0**2-2)/t**2)
    print('cosine forcing, bending moment, pressure and simple-root primitive passed')

if __name__=='__main__':
    virial()
    modes()
    bend()
    print('all bending algebra checks passed')

