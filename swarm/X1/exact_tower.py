"""Exact finite-field Taylor/Fourier port of M7's local closed-line tower.

Matrices use float64 ONLY as an exact integer carrier: operands are reduced mod p,
all dot products have length <= max(2*N+8,K+1), and length*(p-1)^2 < 2**53.
No approximate divisions, FFTs, SVDs or tolerances occur in modular arithmetic.
Primes 65537 and 786433 support the power-of-two angle grid. Real mode is for
cross-checking against M7; it is not used as exact evidence.
"""
import math
import numpy as np


def harms(n, kmax=None, kmin=0):
    out = []
    for k in range(n % 2, (n if kmax is None else kmax) + 1, 2):
        if k >= kmin:
            out.append((k, 'c'))
            if k:
                out.append((k, 's'))
    return out


class Ring:
    def __init__(self, K, p):
        self.K, self.L, self.p = K, K + 1, p
        self.D = 0
        assert not p or max(K+1, 64)*(p-1)**2 < 2**53
        ii = np.arange(K + 1)
        self.idx = ii[:, None] - ii[None, :]
        self.mask = self.idx >= 0
        self.idx = np.maximum(self.idx, 0)

    def red(self, x):
        return x if not self.p else np.remainder(x, self.p)

    def scalar(self, x):
        return float(x)

    def vector(self, x):
        return x

    def is_zero(self,x):
        return not np.any(x)

    def invscalar(self, x):
        if not self.p:
            return 1.0 / x
        a = np.asarray(x)
        if a.ndim == 0:
            if int(a) % self.p == 0:
                raise ZeroDivisionError('nonunit denominator')
            return float(pow(int(a), -1, self.p))
        return np.array([self.invscalar(v) for v in a.ravel()]).reshape(a.shape)

    def mat(self, a, b):
        # Every dot product has this independently checked no-roundoff bound.
        assert not self.p or a.shape[-1]*(self.p-1)**2 < 2**53
        return self.red(a @ b)

    def toe(self, a):
        return a[..., self.idx] * self.mask

    def conv(self, a, b):
        # a,b have shape (z,L), including broadcastable z=1.
        return self.mat(self.toe(a), b[..., None])[..., 0]

    def const(self, x, tangent=None):
        c = np.zeros((1, self.L)); c[0, 0] = x
        d = None
        if tangent is not None:
            d = np.zeros((1, self.L, self.D)); d[0, 0] = tangent
        return Series(self, self.red(c), self.K, d)


class Series:
    def __init__(self, ring, c, v=None, d=None):
        self.r, self.c = ring, c
        self.v = ring.K if v is None else v
        # A constant-in-angle tangent added to an angular value must be
        # broadcast just as its value is. Otherwise a later Fourier map sees
        # a one-row tangent beside a sixteen-row value and raises a mismatch.
        if d is not None and d.shape[:-1] != c.shape:
            d = np.broadcast_to(d,c.shape+(d.shape[-1],))
        self.d = d
        self.zero = d is None and ring.is_zero(c)

    def __add__(a, b):
        if not isinstance(b, Series):
            b = a.r.const(b)
        d = b.d if a.d is None else a.d if b.d is None else a.r.red(a.d + b.d)
        return Series(a.r, a.r.red(a.c + b.c), min(a.v, b.v), d)

    __radd__ = __add__

    def __neg__(a):
        return Series(a.r, a.r.red(-a.c), a.v, None if a.d is None else a.r.red(-a.d))

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return -a + b

    def __mul__(a, b):
        if not isinstance(b, Series):
            b = a.r.red(a.r.scalar(b))
            return Series(a.r, a.r.red(a.c*b), a.v, None if a.d is None else a.r.red(a.d*b))
        r = a.r
        if a.zero or b.zero:
            shape = np.broadcast_shapes(a.c.shape, b.c.shape)
            return Series(r, np.broadcast_to((a.c if a.zero else b.c), shape), min(a.v, b.v))
        c = r.conv(a.c, b.c)
        d = None
        if b.d is not None:
            d = r.mat(r.toe(a.c), b.d)
        if a.d is not None:
            t = r.mat(r.toe(b.c), a.d)
            d = t if d is None else r.red(d + t)
        return Series(r, c, min(a.v, b.v), d)

    __rmul__ = __mul__

    def inv(a):
        r = a.r
        c = np.zeros_like(a.c); c[:, 0] = r.invscalar(a.c[:, 0])
        for k in range(1, r.L):
            # Integer sum then multiply by an already reduced inverse.
            t = r.red(np.sum(a.c[:, 1:k+1] * c[:, k-1::-1], axis=1))
            c[:, k] = r.red(-c[:, 0] * t)
        d = None
        if a.d is not None:
            d = r.red(-r.mat(r.toe(r.conv(c, c)), a.d))
        return Series(r, c, a.v, d)

    def __truediv__(a, b):
        return a * (b.inv() if isinstance(b, Series) else a.r.invscalar(b))

    def ds(a):
        r = a.r
        c = np.zeros_like(a.c); c[:, :-1] = r.red(a.c[:, 1:] * np.arange(1, r.L))
        d = None
        if a.d is not None:
            d = np.zeros_like(a.d)
            d[:, :-1] = r.red(a.d[:, 1:] * np.arange(1, r.L)[None, :, None])
        return Series(r, c, a.v-1, d)

    def zmul(a, v):
        r = a.r
        v = r.vector(v)
        return Series(r, r.red(a.c*v[:, None]), a.v,
                      None if a.d is None else r.red(a.d*v[:, None, None]))

    def linear(a, m):
        r = a.r
        return Series(r, r.mat(m, a.c), a.v,
                      None if a.d is None else r.mat(m, a.d.reshape(a.d.shape[0], -1)).reshape(m.shape[0], r.L, r.D))

    def row(a, i):
        return Series(a.r, a.c[i:i+1], a.v, None if a.d is None else a.d[i:i+1])


