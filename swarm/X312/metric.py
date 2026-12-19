"""Flatness recurrence in the frame (disk coordinates, magnetic generator).
Exact arithmetic on arbitrary jets. Only the source interface is read from
X157 for rank one. No embedding coefficients used to produce any row.
"""
from itertools import product
import sys
import traceback

from swarm.X157.disk import Disk


class Series:
    """Homogeneous disk series, truncated by the current operator."""
    def __init__(self,op,data):
        self.op=op
        self.data={i:v for i,v in data.items() if v}
    def __getitem__(self,j):
        return self.data.get(j,self.op.r.zero)
    def __add__(self,other):
        if not isinstance(other,Series):
            other=Series(self.op,{0:other})
        return Series(self.op,{i:self[i]+other[i] for i in self.data.keys()|other.data.keys()
                               if i<=self.op.high})
    __radd__=__add__
    def __neg__(self):
        return Series(self.op,{i:-v for i,v in self.data.items()})
    def __sub__(self,other):
        return self+(-other)
    def __rsub__(self,other):
        return other+(-self)
    def __mul__(self,other):
        if isinstance(other,Series):
            sums={}
            for i,v in self.data.items():
                for j,u in other.data.items():
                    if i+j<=self.op.high:
                        sums[i+j]=sums.get(i+j,self.op.r.zero)+v*u
            return Series(self.op,{i:self.op.r.red(v) for i,v in sums.items()})
        return Series(self.op,{i:self.op.r.red(v*other) for i,v in self.data.items()
                               if i<=self.op.high})
    __rmul__=__mul__
    def inv(self):
        r=self.op.r
        assert self[0]==r.one
        t={0:r.one}
        for d in range(1,self.op.high+1):
            t[d]=-r.red(sum((self[i]*t[d-i] for i in range(1,d+1)),r.zero))
        return Series(self.op,t)
    def dif(self,a):
        r=self.op.r
        return Series(self.op,{i-1:r.diff(v,self.op.znames[a])
                               for i,v in self.data.items() if 1<=i<=self.op.high+1})


