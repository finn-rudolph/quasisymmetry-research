"""Independent coefficient extraction from stationary energy. Run from repo root.
All checks are identities. The lane exporter is imported only for comparison.
"""
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx

def check(cond, why):
    if not cond:
        print("INCONCLUSIVE:",why)
        raise SystemExit(3)

def hessian():
    # Trial (y/r,i z) and test (v/r,-i w), with opposite characters.
    r,j,n,b,f,p,y,t,u,z,h,v,s,w,a=sp.symbols('r j n b f p y t u z h v s w a')
    m,l=sp.symbols('bprime fprime')
    def dr(A):
        return sum(A.diff(x)*dx for x,dx in [(r,1),(y,t),(t,u),(z,h),
                     (b,m),(f,l),(p,-f*l-2*r*b*b*f*f-r**2*b*f*(b*l+f*m))])
    def form(j,n,d):
        q=j*b+n
        U=y/r
        T=v/r
        A=(t-j*z)/r+d*r
        B=(s-j*w)/r
        AB=((t-U)/r*(T-j*w)+(s-T)/r*(U-j*z)-h*(j*T-w)-a*(j*U-z))/r
        AB+=d*(T+w+r*B)
        C=1+r*r*b*b
        L=2*r*b*(b*U-q*z)+2*d*r
        M=2*r*b*(b*T-q*w)
        LM=2*((q*U-b*z)*(q*T-b*w)+(b*U-q*z)*(b*T-q*w)+d*(T+w))
        en=r*(f*f/2*(LM-L*B-M*A+2*C*A*B)-(p+f*f*C/2)*AB)
        tang=sp.cancel(en.diff(w)-dr(en.diff(a)))
        rad=sp.cancel(en.diff(v)-dr(en.diff(s)))
        return tang,rad,f*f*(L-2*C*A)/2
    def eliminate(tang,rad,trace,target):
        check(sp.cancel(tang.subs(z,target))==0,"tangential row")
        return sp.cancel(rad.subs({h:dr(target),z:target})),sp.cancel(trace.subs(z,target))
    q=j*b+n
    D=j*j+n*n*r*r
    angular,r0,S=form(j,n,0)
    check(sp.cancel(angular.diff(z)-f*f*D/r)==0,"angular pivot")
    rad,tr=eliminate(angular,r0,S,((j-r*r*b*n)*t+2*r*b*n*y)/D)
    F=r*f*f*q*q/D
    G=2*j*b*f*f*q/D
    V=dr(G)+(f*f*q*q-2*b*f*(r*(m*f+b*l)+2*b*f))/r+4*j*j*b*b*f*f/(r*D)
    check(sp.cancel(rad+dr(F*t)-V*y)==0,"radial operator")
    check(sp.cancel(tr+F*t-(G-b*b*f*f)*y)==0,"trace")
    mean= form(0,0,0)[1]
    check(sp.cancel(mean+dr((1+r*r*b*b)*f*f*t/r)-2*b*f*(m*f+b*l)*y)==0,"mean")
    bend,sb=eliminate(*form(1,0,1),t-r*r)
    check(sp.cancel(r*bend-dr(r*sb)+r*f*f*(r*r*b*b-2))==0,"stress")
    check(sp.cancel(sb+r*b*b*f*f*(t-y/r)+r*f*f*(1+r*r*b*b))==0,"bend trace")
    print("Hessian: angular pivot, scalar operator, strength, mean and bend identities agree",flush=True)

# Rational functions over Q with total differentiation along first variations.
ctx=fmpq_mpoly_ctx.get(("r","b","e","p","X","H","Y","B","y","yp"))
one=ctx.constant(1)
class Q:
    def __init__(self,n,d=one):
        if isinstance(n,int): n=ctx.constant(n)
        if d!=one:
            if not d: raise ZeroDivisionError()
            g=n.gcd(d)*d.leading_coefficient()
            n,d=n/g,d/g
        self.n,self.d=n,d
    def __neg__(self): return Q(-self.n,self.d)
    def __add__(self,a):
        if isinstance(a,int): a=Q(a)
        if not isinstance(a,Q): return NotImplemented
        if self.d==a.d: return Q(self.n+a.n,self.d)
        return Q(self.n*a.d+a.n*self.d,self.d*a.d)
    __radd__=__add__
    def __sub__(self,a): return self+(-a)
    def __rsub__(self,a): return a+(-self)
    def __mul__(self,a):
        if isinstance(a,int): a=Q(a)
        if not isinstance(a,Q): return NotImplemented
        return Q(self.n*a.n,self.d*a.d)
    __rmul__=__mul__
    def __truediv__(self,a):
        if isinstance(a,int): a=Q(a)
        if not isinstance(a,Q): return NotImplemented
        return Q(self.n*a.d,self.d*a.n)
    def __rtruediv__(self,a): return Q(a)*Q(self.d,self.n)
    def __pow__(self,i): return Q(self.n**i,self.d**i)
    def diff(self,i):
        return Q(self.n.derivative(i)*self.d-self.n*self.d.derivative(i),self.d**2)
    def limit(self):
        return Q(self.n.subs({"b":1,"e":0}),self.d.subs({"b":1,"e":0}))

