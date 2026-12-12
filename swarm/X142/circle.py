"""Circular outer boundary. Exploratory direct recurrence and phase Hessian.
Inputs n,q: q is hyperbolic boundary radius, tanh q = 1/aspect.
"""
import numpy as np
from scipy.special import hyp2f1

def radial(n,m,q):
    """Return unweighted 2F1 and log-derivative of tanh(q/2)^m times 2F1."""
    S=np.sinh(q)
    u=-np.sinh(q/2)**2
    a,b,c=.5-n,.5+n,1+m
    F=hyp2f1(a,b,c,u)
    r=m/S - (S/2)*(a*b/c)*hyp2f1(a+1,b+1,c+1,u)/F
    return F,r

def coeffs(n,Q,M):
    m=np.arange(M+3)
    C,S=np.cosh(Q),np.sinh(Q)
    F,r=radial(n,m,Q)
    beta=n*n-.5
    a=beta*C-S*r
    d=(C*r-beta*S+m/S)/2
    u=d-m/S
    # real part even, imaginary odd represented via c_m cos m and i c_m sin m
    c=np.zeros((2,len(m)))
    c[:,1]=1
    c[0,0]=-d[1]/a[0]
    c[:,2]=(-a[1]*c[:,1]-2*u[0]*c[:,0])/d[2]
    for j in range(2,M+2):
        c[:,j+1]=(-a[j]*c[:,j]-u[j-1]*c[:,j-1])/d[j+1]
    g=C*c[:,:-1]-(S/2)*(np.roll(c,1,axis=1)[:,:-1]+c[:,1:])
    g[:,1]-=(S/2)*c[:,0]
    g[:,0]=C*c[:,0]-(S/2)*c[:,1]
    g[1,0]=0
    return g,c,d

class Circle:
    def __init__(self,n,Q,M):
        self.n,self.Q,self.M=n,Q,M
        g,c,d=coeffs(n,Q,M)
        self.g=g[:,:M+1]
        self.m=m=np.arange(M+1)
        self.t=np.tanh(Q/2)
        self.C=np.cosh(Q)
        self.F=[radial(nn,m,Q)[0] for nn in (n-1,n+1)]

    def rows(self,q):
        q=np.asarray(q)[...,None]
        m=self.m
        t=np.tanh(q/2)/self.t
        C,S=np.cosh(q),np.sinh(q)
        u=t**m
        pairs=[]
        for k,nn in enumerate((self.n-1,self.n+1)):
            F,r=radial(nn,m,q)
            y=u*(F/self.F[k])
            pairs.append([y,y*r,(nn**2-.25+m*m/(S*S)-r*C/S)*y])
        # W vanishes at Q, its ratio to C(Q)-C(q) has phase gradient radial zero at Q?
        return np.asarray(pairs[0])-np.asarray(pairs[1])

    def jets(self,q,a):
        W=self.rows(q)
        m=self.m
        phase=np.asarray(a)[...,None]*m
        cos,sin=np.cos(phase),np.sin(phase)
        v=cos*self.g[0]+1j*sin*self.g[1]
        va=m*(-sin*self.g[0]+1j*cos*self.g[1])
        J=np.array([v*W[0],v*W[1],va*W[0],v*W[2],va*W[1],-v*m*m*W[0]])
        return J.sum(axis=-1),np.abs(J).sum(axis=-1)
    def grid(self,q,N):
        W=self.rows(q)
        m=self.m
        g0,g1=self.g
        def ir(v):
            return np.fft.irfft(v,n=N,axis=-1)[...,:N//2+1]*(N/2)
        k=g0.copy()
        k[0]*=2
        return np.array([ir(w*k*(1j*m)**p) + 1j*ir(-1j*w*g1*(1j*m)**p) for w,p in
                         ((W[0],0),(W[1],0),(W[0],1),(W[2],0),(W[1],1),(W[0],2))]), \
              (np.abs(W[0]) @ np.abs(self.g).sum(axis=0))

def phasegrad(j):
    f,x,y,xx,xy,yy=j
    u=np.conj(f)
    return (u*x).imag,(u*y).imag,(u*xx).imag,(u*xy).imag,(u*yy).imag

def search(n,Q,M=None,spacing=50):
    from scipy.optimize import root
    if M is None:
        M=round(60+(n*n+28)*np.sinh(Q))
    C=Circle(n,Q,M)
    # regular q and angle grid
    N=2**int(np.ceil(np.log2(max(4*M,spacing*4))))
    q=np.linspace(.001,.999,spacing+1)*Q
    a=np.pi*np.arange(N//2+1)/(N//2)
    jets,sc=C.grid(q,N)
    if not (np.isfinite(jets).all() and np.isfinite(sc).all()):
        raise ArithmeticError((n,Q,'invalid'))
    gx,gy,gxx,gxy,gyy=phasegrad(jets)
    def changes(g):
        lo=np.minimum(g[:-1],g[1:])
        hi=np.maximum(g[:-1],g[1:])
        return (np.minimum(lo[:,:-1],lo[:,1:])<=0)&(np.maximum(hi[:,:-1],hi[:,1:])>=0)
    candid=changes(gx)&changes(gy)&(np.abs(jets[0,:-1,:-1])>1e-9*sc[:-1,None])
    found=[]
    for i,j in zip(*np.where(candid)):
        def f(z,hess=False):
            if z[0]<=0 or z[0]>=Q:
                return np.array([1.,1.])
            v,s=C.jets(z[0],z[1])
            f,x,y,xx,xy,yy=v
            g1,g2,l,m,r=phasegrad(v)
            w=(x*np.conj(y)).imag
            if hess:
                return np.array([[l,m+w],[m-w,r]])/(abs(f)**2)
            return np.array([g1,g2])/(abs(f)**2)
        sol=root(f,[(q[i]+q[i+1])/2,(a[j]+a[j+1])/2])
        x,y=sol.x
        if not sol.success or not 0<x<Q-1e-5 or abs(sol.fun).max()>1e-6:
            continue
        y=np.arccos(np.cos(y))
        if any(abs(xx-x)+abs(yy-y)<1e-6 for xx,yy,*_ in found):
            continue
        v,s=C.jets(x,y)
        if abs(v[0])<1e-9*s[0]: continue
        h=f([x,y],True)
        ev=np.linalg.eigvalsh((h+h.T)/2)
        found.append((x,y,ev[0],ev[1],np.angle(v[0]),abs(v[0])/s[0]))
    return C,found

if __name__=='__main__':
    import sys
    args=[(2,.6),(2,1.7),(2,3.5),(3,.8),(3,1.2),(3,2),(4,1.0),(5,.5),(8,.1)] if len(sys.argv)==1 else [(int(sys.argv[1]),float(sys.argv[2]))]
    for n,Q in args:
        C,found=search(n,Q,spacing=120)
        print(n,Q,"M",C.M,"tail",np.max(abs(C.g[:,-1]))/np.max(abs(C.g)),"critical",len(found))
        for row in found:
            print('  '+' '.join("%.7g"%x for x in row))