class Metric:
    def __init__(self,r,maxd):
        self.r=r
        self.maxd=maxd
        self.high=maxd+2
        self.znames=("x","z")
        self.u,self.v,self.K,self.ik,self.b=r.x,r.z,r.K,r.r,r.b
        self.X=r.X
        self.p=r.g["p0"]
        self.rows={}
        self.h={(0,0):{0:r.r},(0,1):{},(1,1):{0:r.K}}
        self.sources()
        self.shapes={}

    def sources(self):
        r=self.r
        x,y=self.series({1:r.x}),self.series({1:r.z})
        inv=self.series(r.q).inv()
        H=self.series(r.H)
        lam=self.series(r.rad)*inv
        self.N=self.series(r.Fi)*inv*inv
        self.volume=self.series(r.Fi)
        self.gamma=[-lam*y,lam*x]
        self.w=[-H.dif(1)*inv,H.dif(0)*inv+x*r.D(r.s)]

    def series(self,d):
        return Series(self,d)

    def W(self,f):
        r=self.r
        return (self.series({i:r.D(v) for i,v in f.data.items() if i<=self.high})
                +self.w[0]*f.dif(0)+self.w[1]*f.dif(1))

    def lie(self,A):
        out={}
        for i,j in product(range(2),repeat=2):
            out[i,j]=self.W(A[i,j])
            for k in range(2):
                out[i,j]+=A[k,j]*self.w[k].dif(i)+A[i,k]*self.w[k].dif(j)
        return out

    def block(self):
        return {(i,j):self.series(self.h[min(i,j),max(i,j)]) for i,j in product(range(2),repeat=2)}

    def adj(self,h):
        a,b,c=h[0,0],h[0,1],h[1,1]
        f,g=self.gamma
        n=self.N
        return ((c*n-g*g,f*g-b*n,b*g-c*f),
                (f*g-b*n,a*n-f*f,b*f-a*g),
                (b*g-c*f,b*f-a*g,a*c-b*b))

    def det(self,h):
        j=self.adj(h)
        return j[2][2]*self.N+j[2][0]*self.gamma[0]+j[2][1]*self.gamma[1]

    def pairing(self,h):
        adj=self.adj(h)
        vi=self.volume.inv()
        iv2=vi*vi
        def dot(y,z):
            return sum((y[i]*z[j]*adj[i][j] for i,j in product(range(3),repeat=2)),
                       self.series({}))*iv2
        return dot

    def B(self,h,d):
        self.high=d
        g=self.gamma
        L=self.lie(h)
        b={(i,j):(L[i,j]+g[j].dif(i)-g[i].dif(j))*self.r.half
           for i,j in product(range(2),repeat=2)}
        v=[(b[i,0],b[i,1],self.N.dif(i)*self.r.half) for i in range(2)]
        return b,v

    def C(self,h,b,i,j):
        return tuple((h[j,k].dif(i)+h[i,k].dif(j)-h[i,j].dif(k))*self.r.half
                     for k in range(2))+(self.gamma[j].dif(i)-b[i,j],)

    def E(self,h,n):
        self.high=n+1
        g=self.gamma
        a=[self.W(g[j])-self.N.dif(j)*self.r.half+
           g[0]*self.w[0].dif(j)+g[1]*self.w[1].dif(j) for j in range(2)]
        a.append(self.W(self.N)*self.r.half)
        b,bi=self.B(h,n)
        LB=self.lie(b)
        dot=self.pairing(h)
        out={}
        for i,j in ((0,0),(0,1),(1,1)):
            C=self.C(h,b,i,j)
            out[i,j]=(a[j].dif(i)-dot(a,C)+dot(bi[i],bi[j])-LB[i,j])[n]
        return out

    def F(self,h,d):
        b,bi=self.B(h,d)
        self.high=d-1
        dot=self.pairing(h)
        ans=[]
        for i in range(2):
            z=(b[1,i].dif(0)-b[0,i].dif(1)+dot(bi[0],self.C(h,b,1,i))
               -dot(bi[1],self.C(h,b,0,i)))[d-1]
            ans.append(z*2)
        return ans

    def solve11(self,d,E):
        r=self.r
        return r.red(2*self.ik*(
            E[0,0].integral(r.idx[self.znames[0]])
            +r.coeff(E[0,1],**{self.znames[0]:0})*self.v/d))

    def step(self,d):
        r=self.r
        E=self.E(self.block(),d-1)
        self.high=d
        h=self.h
        h[0,0][d]=self.solve11(d,E)
        det=(self.det(self.block())-self.volume*self.volume)[d]
        h[1,1][d]=-r.red(self.K*det)
        pv=r.red(self.ik*E[1,1]+r.diff(h[1,1][d],self.znames[0])/2)
        h[0,1][d]=pv.integral(r.idx[self.znames[1]])
        G=self.F(self.block(),d)
        def coef(f,j):
            return r.coeff(f,**{self.znames[0]:d-1-j,self.znames[1]:j})
        row=[coef(G[0],0)/d]+[coef(G[1],j-1)/j for j in range(1,d+1)]
        if self.b:
            f=r.red(row[1]*r.ib/d)
            row[0]=r.red(row[0]+r.D(f)-(2*self.p+d*self.X)*f)
            row[1]=r.zero
        else:
            name="f"+str(d+1)
            f=r.g[name]*self.K
            r.der[name]=r.red(-self.ik*row[0])
            row[0]=r.zero
        h[0,1][d]+=f*self.u**d
        self.high=d
        assert not (self.det(self.block())-self.volume*self.volume)[d]
        self.shapes[d]=[h[k][d] for k in [(0,0),(0,1),(1,1)]]
        for j,c in enumerate(row):
            if j!=(1 if self.b else 0):
                self.rows[d+1,j]=c
        return row

    def last_column(self,d):
        """One terminal column using at most two u derivatives in the new block."""
        assert d>=2
        r=self.r
        E=self.E(self.block(),d-1)
        self.high=d
        h=self.h
        def trunc(p,maxi):
            i=r.idx[self.znames[0]]
            return r.ctx.from_dict({a:b for a,b in p.to_dict().items() if a[i]<=maxi})
        E[0,0]=trunc(E[0,0],1)
        E[0,1]=trunc(E[0,1],0)
        E[1,1]=trunc(E[1,1],1)
        h[0,0][d]=self.solve11(d,E)
        det=trunc((self.det(self.block())-self.volume*self.volume)[d],2)
        h[1,1][d]=-r.red(self.K*det)
        pv=r.red(self.ik*E[1,1]+r.diff(h[1,1][d],self.znames[0])/2)
        h[0,1][d]=pv.integral(r.idx[self.znames[1]])
        block=[h[k][d] for k in [(0,0),(0,1),(1,1)]]
        assert all(z.degrees()[r.idx[self.znames[0]]]<=n for z,n in zip(block,[2,1,2]))
        print("  Only last column, block terms",list(map(len,block)))
        g=self.F(self.block(),d)[1]
        return r.coeff(g,**{self.znames[0]:0,self.znames[1]:d-1})/d

    def check_last(self):
        for k in self.h:
            self.h[k].pop(self.maxd)
        assert self.last_column(self.maxd)==self.rows[self.maxd+1,self.maxd]

    def run(self):
        for d in range(1,self.maxd+1):
            self.step(d)
        return self.rows


def rankone(kind,top=4,extra=''):
    from flint import fmpq
    r=Disk(kind,top,extra,bc=(1 if kind=="V" else None))
    r.half=fmpq(1,2)
    if kind=="V":
        r.ib=r.one
    m=Metric(r,top-1)
    return r,m


def stats(r,c,s="pt"):
    deg=c.degrees()
    j=[i for i in range(10) if any(deg[r.idx[a+str(i)]]>0 for a in s)]
    return len(c),max(j+[-1])


def main():
    for kind in "VL":
        r,m=rankone(kind)
        orig=Disk(kind,4,bc=(1 if kind=="V" else None))
        orig.run()
        m.run()
        m.check_last()
        print(kind,"shapes",[[len(x) for x in z] for z in m.shapes.values()])
        print("  row (terms, top differential index) metric vs embedding")
        for k,c in m.rows.items():
            raw=orig.rows[k]
            print(k,stats(r,c),stats(r,raw),"same" if c==raw else "")
            if k[0]==2:
                assert c==raw, r.red(c-raw)
    print("PASS. Metric construction and unrestricted first rows.")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("FAIL. Flat metric comparison unfinished.")
        sys.exit(3)
