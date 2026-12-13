"""Independent Q5 exporter for a polar Cartesian disk in arclength.
No imports from a lane. All profiles and the embedding are obtained from
covectors, the disk curl and the volume determinant. See REVIEW, verdict 4b.
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from math import comb

strength={d:[pre+str(d-i)+str(i) for i in range(d+1)] for d,pre in zip(range(2,6),"bceg")}
parameters=sum(strength.values(),[])+["I2","I4","I6","j2","j4","pp","pp2","pp4"]

class Disk:
    def __init__(self,extra):
        self.names=extra.split()+["L","h","k","n","x","y"]+parameters
        assert len(self.names)==len(set(self.names))
        self.R=fmpq_mpoly_ctx.get(self.names, Ordering.lex)
        self.g=dict(zip(self.names,self.R.gens()))
        self.idx={s:i for i,s in enumerate(self.names)}
        self.z=self.R.constant(0)
        self.one=self.R.constant(1)
        self.L,self.h,self.k,self.n,self.x,self.y=self.get("L h k n x y")
        self.rules=[self.L*self.k-1,self.n*self.h-1]
        self.d={}
        self.block=[]
        self.p={k:self.g[k] for k in parameters}
        self.q=self.x**2+self.y**2
        self.osc={}
    def get(self,names):
        return tuple(self.g[s] for s in names.split())
    def red(self,p):
        for rule in self.rules:
            p=divmod(p,rule)[1]
        return p
    def diff(self,p,s):
        return p.derivative(self.idx[s])
    def D(self,p):
        deg=p.degrees()
        assert all(deg[self.idx[s]]<=0 for s in self.block), "missing jet"
        return self.red(sum((self.diff(p,s)*f for s,f in self.d.items() if deg[self.idx[s]]>0),self.z))
    def rot(self,p):
        return self.x*self.diff(p,"y")-self.y*self.diff(p,"x")
    def sub(self,p,**values):
        return self.red(p.compose(*(values.get(s,self.g[s]) for s in self.names)))
    def coeff(self,p,**powers):
        extract=[(self.idx[k],i) for k,i in powers.items()]
        out={}
        for m,c in p.to_dict().items():
            if all(m[i]==n for i,n in extract):
                a=list(m)
                for i,_ in extract: a[i]=0
                out[tuple(a)]=c
        return self.R.from_dict(out)
    def mean(self,p,d):
        # constant Fourier coefficient of cos^a sin^b at unit radius
        if d%2: return self.z
        return sum((self.coeff(p,x=d-i,y=i)*fmpq(comb(d-i,(d-i)//2)*comb(i,i//2),
                       2**d*comb(d//2,i//2)) for i in range(0,d+1,2)),self.z)
    def inverse(self,p,d):
        # rot(f) coefficient i = (i+1)f_(i+1) - (d-i+1)f_(i-1)
        f=[self.z]
        for i in range(d):
            f.append((self.coeff(p,x=d-i,y=i)+(d-i+1)*(f[i-1] if i else self.z))/(i+1))
        def form(seq):
            return sum((v*self.x**(d-i)*self.y**i for i,v in enumerate(seq)),self.z)
        a=form(f)
        if d%2:
            # The remaining row fixes the even-indexed coefficients.
            rem=self.coeff(p-self.rot(a),x=0,y=d)
            f[d-1]-=rem
            for i in range(d-2,0,-2):
                f[i-1]=((i+1)*f[i+1]-self.coeff(p,x=d-i,y=i))/(d-i+1)
            a=form(f)
        else:
            a-=self.mean(a,d)*self.q**(d//2)
        assert self.red(self.rot(a)-p)==0 and self.mean(a,d)==0
        return a
    def start(self,maxn):
        k,L,n,h,x,y,q=self.k,self.L,self.n,self.h,self.x,self.y,self.q
        for rule in self.rules:
            assert not self.D(rule)
        self.p={s:self.R.constant(a) if isinstance(a,(int,fmpq)) else self.red(a) for s,a in self.p.items()}
        p=self.p
        assert all(not self.D(f) for f in p.values())
        assert not self.red(self.D(self.sigma)+n*(1+self.sigma**2+L**4)+2*L**2*(self.tau-p["I2"]))
        assert self.D(k*L)==0
        b={0:self.one,1:x}
        for d in range(2,maxn+1):
            b[d]=sum((p[c]*x**(d-i)*y**i for i,c in enumerate(strength[d])),self.z)
        def mult(a,b,d):
            return self.red(sum((f*b[d-i] for i,f in a.items() if d-i in b),self.z))
        F={i:mult(b,b,i) for i in range(maxn+1)}
        self.om={0:n,2:p["j2"]*q,4:p["j4"]*q*q}
        Iq={0:p["I2"],2:p["I4"]*q,4:p["I6"]*q**2}
        pp={0:p["pp"],2:p["pp2"]*q,4:p["pp4"]*q**2}
        Ip={i:(i+2)*a for i,a in Iq.items()}
        a={0:self.one}
        S,be={},{}
        # Simultaneous solve for density, longitudinal pairing and beta.
        for d in range(maxn+1):
            S[d]=self.red(a.get(d,self.z)+q*mult(self.om,Iq,d-2)-mult(F,S,d))
            if d==maxn: break
            T=self.red(mult(pp,S,d)+mult(self.om,Ip,d))
            if d%2==0:
                a[d+2]=-self.mean(T,d)*q**(d//2+1)/(d+2)
                T+=self.diff(a[d+2],"x")//x
            target=self.red(T-mult(self.om,{j:self.rot(v) for j,v in be.items()},d))
            z=self.osc.get(d,self.z)
            assert not self.red(self.D(z)+n*self.rot(z))
            be[d]=self.red(self.inverse(self.red(h*target),d)+z)
            assert not self.red(self.D(be[d])+mult(self.om,{j:self.rot(v) for j,v in be.items()},d)-T)
        self.S=S
        self.rad={}
        self.ax={}
        for d in range(maxn+1):
            r=mult(S,be,d-1)
            j=mult(S,Iq,d-1)
            self.rad[d]=(x*r-y*j,y*r+x*j)
            self.ax[d]=mult(S,a,d)
        self.X={}
        self.col={}
        self.zero=(self.z,)*3
        self.long={0:(self.z,self.z,self.one)}
        self.W=dict(self.long)
        self.put(1,(x*L,k*(self.sigma*x+y),self.z))
        assert self.jac(0)==0 and self.long_error(1)==0 and self.curl(1)==0
    def put(self,m,val):
        self.X[m]=val
        a,b,c=val
        speed=(self.D(a)+self.k*c-self.tau*b,self.D(b)+self.tau*a,self.D(c)-self.k*a)
        self.long[m]=tuple(map(self.red,speed))
        self.W[m]=tuple(self.red(g+sum((o*self.rot(self.X[m-i][j]) for i,o in self.om.items()
                     if m-i in self.X),self.z)) for j,g in enumerate(speed))
        self.col[m-1]=[tuple(self.diff(p,s) for p in val) for s in ("x","y")]
    def dot(self,a,b):
        return sum((u*v for u,v in zip(a,b)),self.z)
    def long_error(self,m):
        return self.red(sum((self.dot(t,self.long[m-i]) for i,t in self.W.items() if m-i in self.long),
                           self.z)-self.ax[m])
    def pair(self,m):
        return tuple(self.red(sum((self.dot(T,self.col[m-i][j]) for i,T in self.W.items()
                          if m-i in self.col),self.z)-self.rad[m][j]) for j in range(2))
    def curl(self,m):
        dx,dy=self.pair(m)
        return self.red(self.diff(dy,"x")-self.diff(dx,"y"))
    def jac(self,m):
        ans=-self.S[m]
        for i,cols in self.col.items():
            a,b,c=cols[0]
            for j,other in self.col.items():
                if m-i-j not in self.long: continue
                d,e,f=other[1]
                ans+=self.dot((b*f-c*e,c*d-a*f,a*e-b*d),self.long[m-i-j])
        return self.red(ans)
    def step(self,m):
        dx,dy=self.pair(m-1)
        tangent=-self.red(self.x*dx+self.y*dy)/m
        self.put(m,(self.z,self.z,tangent))
        normal=self.red(self.long_error(m)*self.L)/2
        self.put(m,(normal,self.z,tangent))
        binormal=-self.red(self.k*self.jac(m-1)).integral(self.idx["y"])
        self.put(m,(normal,binormal,tangent))
        c=self.curl(m)
        f=self.red(self.coeff(c,x=m-2,y=1)*self.L*self.h)/(m*(m-1))
        self.put(m,(normal,binormal+self.x**m*f,tangent))
        assert self.long_error(m)==0 and self.jac(m-1)==0
        px,py=self.pair(m-1)
        assert self.red(self.x*px+self.y*py)==0
        terminal=self.curl(m)/(m+1)
        assert not self.coeff(terminal,x=m-2,y=1)
        ans={"Q"+str(m):self.red((m-1)*self.n*self.coeff(terminal,x=m-1,y=0))}
        for j in range(2,m):
            ans["C%d%d"%(m,j)]=self.coeff(terminal,x=m-1-j,y=j)
        return ans
    def compute(self,N):
        self.start(N)
        rows={}
        for i in range(2,N+1):
            rows.update(self.step(i))
        return rows
