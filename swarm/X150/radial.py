"""Taylor transfer of the original mixed crossing. x=r^2, U=a^2."""
from flint import arb,acb,arb_series as series,ctx
from tails import majorant,tail_bounds
from wave import wave, check
from pole import root

class Jet:
    """Value, D(value), D^2(value) for D=r d/dr."""
    def __init__(self,a,b=0,c=0):
        self.a=a
        self.b=b
        self.c=c
    def __add__(self,g):
        if isinstance(g,Jet):
            return Jet(self.a+g.a,self.b+g.b,self.c+g.c)
        return Jet(self.a+g,self.b,self.c)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.a,-self.b,-self.c)
    def __sub__(self,g):
        return self+(-g)
    def __rsub__(self,g):
        return (-self)+g
    def __mul__(self,g):
        if isinstance(g,Jet):
            return Jet(self.a*g.a,self.b*g.a+self.a*g.b,self.c*g.a+2*self.b*g.b+self.a*g.c)
        return Jet(self.a*g,self.b*g,self.c*g)
    __rmul__=__mul__
    def inv(self):
        a=1/self.a
        return Jet(a,-self.b*a*a,(2*self.b*self.b*a-self.c)*a*a)
    def __truediv__(self,g):
        return self*(g.inv() if isinstance(g,Jet) else 1/g)
    def d(self):
        # at most one further derivative used
        return Jet(self.b,self.c)

def WV(j,k,x,b,e):
    D=1+x*b*b
    A=1+x*k*k
    l=b-k
    return ((j*j-4*x*b*b/(A*D))*l*l-4*x*b*l*k*k/(A*A)
            +4*x*e*((l-x*b*k*k)*D-2*x*b*b*(2*l-b*A))/(A*D))

def coefficients(X,U,e):
    """Matrix of 2x(x-U) d/dx on (Y,B,HY,HB,v,(x-U)Dv)."""
    x=Jet(X,2*X,4*X)
    b=1+(x-U)*e
    l=b-1
    g=b-2
    A=1+x
    D=1+x*b*b
    f=D.inv()
    M=1+4*x
    W=WV(1,2,x,b,e)
    wy=M*W/(g*g)
    wb=-1+2*D.d()/D-2*b.d()/g+M.d()/M
    h=f*f*(D-3)
    def rR(y,t,H0):
        # H=E/x, Y=ywave/r, B=ywave'
        Y=Jet(y,t-y,wy.a*y+wb.a*t-t+y)
        dt=wy.a*y+wb.a*t
        B=Jet(t,dt,wy.b*y+wy.a*(t-y)+wb.b*t+wb.a*dt)
        H=Jet(H0,h.a-2*H0,h.b-2*(h.a-2*H0))
        P=x+(D+H*D*D)/(b*b)
        T0=x-P
        U0=2*b*P-2*x*b
        W0=b*U0
        Z0=b*(x-P.d())
        z=((1+2*x*b)*B-4*x*b*Y)/M
        R=Y-z
        T=b*Y-g*z
        L=g*Y-b*z
        J1=B-z
        U1=T+b*R-b*J1
        W1=g*U1
        Z1=L+b*z.d()
        Js=x*(R+J1)+(2*T0-P.d())*R+P*(B-Y+z.d())
        Ws=2*R+2*b*P*(T-L)-W0*J1-2*x*W1
        Us=P*(T-L)-U0*J1-2*x*U1
        Zs=b*P*(B-Y+z.d())+L*T0+T*(T0-P.d())-Z0*J1-2*x*Z1
        rz=((1+x*b)*Js-x*Ws+x*l*Us)/(2*A)
        J=Js-2*rz
        u=f*(Us-2*(l+b)*rz-b*J)
        Zi=f*(Zs-2*b*rz+b*rz.d())
        return (f*l*(-2*Zi-u.d())-2*x*b*f*f*J*e).a
    R0=rR(1,0,0)
    R1=rR(0,1,0)
    R2=rR(1,0,1)-R0
    R3=rR(0,1,1)-R1
    d=X-U
    wy,wb,h=wy.a,wb.a,h.a
    return {
        (0,0):-d,(0,1):d,(1,0):d*wy,(1,1):d*wb,
        (2,0):d*h,(2,2):-3*d,(2,3):d,
        (3,1):d*h,(3,2):d*wy,(3,3):d*(wb-2),
        (4,5):1+0*X,
        **{(5,i):-A.a*D.a*D.a*ri/(e*e) for i,ri in enumerate([R0,R1,R2,R3])},
        (5,4):A.a*WV(2,1,x,b,e).a/(e*e),
        (5,5):-2*X+d*(2*D.b/D.a+A.b/A.a)
    }

