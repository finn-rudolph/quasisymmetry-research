"""Ball test of a pole of the regular-axis mismatch at positive shear."""
from flint import arb,acb,arb_series as series,ctx
import flint

def check(b,why):
    if not b:
        print("INCONCLUSIVE",why)
        raise SystemExit(3)

def energy(u,e):
    def g(x,analytic):
        y=x*(1+e*(x-u))**2
        return (y-2)/(1+y)**2
    def h(x,analytic):
        b=1+e*(x-u)
        y=x*b**2
        return -2*x*b*e*(5-y)/(1+y)**3
    return acb.integral(g,0,u).real, ((u-2)/(1+u)**2+acb.integral(h,0,u).real)

def root(e):
    u=arb(16)
    for i in range(10):
        v,w=energy(u,e)
        if abs(v)<arb(2)**(36-ctx.prec):
            break
        u=(u-v/w).mid()
    d=arb(2)**(64-ctx.prec)
    check(energy(u-d,e)[0]<0 and energy(u+d,e)[0]>0,"energy bracket")
    return u+arb(0,d)

def FV(r,b,f,j,k):
    """Equation (4) in matching.md."""
    A=1+(r*k)**2
    l=b-k
    F=r*f*f*l*l/A
    V=f*f*(j*j*l*l/r+2*(l-r*r*b*k*k)*b.derivative()/A
           -4*r*b*l*k*k/(A*A)-4*r*b*b*k*k/A+2*b*(2*l/A-b)*f.derivative()/f)
    return F,V

def compatibility(u,e,d,y0,y1):
    r=series([u.sqrt(),1])
    b=1+e*(r*r-u)
    l=b-1
    A=1+r*r
    f=1/(1+r*r*b*b)
    p=r*r*b*b.derivative()*f*f
    E=(r*f*f*(r*r*b*b-2)).integral()
    Xp=-(E/r+r*f)/(r*r*b*b*f*f)
    P=r*r-r*Xp
    Zbp=Xp-P.derivative()
    Jb=2*r
    Ub=2*r*b*P-r*r*b*Jb
    Wb=b*Ub
    Zrb=b*P+r*b*Zbp
    # Wave Taylor series about r=a, for y=rY and y'
    F,V=FV(r,b,f,1,2)
    y=[arb(y0),arb(y1)]
    for m in range(d+5):
        h=sum(V[m-i]*y[i] for i in range(m+1))
        h-=(m+1)*sum(i*F[m+2-i]*y[i] for i in range(1,m+2))
        y.append(h/((m+2)*(m+1)*F[0]))
    y=series(y)
    Y=y/r
    Zw=((1+2*r*r*b)*y.derivative()-4*r*b*y)/(1+4*r*r)
    R=Y-Zw
    T=b*Y-(b-2)*Zw
    L=(b-2)*Y-b*Zw
    Jw=Y.derivative()+R/r
    Uw=r*(T+b*R)-r*r*b*Jw
    Ww=(b-2)*Uw
    Zrw=L+r*b*Zw.derivative()
    # Mixed products and tangential elimination with zero radial displacement
    Js=R+r*Jw+((Xp+Zbp)*R+P*(Y.derivative()+Zw.derivative()))/r
    Ws=2*R+2*b*P*(T-L)-Wb*Jw-Ww*Jb
    Us=P*(T-L)-Ub*Jw-Uw*Jb
    Zs=b*P*(Y.derivative()+Zw.derivative())+L*Xp+T*Zbp-Zrb*Jw-Zrw*Jb
    z=r*((1+r*r*b)*Js-Ws+l*Us)/(2*A)
    J=Js-2*z/r
    U=f*(Us-2*r*(l+b)*z-r*r*b*J)
    Zi=f*(Zs-b*z+r*b*z.derivative())
    source=f*l*(-2*Zi-U.derivative())-p*J
    F,V=FV(r,b,f,2,1)
    check(source.prec>d and F.prec>d+2 and V.prec>d,"Taylor cap")
    # l here denotes lambda, which vanishes at the center exactly.
    check(0 in l[0] and 0 in F[0] and 0 in F[1] and F[2]>0,"double zero")
    check(0 in d*(d+1)*F[2]-V[0],"indicial identity")
    v=[]
    for m in range(d+1):
        h=source[m]+sum(((m+1)*i*F[m+2-i]-V[m-i])*v[i] for i in range(m))
        if m==d:
            return h
        pivot=V[0]-m*(m+1)*F[2]
        check(pivot>0,"Frobenius pivot")
        v.append(h/pivot)


def box(l,r):
    return arb(l).union(arb(r))

def continuation(e):
    """Certify the energy root over the entire real continuation."""
    n=2048
    ebox=box(-e,e)
    def energy_range(U,eps):
        dx=arb(U)/n
        S=arb(0)
        for i in range(n):
            x=box(dx*i,dx*(i+1))
            y=x*(1+eps*(x-U))**2
            S+=dx*(y-2)/(1+y)**2
        return S
    bands=[box(e*i/16,e*(i+1)/16) for i in range(-16,16)]
    a=max(energy_range(14,eps).upper() for eps in bands)
    b=min(energy_range(18,eps).lower() for eps in bands)
    print("2E upper bound at U=14",a.str(7),"lower bound at U=18",b.str(7))
    check(a<0 and b>0,"energy signs")
    dx=arb(18)/n
    U=arb(16,2)
    S=arb(0)
    for i in range(n):
        x=box(dx*i,dx*(i+1))
        b=1+ebox*(x-U)
        y=x*b*b
        S+=dx*abs(2*ebox*x*b*(5-y)/(1+y)**3)
    deriv=(U-2)/(1+U)**2-S
    print("d(2E)/dU lower bound",deriv.lower().str(7))
    check(deriv>0,"energy derivative")

def potentials(U,e):
    """At exceptional parameter, check positivity on whole disk."""
    n=2048
    h=U/n
    for i in range(n):
        x=box(i*h,(i+1)*h)
        b=1+e*(x-U)
        D=1+x*b*b
        for j,k in [(2,1),(1,2)]:
            A=1+x*k*k
            l=b-k
            rv=((j*j-4*x*b*b/(A*D))*l*l-4*x*b*l*k*k/(A*A)
                +4*x*e*((l-x*b*k*k)*D-2*x*b*b*(2*l-b*A))/(A*D))
            check(rv>0,("positive potential",j,i,rv))
    print("r V_j/f^2 positive over disk for wave and mixed modes")

def main():
    ctx.prec=320
    d=30
    ctx.cap=d+9
    e=arb(1)/(d*(d+1))
    print("python-flint",flint.__version__,"d",d,"bits",ctx.prec)
    continuation(e)
    u=root(e)
    check(14<u and u<18,"bracket")
    print("exceptional U",u.str(24))
    potentials(u,e)
    h0=compatibility(u,e,d,1,0)
    h1=compatibility(u,e,d,0,1)
    from wave import wave
    y,yp=wave(u,e)
    h=h0*y+h1*yp
    print("compatibility coefficients",h0.str(24),h1.str(24))
    print("slope required",(-h0/h1).str(16),"regular slope",(yp/y).str(16))
    print("incompatible row",h.str(16))
    check(y>0 and yp>0 and h<0,"strict signs")
    print("PASS")

if __name__=='__main__':
    main()
