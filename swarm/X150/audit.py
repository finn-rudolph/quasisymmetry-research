"""Exact internal cross-checks of formulas and mixed radial matrix against geometry."""
from flint import fmpq as Q, fmpq_series as Series,ctx
import sympy as sp
from radial import coefficients, WV
from wave import LT,check
from pole import FV

def geometry(r0,U,e,H,Y,B,V,p):
    """Work mod bend^2 and wave^2, at a rational jet of the two first modes."""
    r=Series([r0,1])
    b=1+e*(r*r-U)
    f=1/(1+r*r*b*b)
    dp=r*r*b*b.derivative()*f*f
    E=(r*f*f*(r*r*b*b-2)).integral()+H*r0*r0
    xp=-(E/r+r*f)/(r*r*b*b*f*f)
    X=xp.integral()+3
    Zb=X+r*xp-r*r
    fw,vw=FV(r,b,f,1,2)
    y2=(vw[0]*r0*Y-fw[1]*B)/fw[0]
    y3=(vw[1]*r0*Y+vw[0]*B-2*fw[1]*y2-2*fw[2]*B)/fw[0]
    y=Series([r0*Y,B,y2/2,y3/6],prec=4)
    YY=y/r
    Zw=((1+2*r*r*b)*y.derivative()-4*r*b*y)/(1+4*r*r)
    z=[Y,B,H*Y,H*B,V,p]
    M=coefficients(r0*r0,U,e)
    rhs=[sum(v*z[l] for (k,l),v in M.items() if k==i) for i in range(6)]
    d=r0*r0-U
    for a,h in zip([YY,y.derivative(),E*YY/r**2,E*y.derivative()/r**2],rhs[:4]):
        check(d*r0*a[1]==h,"first-order block")
    check(rhs[4]==p,"momentum")
    v=Series([V,p/(d*r0),(rhs[5]-(2*r0*r0+d)*p)/(2*d*d*r0*r0)],prec=3)
    # Position in polar frame (R, i T). Index ordering (mean,bend,wave,mixed).
    R=[r,X,YY,v/r]
    j=[0,1,1,2]
    n=[0,0,-2,-2]
    zero=Series([Q(0)])
    def mul(a,c):
        return [sum(a[k]*c[i-k] for k in range(4) if i&k==k) for i in range(4)]
    def add(a,c,sign=1):
        return [v+sign*w for v,w in zip(a,c)]
    def divJ(a,D):
        out=[]
        for i in range(4):
            out.append((a[i]-sum(D[i-k]*out[k] for k in range(i) if i&k==k))/D[0])
        return [f*d for d in out]
    metric=[1+zero,r,zero,YY-Zw]
    def data(Z):
        T=[zero,Zb,Zw,Z]
        A=[X.derivative() for X in R]
        C=[X.derivative() for X in T]
        # X_theta=(i D,G), DX=(i L,P,metric)
        D=[j[i]*R[i]-T[i] for i in range(4)]
        G=[R[i]-j[i]*T[i] for i in range(4)]
        L=[b*D[i]+n[i]*R[i] for i in range(4)]
        P=[b*G[i]-n[i]*T[i] for i in range(4)]
        # The C[3] entry here only multiplies D[0], identically zero.
        J=[d/r for d in mul(metric,add(mul(A,G),mul(C[:3]+[zero],D)))]
        W=divJ(add(mul(metric,metric),add(mul(P,P),mul(L,L),-1)),J)
        Uc=divJ(add(mul(P,G),mul(L,D),-1),J)
        Zi=divJ(add(mul(A,L),mul(C,P)),J)
        return J,W,Uc,Zi
    J,W,Uc,Zi=data(zero)
    Z=-(W[3]-(b-1)*Uc[3])*r/(2*f*(1+r*r))
    J,W,Uc,Zi=data(Z)
    for i in range(4):
        q=j[i]*b+n[i]
        tan=q*Uc[i]-j[i]*W[i]
        res=f*(-q*Zi[i]-W[i].derivative()+b.derivative()*Uc[i])-dp*J[i]
        check(tan.prec>=2 and tan[0]==tan[1]==0,("tangent",i,tan.prec,tan[0],tan[1],Z.prec))
        check(res.prec>0 and res[0]==0,("radial",i,r0,Y,B,H,V,p,res[0]))

def formulas():
    r,b,k,j,e,s,h,p,f,x=sp.symbols('r b k j e s h p f x')
    A=1+r**2*k**2
    D=1+r**2*b**2
    g=b-k
    def v(bp,logf):
        return j**2*g**2/r+2*(g-r*r*b*k*k)*bp/A-4*r*b*g*k*k/A**2-4*r*b*b*k*k/A+2*b*(2*g/A-b)*logf
    def ident(expr):
        check(sp.cancel(expr)==0,"symbolic identity")
    ident(WV(j,k,r*r,b,e)-r*v(2*r*e,-2*r*b*(b+2*r**2*e)/D))
    L,T=LT(x,(1+e*x-b)/e,e)
    G=(b-2)**2/((1+x*b**2)**2*(1+4*x))
    ident(L-(G.diff(x)+e*G.diff(b))/G)
    ident(T-(WV(1,2,x,b,e)*(1+4*x)/(b-2)**2-1-2*x*L)/(4*x))
    print("General identities for (18) and wave transfer agree")
    P0=(-p/f**2-2*r*b*b-r*r*b*h)/D
    rhs=((j**2/r-4*r*b**2/(A*D))*g**2-4*r*b*k**2*g/A**2
         +2*(1+r*r*b*k)*h*g/(A*D)+2*b*(b-2*g/A)*p/(D*f**2))
    ident(sp.together(v(h,P0)-rhs))
    print("General shear and pressure formula (62) agrees")
    V=v(h,P0).subs({j:2,k:1})
    A=1+r*r
    ident(V-((b-1)*((4/r-4*r*b*b/(A*D))*(b-1)-4*r*b/A**2+2*(1+r*r*b)*h/(A*D))+2*b*(b-2*(b-1)/A)*p/(D*f**2)))
    c={b:1+e*s,h:e*h,p:2*e*r*f*f*s/A}
    ident(V.subs(c).diff(e).subs(e,0))
    ident(P0.subs(c).diff(e).subs(e,0)+r**2*h/A+6*r*s/A**2)
    print("Pressure substitution (40) and tuning coefficient (9) agree")
    # Mixed derivative at b=1, J_p=J_p'=0 and v=0. h=b', u=v'.
    u,C=sp.symbols("u C")
    z=u/2
    delta_U=-2*r*f*z
    F2=r*f**2*h**2/A
    V0=V.subs(b,1)*f**2
    du=-f*h*C/(2*F2-V0)
    jac=(2-r*h)*u/(A*f)
    angle=-h*delta_U/(f**2*A)
    ident((jac+angle).subs(u,du)/h+C/(r*f**2*h**2-p))
    print("Mixed derivative (24) includes the angular cancellation")

if __name__=='__main__':
    ctx.cap=8
    formulas()
    for r,U,e in [(Q(1,5),Q(12),-Q(1,40)),(Q(7,3),Q(17),Q(1,930)),(Q(9,2),Q(15),-Q(1,1200))]:
        for Y,B in [(1,0),(0,1)]:
            for H in (0,1):
                for v,p in [(0,0),(1,0),(0,1)]:
                    geometry(r,U,e,Q(H),Q(Y),Q(B),Q(v),Q(p))
    print("36 exact rational probes of matrix (52) by the determinant, dot products and full force agree")
    print("PASS")
