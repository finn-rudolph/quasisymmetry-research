"""Algebra checks for the action and continuation identities. Exact SymPy."""
import sympy as s

def vector(prefix):
    return s.Matrix(s.symbols(prefix+"0:3"))

def zero(x):
    assert s.cancel(x)==0, s.cancel(x)

def check_variation():
    # At one point choose V vertical. The two spatial columns and all
    # symmetric second derivatives of the local immersion are arbitrary.
    ep,r=s.symbols("ep r",nonzero=True)
    col=[s.Matrix([0,0,r]),vector('X'),vector('Y')]
    d2={(i,j):vector("q%d%d_"%(i,j)) for i in range(3) for j in range(i,3)}
    V=col[0]
    X=s.Matrix.hstack(*col)
    dX=[s.Matrix.hstack(*(d2[min(i,j),max(i,j)] for i in range(3)))
        for j in range(3)]
    h=V.dot(V)
    B=col[1:]
    b=s.Matrix([Z.dot(V)/(ep**2*h) for Z in B])
    W=s.Matrix.hstack(*B)-ep**2*V*b.T
    g=W.T*W/(ep**2*h)
    jac=X.det()
    inv=X.inv()
    def variation(d):
        dv=d[:,0]
        loglen=V.dot(dv)/h
        db=(d[:,1:].T*V+X[:,1:].T*dv)/(ep**2*h)-2*b*loglen
        dmu=(inv*d).trace()-2*loglen
        return db,dmu,loglen/ep
    bgrad,mugrad,Fgrad=zip(*(variation(d) for d in dX))
    v=s.Symbol('v')
    eta=s.Matrix(s.symbols('a0:2'))
    vg=vector("g")
    eg=[s.Matrix(s.symbols(f'e{j}_0:2')) for j in range(3)]
    displ=[]
    for j in range(3):
        dW=dX[j][:,1:]-ep**2*(dX[j][:,0]*b.T+V*bgrad[j].T)
        displ.append(ep**2*(vg[j]*V+v*dX[j][:,0])+dW*eta+W*eg[j])
    db,dmu,dF=variation(s.Matrix.hstack(*displ))
    def D(vals,i):
        return vals[i+1]-ep**2*b[i]*vals[0]
    for i in range(2):
        zero(db[i]-D(vg,i)-(g*eg[0])[i]-ep**2*v*bgrad[0][i]
             -sum((D(bgrad,j)[i]-D(bgrad,i)[j])*eta[j] for j in range(2)))
    zero(dmu+ep**2*vg[0]-ep**2*v*mugrad[0]
         -sum(D(eg,i)[i]+(D(mugrad,i)+ep**2*bgrad[0][i])*eta[i] for i in range(2)))
    zero(dF-ep*vg[0]-ep**2*v*Fgrad[0]
         -sum((D(Fgrad,i)-ep*bgrad[0][i])*eta[i] for i in range(2)))
    # The horizontal curl identity needs T b=0. Subtract its off-shell error.
    WT=dX[0][:,1:]-ep**2*(dX[0][:,0]*b.T+V*bgrad[0].T)
    skew=WT[:,0].dot(W[:,1])-WT[:,1].dot(W[:,0])
    zero(skew/(h*ep**2)-bgrad[1][1]+bgrad[2][0]
         -ep**2*(b[1]*bgrad[0][0]-b[0]*bgrad[0][1]))
    print("variation (6) and horizontal curl identity passed")

def check_radial():
    r,l,beta,w,eta,rho=s.symbols('r l beta w eta rho',nonzero=True)
    V=s.Matrix([0,0,r])
    W=s.Matrix([l,0,0])
    N=s.Matrix([0,-1,0])
    vt,vs,xss=map(vector,('vt','vs','ss'))
    wt,ws,et,es,pt,ps=s.symbols('wt ws et es pt ps')
    def der(vd,sd,wd,ed,pd):
        bd=(vd.dot(W)+V.dot(sd-beta*vd))/r**2
        Wd=sd-bd*V-beta*vd
        Nd=(Wd.cross(V)+W.cross(vd))/(l*r)-N*(Wd.dot(W)/l**2+vd.dot(V)/r**2)
        return wd*V+w*vd+ed*W+eta*Wd+pd*N+rho*Nd,bd,Wd
    xt,bt,Wt=der(vt,vs,wt,et,pt)
    xs,bs,Ws=der(vs,xss,ws,es,ps)
    br=(xt.dot(W)+V.dot(xs-beta*xt))/r**2
    zero(br-ws+beta*wt-w*bt-l**2*et/r**2+2*rho*N.dot(Wt)/r**2)
    print("radial identity (31) passed")

def check_core():
    t=s.Symbol('t',real=True)
    # t = tau/2 here
    D=lambda f:s.diff(f,t)/2
    c1=4*s.cos(3*t)
    c2=4*s.sin(3*t)+s.sin(5*t)
    q=-s.Rational(8,3)*s.sin(3*t)
    d1,d2=D(c1)-q,D(c2)
    a,b=D(d1),D(d2)
    c=b+2*c2
    f=2*(D(a)*(b+c)+D(d1)*d2)
    avg=s.integrate(s.expand(f),(t,0,2*s.pi))/(2*s.pi)
    zero(avg+105)
    print("mean skew coefficient",avg)

if __name__=='__main__':
    check_variation()
    check_radial()
    check_core()
