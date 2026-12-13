"""Local variation density at a negative-shear match, b(a)=1 and E(a)=0."""
import sympy as S
from radial import WV

def formulas():
    x,B,w,b,H,Y=S.symbols('x B w b H Y')
    D=1+x*b*b
    A=1+x
    e=B/(2*x)
    M=1+4*x
    g=b-2
    l=b-1
    at={b:1,H:0,Y:1}
    dotw=(M*WV(1,2,x,b,e)*Y/g**2+(-1+4*x*b*(b+B)/D-2*B/g+8*x/M)*w).subs(at)
    def dp(t):
        return S.factor((2*x*t.diff(x)+B*t.diff(b)+(w-1)*t.diff(Y)
                    +(x-2)/A**2*t.diff(H)+dotw*t.diff(w)).subs(at))
    def here(t):
        return S.factor(t.subs(at))
    P=x+(D+H*D**2)/b**2
    z=((1+2*x*b)*w-4*x*b*Y)/M
    R,T,L=Y-z,b*Y-g*z,g*Y-b*z
    U0=2*b*(P-x)
    W0=b*U0
    J1=w-z
    U1=T+b*R-b*J1
    W1=g*U1
    Us=P*(T-L)-U0*J1-2*x*U1
    Ws=2*R+2*b*P*(T-L)-W0*J1-2*x*W1
    dP,dz,dUs,dWs=map(dp,[P,z,Us,Ws])
    P,z,R,T,L,U0,U1,W0,W1,J1,Us,Ws=map(here,[P,z,R,T,L,U0,U1,W0,W1,J1,Us,Ws])
    T0=x-P
    Js=x*(R+J1)+(2*T0-dP)*R+P*(w-1+dz)
    Zs=P*(w-1+dz)+L*T0+T*(T0-dP)-(x-dP)*J1-2*x*(L+dz)
    y=-Ws/2
    dy=(-dWs-2*B*y+B*(Js+Us))/(2-B)
    t=(Js+dy)/2
    um=Us+2*y-2*t
    C=S.factor(-2*(Zs-2*t)-dUs-2*B*y-2*dy+4*B*t+2*x*(1+B)*um/A)
    jUm=(um+U0*J1+2*x*U1)/A-x*(U0*W1+U1*W0+2*x*W1+J1*W0)/A**2+2*x**2*W0*W1/A**3
    Lb=-A/x*(U0-2*x*U0/A+x*x*W0/A**2)
    Lw=-A/x*(2*R-J1-2*x*U1/A+x*x*W1/A**2)
    Hb=2-(U0+2*x)/A+x*W0/A**2
    Hw=-J1-(x*U1+x*J1)/A+x*x*W1/A**2
    test=S.factor(-C/(B*(B-x))-jUm+Lb*Hw+x*Lw*Hb)
    return x,B,w,C,test

def signs():
    from pole import box,check
    from flint import arb,ctx
    ctx.prec=128
    def test(r,b,e):
        x=r*r
        B=2*e*x
        if not x<8:
            if not (16*x**3+68*x**2+18*x+B*(20*x**2-27*x-13)
                  -(5+2*r)*(12*x**2+2*x-B*(4*x**2+15*x+1))>0):
                return False
        g=b-2
        d=1+x*b*b
        M=1+4*x
        w=5+2*r
        a=M*WV(1,2,x,b,e)/(g*g)
        h=4*x*b*(b+B)/d-2*B/g+8*x/M
        return w*w+2*r-a-h*w>0
    def go(a,b,c,d,e,f,depth):
        r=box(a,b)
        t=box(c,d)
        k=box(e,f)
        B=1-k*(1-t)*(arb(18)-r*r)
        if test(r,B,k):
            return 1
        check(depth<36,(r,t,k,B))
        if depth%3==0:
            h=(a+b)/2
            return go(a,h,c,d,e,f,depth+1)+go(h,b,c,d,e,f,depth+1)
        if depth%3==1:
            h=(c+d)/2
            return go(a,b,c,h,e,f,depth+1)+go(a,b,h,d,e,f,depth+1)
        h=(e+f)/2
        return go(a,b,c,d,e,h,depth+1)+go(a,b,c,d,h,f,depth+1)
    print('boxes',go(arb(0),arb(18).sqrt(),arb(0),arb(1),-arb(1)/40,arb(0),0))