def sinv(A, p):
    A = np.array(A, dtype=float, copy=True)
    if not p:
        return np.linalg.inv(A)
    n = len(A); B = np.eye(n)
    for j in range(n):
        piv = next(i for i in range(j, n) if A[i,j] != 0)
        A[[j,piv]], B[[j,piv]] = A[[piv,j]], B[[piv,j]]
        v = float(pow(int(A[j,j]), -1, p))
        A[j] = (A[j]*v) % p; B[j] = (B[j]*v) % p
        for i in range(n):
            if i != j:
                v = A[i,j]
                A[i] = (A[i] - v*A[j]) % p
                B[i] = (B[i] - v*B[j]) % p
    return B


def dot(a,b):
    return sum((a[i]*b[i] for i in range(3)))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


class Tower:
    def __init__(self, N, K, p=65537, planar=False, infl=False):
        self.N, self.K, self.p, self.planar, self.infl = N,K,p,planar,infl
        self.r = r = Ring(K,p)
        self.nz = 1 << (2*N+3).bit_length()
        assert not p or (p-1)%self.nz == 0
        self.bases = {}
        if p:
            root = next(pow(g,(p-1)//self.nz,p) for g in range(2,100)
                        if pow(pow(g,(p-1)//self.nz,p),self.nz//2,p)!=1)
            ii = pow(root,self.nz//4,p)
            h = pow(2,-1,p); hi = pow(2*ii,-1,p)
            for k in range(self.nz//2+1):
                f = np.array([pow(root,(k*j) % self.nz,p) for j in range(self.nz)],float)
                b = np.array([pow(root,(-k*j) % self.nz,p) for j in range(self.nz)],float)
                self.bases[k,'c'] = ((f+b)*h)%p
                self.bases[k,'s'] = ((f-b)*hi)%p
        else:
            z = 2*np.pi*np.arange(self.nz)/self.nz
            for k in range(self.nz//2+1):
                self.bases[k,'c'] = np.cos(k*z); self.bases[k,'s'] = np.sin(k*z)
        allh=[(0,'c')]+[(k,t) for k in range(1,self.nz//2) for t in ('c','s')]
        self.Dz = np.zeros((self.nz,self.nz))
        for k,t in allh:
            db = (-k if t=='c' else k)*self.bases[k,'s' if t=='c' else 'c']
            self.Dz=r.red(self.Dz+r.red(db[:,None])*self.pm([(k,t)]))
        self.Dinv={}
        for n in range(2,N+1):
            dom=harms(n); cod=harms(n+1,kmax=n-1)
            SM=self.sm(dom)
            DY=r.red(n*self.bases[1,'s'][:,None]*SM + self.bases[1,'c'][:,None]*r.mat(self.Dz,SM))
            M=r.mat(self.pm(cod),DY)
            e=np.zeros((1,len(dom))); e[0,dom.index((n,'c'))]=1
            self.Dinv[n]=(sinv(np.vstack([M,e]),p)[:,:len(cod)],dom,cod)
        lay=[('sig',K+1),('kap',K+1),('tau',K+1),('q',K+1),('j1',1)]
        for n in range(2,N+1):
            lay.append((f'f{n}',K+1))
            if n%2==0: lay.append((f'g{n}',K+1))
            lay.append((f'c{n}',len(harms(n,kmin=1))))
            lay += [(f'j{n}',1)] if n%2 else [(f'P{n-1}',1),(f'lam{n}',1)]
        self.lay=lay; self.sl={}; off=0
        for nm,size in lay: self.sl[nm]=slice(off,off+size); off+=size
        self.nfull=off
        free=np.ones(off,bool); free[self.sl['sig'].start]=False
        if infl: free[self.sl['sig'].start+1]=False
        if planar:
            for nm in ('tau','q')+tuple(f'f{n}' for n in range(2,N+1)): free[self.sl[nm]]=False
            for n in range(2,N+1):
                for j,h in enumerate(harms(n,kmin=1)):
                    if h[1]=='c': free[self.sl[f'c{n}'].start+j]=False
        self.free=free; self.ifree=np.flatnonzero(free); self.nx=len(self.ifree)

    def pm(self,h):
        r=self.r
        return np.array([r.red(self.bases[k,t]*r.invscalar(self.nz)*(1 if k==0 else 2)) for k,t in h])

    def sm(self,h): return np.array([self.bases[v] for v in h]).T
    def project(self,a,h): return a.linear(self.pm(h))
    def synth(self,a,h): return a.linear(self.sm(h))
    def select(self,a,h): return self.synth(self.project(a,h),h)
    def dz(self,a): return a.linear(self.Dz)
    def vdz(self,a): return [self.dz(v) for v in a]
    def dth(self,a):
        return [a[0].ds()-self.sk*a[1],a[1].ds()+self.sk*a[0]-self.st*a[2],a[2].ds()+self.st*a[1]]

    def sdiv(self,a,tag):
        self.pts.append((tag,a.c[:,0],None if a.d is None else a.d[:,0]))
        c=np.zeros_like(a.c); c[:,:-1]=a.c[:,1:]
        d=None
        if a.d is not None: d=np.zeros_like(a.d); d[:,:-1]=a.d[:,1:]
        return Series(self.r,c,a.v-1,d)

    def inputs(self,xf,directions=None):
        r=self.r; r.D=0 if directions is None else directions.shape[1]
        data={}
        for nm,sz in self.lay:
            sl=self.sl[nm]
            if sz==self.K+1:
                d=None if directions is None or not np.any(directions[sl]) else directions[sl][None,:,:]
                data[nm]=Series(r,r.red(xf[sl][None,:]),d=d)
            else:
                data[nm]=[r.const(xf[j],None if directions is None or not np.any(directions[j]) else directions[j]) for j in range(sl.start,sl.stop)]
        return data

    def build(self,xf,directions=None):
        r=self.r; g=self.inputs(xf,directions)
        sig,kap,tau=g['sig'],g['kap'],g['tau']; self.pts=[]
        if self.infl:
            nu=kap; sp=sig.ds(); kap=-(sp*nu)/(sig*sig*sig)
            c=np.zeros_like(sp.c); c[:,:-1]=sp.c[:,1:]
            d=None
            if sp.d is not None: d=np.zeros_like(sp.d); d[:,:-1]=sp.d[:,1:]
            w=Series(r,c,sp.v-1,d)
        self.sk,self.st=sig*kap,sig*tau
        zero=r.const(0).zmul(np.ones(self.nz)); isig=sig.inv()
        A=nu.inv() if self.infl else isig.ds()/(sig*kap)
        beta=-g['j1'][0]/(sig*A)
        cz,sz=self.bases[1,'c'],self.bases[1,'s']
        X1=[isig.zmul(cz),A.zmul(cz),g['q'].zmul(cz)+beta.zmul(sz)]
        X=[None,X1]; Xt=[[sig.zmul(np.ones(self.nz)),zero,zero],self.dth(X1)]; Xz=[None,self.vdz(X1)]
        lam={0:r.const(1)}; Pc={}; info={}
        for n in range(2,self.N+1):
            Ln=sum(dot(Xt[a],Xz[n-a]) for a in range(1,n))
            hh=harms(n,kmin=1)
            Cn=sum(v.zmul(self.bases[h]) for v,h in zip(g[f'c{n}'],hh))
            rc=self.project((Cn-self.select(Ln,hh))/sig,hh)
            T=sum((rc.row(i)/(k if t=='c' else -k)).zmul(self.bases[k,'s' if t=='c' else 'c']) for i,(k,t) in enumerate(hh))
            if n%2==0: T=T+g[f'g{n}']
            xn=[T,zero,zero]; xt=self.dth(xn)
            E=sum(dot(xt if a==n else Xt[a],xt if n-a==n else Xt[n-a]) for a in range(n+1))
            if self.infl:
                pn=self.synth(self.sdiv(self.project(E,hh)*(-sig/nu/2)/w,f'a{n}'),hh)
            else:
                # Match M7's conservative validity reset on the denominator.
                den=2*sig*sig*kap; den.v=self.K
                pn=self.select(E,hh)/den
            if n%2==0:
                lam[n]=g[f'lam{n}'][0]; Pc[n-1]=g[f'P{n-1}'][0]
                xn=[T,pn,zero]; xt=self.dth(xn)
                Q=self.Qmean(n-1,X+[xn],Xt+[xt],lam,Pc[n-1])
                if self.infl: pn0=self.sdiv(Q*sig/nu/(2*n)/w,f'e{n-1}')
                else:
                    den=2*n*sig*sig*kap; den.v=self.K
                    pn0=-Q/den
                pn=pn+pn0
            xn=[T,pn,zero]; xt=self.dth(xn); xz=self.vdz(xn)
            Jr=self.jac(n,X+[xn],Xt+[xt],Xz+[xz]); di,dom,cod=self.Dinv[n]
            jc=self.project(Jr,cod)
            if n%2:
                jsub=g[f'j{n}'][0].zmul(np.eye(1,len(cod))[0]); jc=jc-jsub
            info[f'Jtop{n}']=self.project(Jr,[(n+1,'c'),(n+1,'s')])
            pb=self.synth((jc/(sig*A)).linear(di),dom)
            czn=r.vector(np.ones(self.nz))
            for _ in range(n): czn=r.red(czn*cz)
            pb=pb+g[f'f{n}'].zmul(czn)
            xn=[T,pn,pb]; X.append(xn); Xt.append(self.dth(xn)); Xz.append(self.vdz(xn))
        return dict(X=X,Xt=Xt,Xz=Xz,lam=lam,P=Pc,sig=sig,kap=kap,tau=tau,A=A,info=info)

    def Emean(self,j,Xt): return self.project(sum(dot(Xt[a],Xt[j-a]) for a in range(j+1)),[(0,'c')])
    def Gmean(self,m,X,Xt): return self.project(sum(a*dot(X[a],Xt[m+1-a]) for a in range(1,m+2)),[(0,'c')])
    def Qmean(self,m,X,Xt,lam,P):
        E={j:self.Emean(j,Xt) for j in range(m+2)}
        G={j:self.Gmean(j,X,Xt) for j in range(m+1)}
        LE={j:sum(E[j-i]*lam[i] for i in lam if i<=j) for j in range(m+2)}
        LG={j:sum(G[j-i]*lam[i] for i in lam if i<=j) for j in range(m+1)}
        return sum(-(m+1-i)*lam[i]*LE[m+1-i]+lam[i]*LG[m-i].ds() for i in lam if i<=m)-P
    def jac(self,n,X,Xt,Xz):
        return sum((a+1)*dot(X[a+1],cross(Xt[b],Xz[n-a-b])) for a in range(n) for b in range(n-a) if n-a-b>=1)
    def phi(self,n,X,Xt,Xz):
        return sum(m*self.dz(dot(X[m],Xt[n-m]))-n*dot(Xt[m],Xz[n-m]) for m in range(1,n))
    def residual(self,xf,directions=None,parts=False):
        B=self.build(xf,directions); vals=[]; ders=[]; groups=[]; labels=[]
        for n in range(2,self.N+2):
            hh=harms(n,kmax=n-2)
            if self.planar: hh=[h for h in hh if h[1]=='s']
            if not hh: continue
            P=self.project(self.phi(n,B['X'],B['Xt'],B['Xz']),hh)
            vals.append(P.c[:,1:P.v+1].ravel())
            if directions is not None:
                ders.append(np.zeros((len(hh)*max(P.v,0),self.r.D)) if P.d is None else P.d[:,1:P.v+1].reshape(-1,self.r.D))
            groups.append((f'phi{n}',len(hh)*max(P.v,0),P.v))
            labels.extend((f'phi{n}',h,k) for h in hh for k in range(1,P.v+1))
        for tag,c,d in self.pts:
            vals.append(c)
            if directions is not None: ders.append(np.zeros((len(c),self.r.D)) if d is None else d)
            groups.append((f'pt_{tag}',len(c),0)); labels.extend((f'pt_{tag}',j,0) for j in range(len(c)))
        res=np.concatenate(vals); der=None if directions is None else np.concatenate(ders)
        self.groups,self.labels=groups,labels
        return (res,der,B) if parts else (res,der)

    def random(self,seed=1):
        rng=np.random.default_rng(seed)
        xf=rng.integers(1,self.p or 100,size=self.nfull).astype(float)
        xf[~self.free]=0; xf[self.sl['sig'].start]=1
        if self.infl: xf[self.sl['sig'].start+1]=0
        return xf

    def jacobian(self,xf,chunk=64):
        result=[]
        for start in range(0,self.nx,chunk):
            sel=self.ifree[start:start+chunk]; D=np.zeros((self.nfull,len(sel)))
            D[sel,np.arange(len(sel))]=1
            res,der=self.residual(xf,D); result.append(der)
        return res,np.concatenate(result,axis=1)