def pencil(X,U,e,N):
    mm=coefficients(series([X,1]),U,e)
    check(all(f.prec>=N for f in mm.values()),"matrix series precision")
    return {ij:[f[k] for k in range(N)] for ij,f in mm.items()}

def step(X,U,e,h,N,state,mm,endpoint=0,hom=False,bounds=None):
    """endpoint=-1 axis, 1 crossing, 0 ordinary."""
    Q0=2*X*(X-U)
    Q1=4*X-2*U
    if endpoint<0:
        start=[0]*6 if hom else [1,1,-1,-1,0,0]
    elif endpoint>0:
        start=state[:4]+[arb(0),arb(0)]
        start[4]=-sum(mm[5,i][0]*start[i] for i in range(4))/mm[5,4][0]
    else:
        start=state
    out=[[arb(x)] for x in start]
    ix=range(4 if hom else 0,6)
    mats=[(i,j,m) for (i,j),m in mm.items() if j in ix]
    def add(col):
        for i in range(6):
            out[i].append(col[i])
    for k in range(1,N):
        n=k if endpoint else k-1
        col=[arb(0)]*6
        for i in ix:
            if not endpoint:
                col[i]=-n*Q1*out[i][n]
            if n>0:
                col[i]-=2*(n-1)*out[i][n-1]
        for i,j,Mij in mats:
            y=out[j]
            col[i]+=sum(Mij[n-a]*y[a] for a in range(k))
        if not endpoint:
            for i in ix:
                col[i]/=k*Q0
        else:
            t=k*Q1
            for j in [0,2,4]:
                if j not in ix:
                    continue
                if endpoint<0 and j==4 and k==1:
                    check(0 in col[4] and 0 in (col[5]+sum(mm[5,i][0]*col[i] for i in range(4))),"free axis data")
                    col[4],col[5]=(arb(1),-2*U) if hom else (arb(0),arb(0))
                    break
                a,b,c,d=t-mm[j,j][0] if (j,j) in mm else t,-mm[j,j+1][0],-mm[j+1,j][0],t-mm[j+1,j+1][0]
                v=col[j]
                w=col[j+1]
                for i in range(j):
                    if (j,i) in mm:
                        v+=mm[j,i][0]*col[i]
                    if (j+1,i) in mm:
                        w+=mm[j+1,i][0]*col[i]
                det=a*d-b*c
                col[j]=(d*v-b*w)/det
                col[j+1]=(a*w-c*v)/det
        add(col)
    def ev(y):
        v=arb(0)
        for yi in reversed(y):
            v=h*v+yi
        return v
    val=[ev(y) for y in out]
    if bounds is not None:
        err=tail_bounds(bounds,Q0,Q1,N,out,endpoint)
        return [v+arb(0,w) for v,w in zip(val,err)]
    return val

def mismatch(e,N=86,rate=6):
    U=root(e)
    check(8<U<18,"stress continuation bracket")
    ctx.cap=N+6
    xm=U/2
    x=arb(0)
    si=sw=None
    for n in range(200):
        h=min((x+arb(1)/5)/rate,xm-x)
        if n: h=min(h,x/5)
        mm=pencil(x,U,e,N)
        bounds=majorant(coefficients,x,U,e,h,N,mm)
        si=step(x,U,e,h,N,si,mm,-1 if n==0 else 0,bounds=bounds)
        sw=step(x,U,e,h,N,sw,mm,-1 if n==0 else 0,True,bounds)
        if h.contains(xm-x):
            break
        x+=h
    else:
        check(False,"step limit")
    y,u=wave(U,e,max(88,N))
    so=[y/U.sqrt(),u,arb(0),arb(0)]
    x=U
    for n in range(200):
        h=min((x+arb(1)/5)/rate,x-xm)
        if n: h=min(h,(U-x)/5)
        mm=pencil(x,U,e,N)
        bounds=majorant(coefficients,x,U,e,h,N,mm)
        so=step(x,U,e,-h,N,so,mm,1 if n==0 else 0,bounds=bounds)
        if h.contains(x-xm):
            break
        x-=h
    else:
        check(False,"step limit")
    check(0 in (si[0]-so[0]) and 0 in (si[1]-so[1]), "wave enclosures disagree")
    return U,sw[4]*(so[5]-si[5])-sw[5]*(so[4]-si[4]),si[:2],so[:2]

if __name__=='__main__':
    import flint
    ctx.prec=512
    print("python-flint",flint.__version__,"bits",ctx.prec)
    for d,N in [(40,68),(65,68),(160,68),(400,68),(950,94),(1024,94),(1296,108),(1444,108),(1600,108)]:
        U,match,s,t=mismatch(-1/arb(d),N=N)
        print("d",d,"N",N,"U",U.str(10),"det",match.str(16),"wave disagreement",abs(t[0]-s[0]).str(5),flush=True)
        check(match>0 or match<0,"determinant sign")
    print("PASS")