def direct(c,e,w):
    # Two nilpotent variables with one positive bend and one wave.
    from pole import FV,check
    from flint import fmpq as Q,fmpq_series as series,ctx
    ctx.cap=9
    r=series([c,1])
    b=1+e*(r*r-c*c)
    f=1/(1+b*b*r*r)
    P=r*r*b*b.derivative()*f
    E=(r*f*f*(r*r*b*b-2)).integral()
    X=(-(E/r+r*f)/(r*r*b*b*f*f)).integral()
    Z=X+r*X.derivative()-r*r
    F,V=FV(r,b,f,1,2)
    y2=(V[0]*c-F[1]*w)/F[0]
    y3=(V[1]*c+V[0]*w-2*F[1]*y2-2*F[2]*w)/F[0]
    y=series([c,w,y2/2,y3/6],prec=4)
    Y=y/r
    z=((1+2*r*r*b)*y.derivative()-4*r*b*y)/(1+4*r*r)
    zero=r*0
    metric=[1+zero,r,zero,Y-z]
    js=[0,1,1,2]
    ns=[0,0,-2,-2]
    def mul(a,d):
        return [sum(a[i]*d[j-i] for i in range(j+1) if i&j==i) for j in range(4)]
    def div(a,d):
        out=[]
        for j in range(4):
            out.append((a[j]-sum(out[i]*d[j-i] for i in range(j) if i&j==i))/d[0])
        return out
    def add(a,d,k=1):
        return [x+k*y for x,y in zip(a,d)]
    def calc(t0,t1):
        R=[r,X,Y,series([t0,t1],prec=3)/r]
        def cov(h):
            T=[zero,Z,z,h]
            A=[v.derivative() for v in R]
            B=[v.derivative() for v in T]
            D=[j*u-v for j,u,v in zip(js,R,T)]
            H=[u-j*v for j,u,v in zip(js,R,T)]
            L=[b*d+n*u for d,n,u in zip(D,ns,R)]
            K=[b*d-n*v for d,n,v in zip(H,ns,T)]
            J=[d/r for d in mul(metric,add(mul(A,H),mul(B[:3]+[zero],D)))]
            def field(M):
                return [f*v for v in div(M,J)]
            U=field(add(mul(K,H),mul(L,D),-1))
            W=field(add(mul(metric,metric),add(mul(K,K),mul(L,L),-1)))
            G=field(add(mul(H,H),mul(D,D),-1))
            Zi=field(add(mul(A,L),mul(B,K)))
            return J,U,W,G,Zi
        J,U,W,G,Zi=cov(zero)
        J,U,W,G,Zi=cov(-(W[3]-(b-1)*U[3])*r/(2*f*(1+r*r)))
        check(min(J[3].prec,W[3].prec,U[3].prec)>=2 and Zi[3].prec>0,"transfer precision")
        check((W[3]-(b-1)*U[3])[1]==0,"tangential derivative")
        C=[-j*p-u.derivative() for j,p,u in zip(js,Zi,U)]
        residual=(b[1]*C[3][0]-P[0]*J[3][1]-P[1]*J[3][0])
        cp=[v/P[0] for v in [a[0] for a in C]]
        J,U,W,G=([v[0] for v in row] for row in (J,U,W,G))
        K=add(cp,div(mul(J,U),W),-1)
        K[0]=Q(0)
        T=div(K,add(G,div(mul(U,U),W),-1))
        return J[3],residual,T[3]*(G[0]-U[0]**2/W[0])
    j0=calc(0,0)[0]
    t0=-j0/(calc(1,0)[0]-j0)
    h0=calc(t0,0)[1]
    t1=-h0/(calc(t0,1)[1]-h0)
    j,h,val=calc(t0,t1)
    check(j==0 and h==0,"crossing value and derivative")
    return val

if __name__=='__main__':
    from flint import fmpq as Q
    from pole import check
    x,B,w,C,T=formulas()
    print("r C_p/f",C)
    print("T/L0",T)
    numerator=16*x**3+68*x**2+18*x+B*(20*x**2-27*x-13)-w*(12*x**2+2*x-B*(4*x**2+15*x+1))
    check(S.cancel(T-2*numerator/(B*(B-x)*(1+x)*(1+4*x)))==0,"T formula")
    for c in (Q(8,3),Q(3),Q(17,4)):
        for e in (-Q(1,40),-Q(1,1500)):
            for u in (Q(1),Q(12)):
                value=direct(c,e,u)
                check(T.subs({x:c*c,B:2*e*c*c,w:u})==S.Rational(int(value.p),int(value.q)),"direct T")
    print("12 direct rational tests agree")
    signs()
    print("PASS")
