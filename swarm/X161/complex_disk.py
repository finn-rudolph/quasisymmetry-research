"""Separate complex-disk derivation of the raw curl rows through degree four.

No imports from any disk engine. The free component jets are P=D log k,
T=tau-I2 (unshifted), and X=-n sigma. The complex coordinates and
normal-frame components use J^2=-1. All operations are rational.
"""
import traceback
from flint import fmpq_mpoly_ctx,Ordering

class Algebra:
    def init(self,names):
        self.names=names.split() if isinstance(names,str) else names
        self.ctx=fmpq_mpoly_ctx.get(self.names,Ordering.lex)
        self.g=dict(zip(self.names,self.ctx.gens()))
        self.pos={c:b for b,c in enumerate(self.names)}
        self.one,self.zero=self.ctx.constant(1),self.ctx.constant(0)
        self.rules=[]

    def red(self,f):
        for z in self.rules:f=f%z
        return f
    def get(self,keys):return tuple(self.g[k] for k in keys.split())
    def diff(self,f,var):return f.derivative(self.pos[var])
    def sub(self,f,**kwargs):
        return self.red(f.compose(*(kwargs.get(k,self.g[k]) for k in self.names)))
    def extract(self,f,key,n):
        # Univariate coefficients with all other generators retained.
        for i in range(n):f=self.diff(f,key)/(1+i)
        return f.subs({key:0})

