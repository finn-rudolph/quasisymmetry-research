"""Independent X4 analytic equilibrium jets in M2 sfix gauge, b0=e_s0=1.

Pure NumPy or mpmath Taylor arithmetic; no derivative fitting and no Newton solve
of the MHS equations. A formal scalar Newton iteration only fixes the coordinate gauge.
Usage: chart_seed.py --N 12 --dps 60 --sign -1
"""
import argparse, json, os, time
import mpmath as mp
from exact_hessian import *


class Algebra:
    def __init__(self, meta, dps=0):
        self.a=meta; self.n=meta.n; self.N=meta.N; self.dps=dps
        self.num=mp.mpf if dps else float
        self.rho=self.num(str(meta.rho))
        self.zero=self.num(0)
    def zeros(self):
        return np.full(self.n,self.zero,dtype=object if self.dps else float)
    def c(self,x):
        a=self.zeros(); a[0]=self.num(x); return a
    def var(self,k):
        a=self.zeros(); e=[0,0,0];e[k]=1; a[self.a.index[tuple(e)]]=self.rho;return a
    def mul(self,a,b):
        if self.dps:
            c=self.zeros();np.add.at(c,self.a.K,a[self.a.I]*b[self.a.J]);return c
        return np.bincount(self.a.K,weights=a[self.a.I]*b[self.a.J],minlength=self.n)
    def d(self,a,k):
        c=self.zeros()
        fac=np.array([self.num(int(x))/self.rho for x in self.a.monos[self.a.dsrc[k],k]])
        c[self.a.dtgt[k]]=a[self.a.dsrc[k]]*fac
        return c
    def inv(self,a):
        b=self.c(1/a[0])
        for _ in range(int(np.ceil(np.log2(self.N+1)))+1):
            b=self.mul(b,self.c(2)-self.mul(a,b))
        return b
    def log(self,a):
        a0=a[0]; z=a/a0-self.c(1); p=self.c(1)
        out=self.c(mp.log(a0) if self.dps else np.log(a0))
        for n in range(1,self.N+1):
            p=self.mul(p,z); out+=p*(self.num((-1)**(n+1))/n)
        return out
    def sqrt(self,a):
        a0=a[0];z=a/a0-self.c(1);p=self.c(1);out=p.copy();coeff=self.num(1)
        for n in range(1,self.N+1):
            p=self.mul(p,z);coeff*= (self.num('.5')-(n-1))/n;out+=coeff*p
        return out*(mp.sqrt(a0) if self.dps else np.sqrt(a0))
    def sincos(self,a):
        a0=a[0];z=a-self.c(a0);p=self.c(1);ss=self.c(0);cc=self.c(1);fac=1
        for n in range(1,self.N+1):
            p=self.mul(p,z);fac*=n
            if n%2: ss+=p*(self.num((-1)**((n-1)//2))/fac)
            else: cc+=p*(self.num((-1)**(n//2))/fac)
        s0=mp.sin(a0) if self.dps else np.sin(a0);c0=mp.cos(a0) if self.dps else np.cos(a0)
        return s0*cc+c0*ss,c0*cc-s0*ss
    def dot(self,x,y): return sum(self.mul(a,b) for a,b in zip(x,y))
    def cross(self,x,y):
        return [self.mul(x[1],y[2])-self.mul(x[2],y[1]),self.mul(x[2],y[0])-self.mul(x[0],y[2]),self.mul(x[0],y[1])-self.mul(x[1],y[0])]


def build(S,dps=0,sign=-1,parameters=None):
    if dps:mp.mp.dps=dps
    T=Algebra(S.A,dps); num=T.num
    v0,a0,kappa=[num(str(x)) for x in parameters] if parameters is not None else [num(sign)*3/4,num(1),num(1)]
    sqrt=mp.sqrt if dps else np.sqrt
    aa=1/sqrt(1+v0*v0)
    es0=2*aa**5*a0*(1+v0*v0+a0*kappa*v0)*(1+v0*v0)
    h=mp.root(es0,4) if dps else es0**.25
    alpha=a0/h;r0=h
    p,b,s=T.var(0),T.c(1)+T.var(1),T.var(2)
    v=T.sqrt(b/(aa*aa)-T.c(1))*(1 if v0>0 else -1)
    u0=np.array([-aa*alpha,aa*alpha*(v0/(alpha*r0)+kappa),-aa/r0],dtype=object if dps else float)
    norm=lambda x:sqrt(sum(z*z for z in x))
    e3=u0/norm(u0)
    vb=1/(2*aa*aa*v0)
    xb=np.array([num(0),vb/alpha, v0*vb/alpha],dtype=object if dps else float)
    cross=lambda x,y:np.array([x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]])
    e1=cross(xb,e3);e1=e1/norm(e1);e2=cross(e3,e1)
    rot=np.array([e1,e2,e3])
    def mapping(r,derivative=False):
        ir=T.inv(r);lr=T.log(r/r0)
        phi=T.mul(v,ir)/alpha-T.c(v0/(alpha*r0))-kappa*lr
        si,co=T.sincos(phi)
        z=(p/(aa*aa)+lr+(T.mul(v,v)-T.c(v0*v0))/2)/alpha
        X=[T.mul(r,co)-T.c(r0),T.mul(r,si),z]
        if not derivative:return X
        phr=-T.mul(v,T.mul(ir,ir))/alpha-kappa*ir
        Xr=[co-T.mul(T.mul(r,si),phr),si+T.mul(T.mul(r,co),phr),ir/alpha]
        return X,Xr
    rb=T.c(r0)
    for _ in range(int(np.ceil(np.log2(S.N+1)))+2):
        X,Xr=mapping(rb,True)
        f=sum(e3[k]*X[k] for k in range(3))
        fp=sum(e3[k]*Xr[k] for k in range(3))
        rb-=T.mul(f,T.inv(fp))
    X=mapping(rb-aa*alpha*s)
    X=[sum(rot[i,k]*X[k] for k in range(3)) for i in range(3)]
    beta=2*aa**3*alpha*v
    C=T.c(aa*aa*alpha*kappa); D=T.c(0)
    y=np.concatenate([X[k][S.xfree[k]] for k in range(3)]+[beta[S.bfree],C[S.cfree],D[S.pfree]])
    gauge=max(abs(X[2][i]) for i,m in enumerate(S.A.monos) if m[2]==0)
    return y,T,dict(A=aa,alpha=alpha,r0=r0,v0=v0,C0=C[0],u0=norm(u0),gauge=gauge)


def residual(S,T,y):
    o=S.off;X=[]
    for k in range(3):
        x=T.zeros();x[S.xfree[k]]=y[o[k]:o[k+1]];X.append(x)
    beta=T.zeros();beta[S.bfree]=y[o[3]:o[4]]
    C=T.zeros();C[S.cfree]=y[o[4]:o[5]]
    D=T.zeros();D[S.pfree]=y[o[5]:o[6]]
    Xq=[[T.d(X[k],i) for k in range(3)] for i in range(3)]
    xp,xb,xs=Xq;delta=T.dot(xp,T.cross(xb,xs))
    mu=T.inv(T.mul(beta,delta))
    nu=T.mul(T.mul(beta,T.mul(C,delta)-T.dot(xb,xs)),T.inv(T.dot(xs,xs)))
    B=[T.mul(beta,xb[k])+T.mul(nu,xs[k]) for k in range(3)]
    ai=[T.dot(B,Xq[i]) for i in range(3)]
    R1=T.dot(B,B)-T.c(1)-T.var(1);R2=mu-T.c(1)
    Rpb=T.d(ai[1],0)-T.d(ai[0],1)+T.inv(beta)+T.mul(T.mul(delta,D),nu)
    Rps=T.d(ai[2],0)-T.d(ai[0],2)-T.mul(T.mul(delta,D),beta)
    Rbs=T.d(ai[2],1)-T.d(ai[1],2)
    cr=T.cross(xb,xs);idelta=T.inv(delta)
    ee=T.mul(T.dot(cr,cr),T.mul(idelta,idelta))
    es=T.d(ee,2)[0]-T.num(1)
    return np.concatenate([R1[:S.n1],R2[:S.n1],Rpb[:S.n2],Rps[:S.n2],Rbs[:S.n2],[es]])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--N',type=int,default=11);ap.add_argument('--dps',type=int,default=0)
    ap.add_argument('--sign',type=int,default=-1);args=ap.parse_args()
    t0=time.time();S=mk(args.N,.3,free=True);S.chunk=64
    y,T,info=build(S,args.dps,args.sign)
    tag=f'seed_s{args.sign}_N{args.N}_d{args.dps}'
    out=os.path.join(os.path.dirname(__file__),'runs')
    print(tag,'built', {k:str(v) for k,v in info.items()},'t',time.time()-t0,flush=True)
    F=residual(S,T,y);norm=mp.sqrt(sum(x*x for x in F)) if args.dps else np.linalg.norm(F)
    print('independent full residual norm',norm,'max',max(abs(x) for x in F),'t',time.time()-t0,flush=True)
    yf=np.array(y,dtype=float)
    np.save(os.path.join(out,tag+'.npy'),yf)
    with open(os.path.join(out,tag+'_coefficients.txt'),'w') as f:
        for x in y:f.write((mp.nstr(x,args.dps) if args.dps else format(x,'.17e'))+'\n')
    if not args.dps:
        FF=np.asarray(S.F(jnp.asarray(yf)))
        print('JAX full residual',np.linalg.norm(FF),'independent difference',np.linalg.norm(FF-F),flush=True)
        if args.N==11:
            Bk=Blocks(Stage(S));D=structure(Bk,yf,base_dim=8)
            print('structured objective',D['obj'],'gaps',D['gaps'],flush=True)
            print('condition singular values',D['cond_sv'],flush=True)
            print('base stage11 differential sv',np.linalg.svd(D['Abt'],compute_uv=False),flush=True)
    print('END',tag,'seconds',time.time()-t0,flush=True)

if __name__=='__main__':main()
