"""Bounded-spin regular frame for the disk calculation at h=1/k^2=0."""
from meridian import Meridian


class Series(Meridian):

    def __init__(self,extra,depth):
        super().__init__('H J '+extra)
        self.H,self.J=self.get('H J')
        self.depth=depth
        self.rules[:0]=[self.H**(depth+1),self.J**2+1]
        self.osc_power={}
        self.blocks={}

    def parts(self,p):
        key=id(p)
        if key not in self.blocks:
            coeff={}
            i=self.idx['H']
            for m,c in p.to_dict().items():
                coeff.setdefault(int(m[i]),{})[m]=c
            self.blocks[key]=(p,{j:self.R.from_dict(t) for j,t in coeff.items()})
        return self.blocks[key][1]

    def mul(self,x,y):
        if not x or not y:return self.z
        if min(len(x),len(y))<14:return self.red(x*y)
        a=self.parts(x);b=self.parts(y)
        out=self.z
        for i,f in a.items():
            for j,g in b.items():
                if i+j<=self.depth:out+=f*g
        return self.red(out)

    def scalar(self,u,v):return sum((self.mul(x,y) for x,y in zip(u,v)),self.z)

    def ds(self,degree,p):return self.red(self.D(p)+degree*self.mul(self.P,p))

    def src(self,top=5):
        H=self.H
        self.osc={}
        self.profiles(top, H)
        self.rr=[self.red(r*H**max(0,i-1)) for i,r in enumerate(self.rad)]
        self.aa=[self.red(t*H**max(0,i-1)) for i,t in enumerate(self.ang)]
        self.zz=[self.red(t*H**max(0,i-1)) for i,t in enumerate(self.axial)]
        for j,(w,p) in self.osc_power.items():
            for i in range(j+2,top+2):
                assert i-1>=w
                self.rr[i]=self.red(self.rr[i]+H**(i-1-w)*self.q*self.S[i-2-j]*p)

    def put(self,m,A,B,C):
        self.blocks.clear()
        H,T=self.H,self.spin
        X=self.X[m]=(A,B,C)
        d=(self.red(H*self.ds(2*m-3,A)-self.mul(T,B)+C),self.red(self.ds(2*m-1,B)+H*self.mul(T,A)),self.red(self.ds(2*m-2,C)-A))
        self.V[m]=d
        self.Ang[m]=tuple(self.rot(f,m) for f in X)
        self.W[m]=tuple(self.red(u+t*self.n*v) for u,v,t in zip(d,self.Ang[m],[H,1,1]))
        self.Y[m]=tuple(self.diff(f,'y') for f in X)

    def residual(self,m,angle=False):
        H=self.H
        f=-(self.aa[m] if angle else self.rr[m])
        for i,z in self.X.items():
            u=m-i
            if u<0:continue
            if u==0:
                f+=self.Ang[m][2] if angle else m*z[2]
            else:
                if u not in self.W:continue
                a,b,c=self.Ang[i] if angle else tuple(i*v for v in z)
                f+=self.scalar(self.W[u],(self.red(H*a),b,self.red(H*c)))
        return self.red(f)

    def axial_row(self,m):
        H=self.H
        v=self.V[m][2]+self.W[m][2]-self.zz[m]
        for i in range(1,m):
            a,b,c=self.V[i]
            v+=self.scalar(self.W[m-i],(a,b,self.red(H*c)))
        return self.red(v)

    def det(self,m):
        H=self.H
        v=-H**(m-1)*self.S[m-1]
        for i,(a,b,c) in self.X.items():
            for j,(x,y,z) in self.Y.items():
                d=m+1-i-j
                if d<0:continue
                t=self.mul(a,y)-self.mul(b,x)
                if not d:
                    v+=i*t
                else:
                    u=self.mul(b,z)-self.mul(c,y)
                    q=self.mul(c,x)-self.mul(a,z)
                    v+=i*self.scalar(self.V[d],(u,self.red(H*q),self.red(H*t)))
        return self.red(v)

    def end(self,m):
        f=self.residual(m+1,True)-self.rot(self.residual(m+1),m+1)/(m+1)
        q,rem=divmod(self.red(f),self.q)
        assert not rem
        return q

    def run(self,top=5,verbose=False):
        self.src(top)
        self.X,self.Y,self.V,self.W,self.Ang={},{},{},{},{}
        self.put(1,self.one,self.sigma+self.y,self.z)
        assert not self.det(1) and not self.axial_row(1) and not self.end(1)
        out={}
        for m in range(2,top+1):
            C=-self.residual(m)/m
            self.put(m,self.z,self.z,C)
            A=self.axial_row(m)/2
            self.put(m,A,self.z,C)
            B=-self.det(m).integral(self.idx["y"])
            self.put(m,A,B,C)
            q=self.end(m)
            f=self.red(self.coeff(q,y=1)*self.h*(m+1)/(m*(m-1)))
            self.put(m,A,B+f,C)
            assert not self.residual(m) and not self.axial_row(m) and not self.det(m)
            q=self.end(m)
            assert q.degrees()[self.idx['y']]<=m-1 and not self.coeff(q,y=1)
            out['Q'+str(m)]=self.red(self.n*(m-1)*self.coeff(q,y=0))
            for j in range(2,m):
                out['C'+str(m)+str(j)]=self.coeff(q,y=j)
            if verbose:print(m,len(A),len(B),len(C),len(q),flush=True)
        return out