class Disk(Algebra):
    def __init__(self,use_norm=True):
        self.use_norm=use_norm
        names='u v y J k L n h X a b c d a3 b3 c3 d3 I2 I4 pp pp2'.split()
        names+=['P'+str(i) for i in range(10)]+['T'+str(i) for i in range(10)]
        names+=[letter+str(m-i)+str(i) for m,letter in enumerate('bce',2) for i in range(m+1)]
        self.init(names)
        u,v,J,k,L,n,h,X,P,T,I2=self.get('u v J k L n h X P0 T0 I2')
        self.rules=[k*L-1,n*h-1,J*J+1]
        self.u,self.v,self.J,self.n,self.k=u,v,J,n,k
        self.x=(u+v)/2
        self.y=J*(v-u)/2
        self.tau=T+I2
        self.d=dict(k=k*P,L=-L*P,X=X*X+n*n*(1+L**4)+2*n*L**2*T)
        for name in ('P','T'):
            for j in range(9):self.d[name+str(j)]=self.g[name+str(j+1)]
        for co,si,m in [('a','b',1),('c','d',2),('a3','b3',1),('c3','d3',3)]:
            self.d[co]=-m*n*self.g[si]
            self.d[si]=m*n*self.g[co]
        self.profiles()
        self.U,self.V={},{}
        self.dl={0:(self.zero,self.zero,self.one)}
        self.B=dict(self.dl)
        self.put(1,L*self.x,k*(self.y-X*h*self.x),self.zero)

    def D(self,f):
        deg=f.degrees()
        assert deg[self.pos['P9']]<=0 and deg[self.pos['T9']]<=0
        return self.red(sum((self.diff(f,name)*v for name,v in self.d.items()
                             if deg[self.pos[name]]>0),self.zero))

    def rot(self,f):
        return self.red(self.J*(self.u*self.diff(f,'u')-self.v*self.diff(f,'v')))

    def profiles(self):
        u,v,J=self.u,self.v,self.J
        x,y,q=self.x,self.y,u*v
        slope,cor,I2,I4=self.get('pp pp2 I2 I4')
        a,b,c,d,r,s,t,w=self.get('a b c d a3 b3 c3 d3')
        def mode(m,a,b):return self.red(((a-J*b)*u**m+(a+J*b)*v**m)/2)
        moving=[self.zero,mode(1,a,b),mode(2,c,d),q*mode(1,r,s)+mode(3,t,w)]
        strength=[self.one,x]
        for m,prefix in enumerate('bce',2):
            f=sum(x**(m-i)*y**i*self.g[prefix+str(m-i)+str(i)]
                  for i in range(m+1) if (m,i)!=(3,3))
            strength.append(self.red(f))
        def mul(a,b,m):
            return self.red(sum((a[j]*b[m-j] for j in range(m+1) if j<len(a) and m-j<len(b)),self.zero))
        # first obtain 1/strength, then 1/strength^2 by convolution
        iv=[self.one]
        for m in range(1,5):iv.append(-mul(strength,iv,m))
        square=[mul(iv,iv,j) for j in range(5)]
        ipos,jpos=self.pos['u'],self.pos['v']
        def split(f):
            average=self.zero
            primitive=self.zero
            for m,c0 in f.to_dict().items():
                gap=m[ipos]-m[jpos]
                term=self.ctx.from_dict({m:c0})
                if gap:primitive-=J*term/int(gap)
                else:average+=term
            return average,self.red(primitive)
        H=[self.one,self.zero,-slope*q/2,self.zero]
        S=[mul(H,square,j) for j in range(4)]
        mean=split(S[2])[0]
        H.append(-q*(slope*mean+q*cor)/4)
        S.append(mul(H,square,4))
        beta=[self.zero]
        for m in range(1,4):
            source=slope*S[m]+(q*cor*S[m-2] if m>=2 else self.zero)
            mean,prim=split(source)
            be=self.red(moving[m]+self.g['h']*prim)
            assert not self.red(self.D(be)+self.n*self.rot(be)-source+mean)
            beta.append(be)
        self.jac=S
        self.axial=[mul(S,H,j) for j in range(5)]
        # Covector in u,v coordinates.
        Ioverq=[I2,self.zero,q*I4]
        if not self.use_norm:
            for m in range(2,5):
                self.axial[m]=self.red(self.axial[m]-q*self.n*mul(S,Ioverq,m-2))
        self.rhs={}
        for m in range(1,5):
            z=mul(S,beta,m-1);a0=mul(S,Ioverq,m-1)
            self.rhs[m]=self.red(v*(z-J*a0)/2),self.red(u*(z+J*a0)/2)

    def put(self,m,N,L,Z):
        # The displacement is (N+j L,N-j L,Z) in frame components.
        y,z=self.red(N+self.J*L),self.red(N-self.J*L)
        vec=y,z,Z
        self.U[m]=tuple(self.diff(f,'u') for f in vec)
        self.V[m]=tuple(self.diff(f,'v') for f in vec)
        dl=self.dl[m]=tuple(self.red(self.D(f)+b) for f,b in zip(vec,
             (self.J*self.tau*y+self.k*Z,-self.J*self.tau*z+self.k*Z,-self.k*N)))
        self.B[m]=tuple(self.red(d+self.n*self.rot(f)) for d,f in zip(dl,vec))

    @staticmethod
    def prod(a,b):return (a[0]*b[1]+a[1]*b[0])/2+a[2]*b[2]
    def det(self,m):
        # The frame change determinant cancels the disk change determinant.
        w=-self.jac[m]
        for j,a in self.U.items():
            for k,b in self.V.items():
                c=self.dl.get(m+2-j-k)
                if c is not None:
                    for z in range(3):
                        r=(z+1)%3;t=(z+2)%3
                        w+=c[z]*(a[r]*b[t]-a[t]*b[r])
        return self.red(w)
    def longitudinal(self,m):
        b=self.B if self.use_norm else self.dl
        return self.red(sum(self.prod(self.B[j],b[m-j]) for j in range(m+1))-self.axial[m])
    def pair(self,m):
        return tuple(self.red(sum((self.prod(x,self.B[m+1-i]) for i,x in table.items()
                   if m+1-i in self.B),self.zero)-target) for table,target in zip((self.U,self.V),self.rhs[m]))
    def curl(self,m):
        a,b=self.pair(m)
        return self.red(-2*self.J*(self.diff(b,'u')-self.diff(a,'v'))/(m+1))
    def project(self,f):
        v=self.J*self.g['y']
        return self.sub(f,u=1+v,v=1-v)

    def compute(self,limit=4):
        assert not self.longitudinal(1) and not self.curl(1) and not self.det(0)
        rows={}
        for m in range(2,limit+1):
            a,b=self.pair(m-1)
            T=-self.red(self.u*a+self.v*b)/m
            self.put(m,self.zero,self.zero,T)
            N=self.red(self.g['L']*self.longitudinal(m)/2)
            self.put(m,N,self.zero,T)
            need=-self.red(self.k*self.det(m-1))
            f=self.project(need)
            L=self.red(sum((self.extract(f,'y',j)*self.x**(m-1-j)*self.y**(j+1)/(j+1)
                            for j in range(m)),self.zero))
            self.put(m,N,L,T)
            c1=self.extract(self.project(self.curl(m)),'y',1)
            shape=self.red(c1*self.g['L']*self.g['h']*(m+1)/(m*(m-1)))
            self.put(m,N,L+self.x**m*shape,T)
            assert not self.det(m-1) and not self.longitudinal(m)
            a,b=self.pair(m-1)
            assert not self.red(self.u*a+self.v*b)
            observed=self.project(self.curl(m))
            assert observed.degrees()[self.pos['y']]<=m-1
            for j in range(m):
                obs=self.extract(observed,'y',j)
                if not j:rows['Q'+str(m)]=self.red(obs*self.n*(m-1))
                elif j==1:assert not obs
                else:rows['C'+str(m)+str(j)]=obs
            print('disk',m,'shape',len(N),len(L),len(shape),len(T),'curl',len(observed),flush=True)
        for k,f in rows.items():
            assert all(f.degrees()[self.pos[x]]<=0 for x in ('J','u','v','y','c03'))
        return rows

def initial():
    d=Disk()
    rows=d.compute()
    for k,f in rows.items():
        wt={v:1 for v in d.names if v[0]=='T'}
        wt.update(k=1,L=-1,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
        vals=[sum(wt.get(v,0)*a for v,a in zip(d.names,j)) for j in f.to_dict()]
        print(k,len(f),max(vals),[vals.count(b) for b in range(max(vals),max(vals)-5,-1)])
    print('PASS')
if __name__=='__main__':
    try:initial()
    except Exception:traceback.print_exc();raise SystemExit(3)
