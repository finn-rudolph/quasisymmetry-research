"""Exact checks of clocks.md (3)-(6), (9)-(11) on folds and turns.
From root: SW_MEM_GB=1 swarm/sw run X170 swarm/X170/turn.py
"""
import sympy as s
def check(label,*values):
    for value in values:
        assert s.cancel(value)==0,(label,s.factor(value))
    print('ok',label,len(values),flush=True)
def dep(f,tab):
    return sum(s.diff(f,y)*t for y,t in tab.items())
a,b,ap,bp,app,bpp,appp,bppp=s.symbols('a b ap bp app bpp appp bppp')
C,h,l,n,H,K,d=s.symbols('C h l n H K d')
w,k,D=s.symbols('w k D')
r=a+b
# h = nu*h_physical, l=nu^2*delta, n=nu^2
M=h*b-l*(b*b+D*D)/r
G=-D*(k-D)/w-w*M
rule={w:k,k:-H*w,a:ap,b:bp,ap:app,bp:bpp,app:appp,bpp:bppp,
      d:M-H-d*d,D:G}
def dot(f):
    return dep(f,rule)
check('Jacobian derivative',(dot(k-w*d)-G).subs(D,k-w*d))
N=a*bp-b*ap
P=dot(N)/(2*G*r)
P1=dot(dot(N))/(4*G*r)-P*(dot(r)/r+dot(G)/(2*G))
Y1=(dot(G)-G*dot(r)/(2*r)+bp*P+b*P1)/r-(G+b*P)*dot(r)/r**2
H0=-w*(h-l)
def special(v):
    return v.subs({a:0,ap:0,D:0,k:0})
check('a_zero',special(dot(G))-H0*bp,special(P)+app/(2*H0*b),
      special(P1+P*bp/b)+appp/(4*H0*b),
      special(Y1-P1)+H0*bp/(2*b))
t,U,V,U2,V2=s.symbols('t U V U2 V2')
def on(v):
    return v.subs({ap:a*t,bp:b*t,app:a*(U+t*t),bpp:b*(V+t*t),
      appp:a*(U2+3*t*U+t**3),bppp:b*(V2+3*t*V+t**3),D:0})
G0=on(G)
c=a*b/(2*r*G0)
check('flow derivative along zero curve',on(dot(G))-G0*t,
      on(dot(dot(N)))-a*b*(V2-U2+4*t*(V-U)))
Pe=c*(V-U)
P1e=c*(V2-U2+t*(V-U))/2
Y1e=(-G0*t/2+b*P1e)/r
check('phase derivatives',on(P)-Pe,on(P1)-P1e,on(Y1)-Y1e)
p=V/U
Q=(V-U)*(h-l)*b/(h*r-l*b)+V*a/(2*(C-a))
dc=dep(c,{a:a*t*p,b:b*t,w:-w*p*a*t/(2*(C-a))})
check('coefficient derivative',dc/c-t*Q/U)
F=(c*(V2-p*U2)+dc*(V-U)-p*P1e-(1-p)*Y1e)*2*r*U/c
E=((2*a+b)*U-a*V)*V2+(b*U-(a+2*b)*V)*U2+t*(V-U)*(2*r*Q-a*V-b*U-2*r*G0**2/(a*b))
check('fold compatibility',F-E)
p0=s.symbols('p0')
check('leading order of a double degeneracy',
      (2*a+b-a*p0)*p0**2+b-(a+2*b)*p0-(1-p0)**2*(b-a*p0))
# clocks.md §§8-9. Upper-case J is the indicial variable of (10).
nu,v,Vz,delta,L,J,e=s.symbols('nu v Vz delta L J e')
Gp=(Vz*D-nu*D**2)/v+v*(h*b-delta*nu*(b**2+D**2)/r)
check('unnormalized to normalized determinant',
      (-nu*D*d+v*(h*nu*b-delta*nu**2*(b**2+D**2)/r))/nu
        -Gp.subs(Vz,nu*D-v*d))
G8=Gp.subs(delta,0)
G8f=v*h*b
check('variable speed fold',
      G8.subs(D,0)-G8f,
      dep(G8,{v:-Vz,D:G8,b:bp}).subs({D:0,bp:t*b})-G8f*t)
Xs=V/(U-V)
P8=a*b*(V-U)/(2*r*G8f)
Pdiff=-P8*e/G8f
Ydiff=(J*e+b*Pdiff)/r
check('indicial coefficient at a minimum',
      (Ydiff+Xs*Pdiff)*r/e-J-a*b*(b*U+a*V)/(2*r*G8f**2))
f,fp,fpp,Ddot=s.symbols('f fp fpp Ddot')
at={a:-L/nu,b:f+L/nu,ap:0,bp:fp,app:-2*Vz**2,bpp:fpp,D:Vz/nu}
angle=N/(2*D*r)
theta=-L*fp/(2*Vz*f)
theta_dot=(-L*fpp+2*Vz**2*(nu*f+L))/(2*Vz*f)-theta*(Ddot*nu/Vz+fp/f)
check('reversed line at a turn',
      angle.subs(at)-theta,
      dep(angle,{D:Ddot,a:ap,b:bp,ap:app,bp:bpp}).subs(at)-theta_dot,
      theta_dot.subs(L,0)-Vz*nu)
print('ALL OK')
