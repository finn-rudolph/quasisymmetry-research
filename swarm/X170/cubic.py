"""Thin-circle leading terms of cubic effective drift.
SW_MEM_GB=1 swarm/sw run X170 swarm/X170/cubic.py
"""
import sympy as s
p,L=s.symbols("p L")
Q=s.Rational
def C(y):
    return s.factor(y)
def dw(f,r):
    return r*f+s.diff(f,L)
def scale(B,P,r):
    # Solve x powers and logs for imposed W(P) = B x**r
    assert not s.sympify(B).has(L)
    if r==0 or C(r+2*P-1)==0:
        F=(2*r-1)*B*L/(2*r+2*P-1)
    else:
        F=(2*r-1)*B/(r*(r+2*P-1))
    f=dw(F,r)
    g=2*(B-P*F)-f
    U=P*g-4*P*F+3*B/2
    D=r-Q(3,2)
    h=(U-s.diff(U,L)/D)/D
    # Differentiate mixed equation twice.
    # F_wvvv+F_vvv/2x=P*(F_vv/x^2-4F_v/x^3+6F/x^4)
    #       -(F_wvv)/(2x)+(F_wv+F_vv)/x^2-(F_w+F_v)/x^3
    R=P*(h-4*g+6*F)-dw(h,r-2)/2+dw(g,r-1)+h-(f+g)
    D=r-Q(5,2)
    j=(R-s.diff(R,L)/D)/D
    for test in [dw(g,r-1)-P*F+(f+g)/2,
                 dw(h,r-2)-P*g+2*P*F+(dw(g,r-1)+h)/2-(f+g)/2,
                 dw(j,r-3)+j/2-R]:
        assert s.cancel(test)==0
    return tuple(C(y) for y in (F,g,h,j))
def seed(P,r):
    # Homogeneous solution normalized by its zeroth derivative.
    g=-2*P-r
    h=C((P*g-4*P)/(r-Q(3,2)))
    j=C((P*(h-4*g+6)-(r-2)*h/2+(r-1)*g+h-(r+g))/(r-Q(5,2)))
    return (s.Integer(1),g,h,j)
def radial(f,r):
    return dw(f[0],r)+f[1]
def dot(f,r,g,t):
    return 2*(dw(f[0],r)*g[1]+dw(g[0],t)*f[1])
def act(f,r,g,t):
    # X_f (R^2 g_R), coefficient of x**(r+t+1)
    h=radial(g,t)
    w=dw(h/4,t+1)
    v=h/2+(dw(g[1],t-1)+g[2])/4
    return (dw(f[0],r)*v+f[1]*w)/2
def Fsource(f,r,g,t):
    # W_p F = R^2 Q1/2
    return C((-8*p*f[0]*g[0]+3*dot(f,r,g,t)/2-12*g[0]*radial(f,r)
              -3*radial(f,r)*radial(g,t)/(2*p)+8*(act(f,r,g,t)-act(g,t,f,r)/2)/p)/8)
def Gsource(f,r,h,u):
    # W_4p G = -R^2 Q2; polarized.
    return C(-(2*p*f[0]*h[0]-3*dot(f,r,h,u)/2
              +3*(radial(f,r)*h[0]+radial(h,u)*f[0])/2
              +3*radial(f,r)*radial(h,u)/(2*p)
              -2*(act(f,r,h,u)+act(h,u,f,r))/p)/4)
def vjet(f,r):
    return (dw(f[0],r),dw(f[1],r-1),dw(f[2],r-2))
def prod(f,g):
    return tuple(sum(s.binomial(j,k)*f[k]*g[j-k] for k in range(j+1)) for j in range(min(len(f),len(g))))
def add(f,g):
    return tuple(a+b for a,b in zip(f,g))
def mult(c,f):
    return tuple(c*x for x in f)
def det(f,r,g,t):
    # Q(f,g) without global factor -i/4
    return prod((1,3,6),add(prod(vjet(f,r),g[1:]),mult(-1,prod(f[1:],vjet(g,t)))))