r,b,e,p,X,H,Y,B,y,yp=map(Q,ctx.gens())
f=1/(1+r*r*b*b)
def dr(v):
    return sum((v.diff(i)*q for i,q in enumerate(flow) if q), Q(0)) if isinstance(v,Q) else Q(0)

def coeffs(j,n):
    # G' + remaining terms from the variational check
    q=j*b+n
    D=j*j+n*n*r*r
    F=r*f*f*q*q/D
    G=2*j*b*f*f*q/D
    V=dr(G)+(f*f*q*q-2*b*f*(r*dr(b*f)+2*b*f))/r+4*j*j*b*b*f*f/(r*D)
    return F,V
flow=[1,2*r*e,0,2*e*r**3*b*f*f]
Fw,Vw=coeffs(1,-2)
Fm,Vm=coeffs(2,-2)
flow += [-(H+f)/(r*b*b*f*f),(f*f*(r*r*b*b-2)-2*H)/r,
         (B-Y)/r,(Vw*r*Y-dr(Fw)*B)/Fw,yp,0]

# Square-free algebra in positive metric bend, wave and opposite test.
def mul(a,c):
    return [sum(a[t]*c[i^t] for t in range(i+1) if i&t==t) for i in range(len(a))]
def add(a,c,sign=1):
    return [x+sign*y for x,y in zip(a,c)]
def energy(v,vp,vpp,mixed=None):
    # Test radial v/r, tangential chosen to annul any angular correction
    # in the Hessian. Entries below are the signed amplitudes of i e_theta.
    Zb=X+r*flow[4]-r*r
    Zw=((1+2*r*r*b)*B-4*r*r*b*Y)/(1+4*r*r)
    q=(1+r*r*b)/(2*(1+r*r))
    h=-r*b/(1+r*r)
    R=[r,X,Y,0,v/r,0,0,0]
    Z=[0,Zb,Zw,0,-q*vp-h*v,0,0,0]
    Rp=[1,dr(X),dr(Y),0,vp/r-v/(r*r),0,0,0]
    Zp=[0,dr(Zb),dr(Zw),0,-q*vpp-(dr(q)+h)*vp-dr(h)*v,0,0,0]
    if mixed is not None:
        R[3],Rp[3],Z[3]=y/r,yp/r-y/(r*r),mixed
        # Zp[3] only multiplies the vanishing zeroth radial part of X_theta.
    js=[0,1,1,2,-2,-1,-1,0]
    ns=[0,0,-2,-2,2,2,0,0]
    # l = 1 + d(X_1+i X_2). Compute even the metric-test terms.
    l=[1 if i==0 else R[i-1]-Z[i-1] if i&1 else 0 for i in range(8)]
    C=[j*x-z for j,x,z in zip(js,R,Z)]
    D=[x-j*z for j,x,z in zip(js,R,Z)]
    L=[b*c+n*x for c,n,x in zip(C,ns,R)]
    T=[b*d-n*z for d,n,z in zip(D,ns,Z)]
    J=[a/r for a in mul(l,add(mul(Rp,D),mul(Zp,C)))]
    N=add(add(mul(l,l),mul(T,T)),mul(L,L),-1)
    if mixed is not None:
        K=add(mul(T,D),mul(L,C),-1)
        G=add(mul(D,D),mul(C,C),-1)
        return J[:4],N[:4],K[:4],G[:4]
    NJ=[]
    for i in range(8):
        NJ.append(N[i]-sum(J[t]*NJ[i^t] for t in range(1,i+1) if i&t==t))
    return r*(f*f*NJ[7]/2-p*J[7]),NJ,J