def X(f,r,v,t):
    return mult(Q(1,2),prod((1,2,2),add(prod(vjet(f,r),v[1:]),prod(f[1:],vjet(v,t)))))
def lap(v,t):
    return C(4*dw(v[1],t-1)-2*(dw(v[0],t)+v[1]))
def compute(f,r,h,u,g,t):
    a=Fsource(h,u,g,t)
    b=Gsource(f,r,h,u)
    F=scale(a,p,u+t)
    G=scale(b,4*p,r+u)
    D=det(h,u,g,t)
    Pure=add(X(f,r,D,u+t+1),mult(p,prod(f,D)))
    total=add(add(mult(Q(1,2),det(f,r,F,u+t)),mult(-Q(1,4),det(g,t,G,r+u))),mult(-1/(8*p),Pure))
    return [a,b,lap(total,r+u+t+1)]
if __name__=='__main__':
    a=1-2*p
    b=1-8*p
    for i,j in [(2,1),(1,1),(0,1),(2,0),(1,0),(0,0)]:
        r,u,t=(a if i>=1 else s.Integer(0)),(a if i==2 else s.Integer(0)),(b if j else s.Integer(0))
        f,h,g=seed(p,r),seed(p,u),seed(4*p,t)
        values=compute(f,r,h,u,g,t)
        if i==1:
            rev=compute(h,u,f,r,g,t)
            print(i,j,"sources",values[:2],rev[:2],flush=True)
            v=C(values[-1]+rev[-1])
        else:
            print(i,j,"sources",values[:2],flush=True)
            v=values[-1]
        print(i,j,"power",i*a+j*b-1, "Delta",v,flush=True)


def angular_check():
    # Coefficients of the strength quadratures and averaged cubic stream.
    n,R,a,b=s.symbols('n R a b',nonzero=True)
    f,g,fr,fz,gr,gz,Af,Ag,Bf,Bg=s.symbols("f g fr fz gr gz Af Ag Bf Bg")
    z=s.Symbol("z")
    I=s.I
    c=(z+1/z)/2
    u=(z-1/z)/(2*I)
    d=a*(z**2+z**-2)/2-b*(z**2-z**-2)/(2*I)
    v=b*(z**2+z**-2)/2+a*(z**2-z**-2)/(2*I)
    hp=n*(f*c+2*g*d)
    Y,Z=[R**2*(-h*c-k*d/2)/n for h,k in [(fr,gr),(fz,gz)]]
    hr=fr*u+gr*v
    hz=fz*u+gz*v
    D=-((Af*c+Ag*d/2)*u+(Bf*c+Bg*d/2)*v)/n-hp*R**2*hr
    # A=(X_f R^2 f_R, X_g R^2 f_R), B=(X_f R^2 g_R, X_g R^2 g_R)
    T=hp**2/R**2+hr**2+hz**2+2*n/R**2*(Y*(fr*c+2*gr*d)+Z*(fz*c+2*gz*d))
    T+=-4*Y*hp/R**3+3*Y**2/R**4
    def av(H):
        return s.expand(H).coeff(z,0)
    def ck(H):
        assert s.rem(s.cancel(H).as_numer_denom()[0],a*a+b*b-1,a)==0
    # Integrate by parts against the sin modes to handle Y_2.
    P=n*n
    q1=-2*P*f*g/R**2+3*(fr*gr+fz*gz)/2-6*g*fr/R-3*fr*gr/(2*P)+(Bf-Ag/2)/(P*R**3)
    q2=P*f*f/(2*R**2)-3*(fr*fr+fz*fz)/2+3*fr*f/(2*R)+3*fr*fr/(2*P)-Af/(2*P*R**3)
    ck(2*av(T*u-2*c*D/(n*R**3))-b*q1)
    ck(2*av(T*v-d*D/(n*R**3))-b*q2)
    Xf,Xg=s.symbols("Xf Xg")
    ck(av((-(Xf*c+Xg*d/2)/n-hp)*(v*c-u*d/2)/n)/3+b*(Xf+P*f)/(8*P))
    print("general phase, two strength quadratures and cubic stream OK",flush=True)


if __name__=='__main__':
    angular_check()