def local_rank(residual):
    """Determine the matched radial jet from stationarity before computing (83)."""
    def at(q):
        loc={"b":1,"H":0,"Y":1}
        return Q(q.n.subs(loc),q.d.subs(loc))
    def put(q):
        # This expression is affine in y,yp after evaluating at the crossing.
        z=Q(q.n.subs({"y":0,"yp":0}),q.d.subs({"y":0,"yp":0}))
        a,d=q.diff(8),q.diff(9)
        check(not (q-z-a*y-d*yp).n and not a.diff(8).n and not d.diff(9).n and not a.diff(9).n,
              "affine radial jet")
        return z+a*y0+d*y1
    def ratio(n,d):
        q=[]
        for i in range(4):
            q.append((n[i]-sum(d[k]*q[i^k] for k in range(1,i+1) if i&k==k))/d[0])
        return q
    y0=at(residual)/at(Vm)
    y1=(at(dr(residual))-at(dr(Vm))*y0)/at(Vm-dr(dr(Fm)))
    # For the derivative of J_m use y''=0. Its multiplier vanishes here.
    J,N,K,G=energy(0,0,0,Q(0))
    z=-r*ratio(add(N,[(b-1)*t for t in K],-1),J)[3]/(2*(1+r*r))
    J,N,K,G=energy(0,0,0,z)
    check(not ratio(add(N,[(b-1)*t for t in K],-1),J)[3].n,"tangency")
    check(not at(J[3].diff(9)).n and not put(at(J[3])).n,"Jacobian at match")
    cm=put(at(dr(J[3])))/(2*r*e)
    J,N,K,G=[[put(at(a)) for a in row] for row in [J,N,K,G]]
    # C_m/P=J'_m/b' and C_b/P=J_b, C_w/P=-J_w at this radius.
    vu=ratio(mul(J,K),N)
    Hmet=add(G,ratio(mul(K,K),N),-1)
    L=ratio(J,Hmet)
    value=cm-vu[3]+(L[1]*(-J[2]-vu[2])+L[2]*(J[1]-vu[1]))/L[0]
    x,a=r*r,2*r*r*e
    rhs=2*(16*x**3+68*x**2+18*x+a*(20*x**2-27*x-13)
           -B*(12*x**2+2*x-a*(4*x**2+15*x+1)))/(a*(a-x)*(1+x)*(1+4*x))
    check(not (value-rhs).n,"profile direction")
    print("Matched radial jet from cubic energy gives (92) identically in r,e,w",flush=True)
    # Referee extension. j=2, the primitives of the first two modes have j=1.
    U=ratio(K,J)
    quotient=cm-(U[3]+2*J[1]*U[2]+2*J[2]*U[1])/(1+x)
    gap=4*(2*x+1)*(B+3+4*x)/((1+x)*(1+4*x))
    check(not (quotient-value+gap).n,"resonant trace quotient")
    print("Exact relation between (92) and the pitch-locking quotient",flush=True)

def cubic():
    a,W,J=energy(1,0,0)
    t=energy(0,1,0)[0]
    u=energy(0,0,1)[0]
    residual=dr(t)-a-dr(dr(u))
    check(not residual.diff(3).n and not residual.diff(4).n,"pressure shift and translation")
    print("Cubic energy: after two integrations by parts, independent of p and X",flush=True)
    # At constant b and equilibrium f, take the b derivative at resonance.
    # J_m=W_m=0 fixes the particular radial coefficient y0.
    y0=-(W[3]+(1+r*r*b*b)*J[3]).limit()/2
    C=(residual.diff(1).limit()-Vm.diff(1).limit()*y0)/f.limit()
    x=r*r
    A=1+x
    L=(B-Y)/r
    target=(4*(x*(6*x+1)*L-4*r*(2*x*x+7*x+2)*Y)/(A**2*(1+4*x))
            +4*x*H*((3*x-1)*L-4*A*(x+2)*Y/r)/(A*(1+4*x)))
    check(not (C-target).n,"limiting resonant coefficient")
    print("Constant-pitch derivative including the J=W=0 correction gives (7)",flush=True)
    local_rank(residual)
    # Only now read the lane's matrix. b=1+e(r^2-U), H=E/r^2.
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    from radial import coefficients
    d=(b-1)/e
    M=coefficients(x,x-d,e)
    state=[Y,B,H*Y,H*B]
    for i,g in enumerate(state):
        check(not (sum(M.get((i,k),0)*v for k,v in enumerate(state))-r*d*dr(g)).n,("wave",i))
    check(not (M[4,5]-1).n,"momentum")
    check(not (M[5,4]-A*r*Vm/(e*f)**2).n,"potential")
    check(not (M[5,5]-2*x-d+r*d*dr(Fm)/Fm).n,"momentum drift")
    v=sum(M[5,k]*g for k,g in enumerate(state))
    check(not (v+A*r*residual/(e*f)**2).n,"mixed row")
    print("Exact rational identity for (52) in independent r,b,e,H,Y,B")
    print("PASS")
if __name__=='__main__':
    hessian()
    cubic()
