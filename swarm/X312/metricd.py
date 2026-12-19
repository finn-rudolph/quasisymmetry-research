"""Definite pressure metric compared with the accepted P5 rows."""
import sys
import traceback
from math import comb
from flint import fmpq as Q

sys.path.insert(0,"swarm/X151")
from speed import raw
from pole7 import lower
from reduced import reduce, step
from swarm.X87.boozer import Sources
from swarm.X312.metric import Metric


class View:
    def __init__(self,r,source):
        self.parent,self.source=r,source
        self.x,self.z,self.K,self.r,self.b=r.u,r.v,r.k**2,r.ki**2,r.nu
        self.ib,self.X,self.half=r.ni,r.g["x"],Q(1,2)
        self.g=dict(**r.g,p0=r.g["P0"])
    def __getattr__(self,name):
        return getattr(self.parent,name)
    def diff(self,x,name):
        return x.derivative(self.idx[name])
    def coeff(self,x,**kw):
        if len(kw)==2:
            return self.parent.coeff(x,kw["u"],kw["v"])
        assert kw=={"u":0}
        return x.subs({"u":0})


class Definite(Metric):
    def sources(self):
        r=self.r
        self.znames=("u","v")
        src=r.source
        sub=list(r.parent.g.values())
        sub[r.idx["v"]]=r.v-r.sigma*r.u
        def shear(f):
            return self.series({j:r.red(v.compose(*sub)) for j,v in f.items() if j<=self.high})
        x,z=self.series({1:r.u}),self.series({1:r.v})
        y=z-x*r.sigma
        vol=shear(src.S)
        sj=vol*shear({0:r.g["I2"],2:r.g["I4"]*r.q,4:r.g["I6"]*r.q**2})
        sb=shear(src.betaS)
        omega=shear(src.io)
        self.w=[-omega*y,omega*(x-y*r.sigma)+x*r.D(r.sigma)]
        self.gamma=[sb*(x-y*r.sigma)-sj*z,sb*y+sj*x]
        self.N=shear(src.GS)+omega*shear(src.IS)
        self.volume=vol

    def fixed(self,m):
        r=self.r
        d=m-1
        raw=[self.rows.get((m,j),r.zero)/(m+1) for j in range(m)]
        f=[r.red(sum((c*comb(j,i)*r.sigma**(j-i) for j,c in enumerate(raw) if j>=i),r.zero))
           for i in range(m)]
        rows={f"C{m}{j}":f[j] for j in range(2,m)}
        rows[f"Q{m}"]=r.red(d*r.nu*f[0]+r.D(f[1])-2*self.p*f[1])
        return rows


def test():
    r,prev=raw(4)
    t=reduce(r,prev)
    t["M"]=step(r,t)
    t["N"]=lower(r,t,prev["C43"],"drop43")
    verify(r,Sources(r),t,prev)


def verify(r,src,t,prev):
    m=Definite(View(r,src),3)
    m.run()
    m.check_last()
    print("first block sizes",[[len(x) for x in z] for z in m.shapes.values()])
    p,y,X=(r.g[k] for k in ("P0","T0","x"))
    G=p*p+y*y
    s={}
    for i in (2,3,4):
        s.update(m.fixed(i))
    Q2=s["Q2"]
    assert t["Q"]==Q2
    print("Fixed coordinates, sizes",[(k,len(v),len(prev[k]) if k in prev else None) for k,v in s.items()])
    for name in ("C32","Q3","C43"):
        z=s[name]
        print(name,len(z))
        for j in range(6,1,-1):
            a,b=[z.derivative(r.idx[c+str(j)]) for c in "PT"]
            if a or b:
                print("top",j,str(a)[:140],str(b)[:140])
                break
    for name,key in [("C","C32"),("M","Q3"),("N","C43")]:
        z=s[key]-t[name]
        print("Residual",name,len(z))
        def D(v,j):
            for _ in range(j):
                v=r.D(v)
            return v
        for n in range(5,1,-1):
            if name=="N" and n==4:
                z=r.red(z+2*r.k**2*D(t["M"],1)/15)
            if name=="N" and n==3:
                z=r.red(z-2*r.k**2*(X+2*p)*t["M"]/15)
            if n==2:
                prev=z
                a=r.zero
                k=r.idx["P2"]
                while (j:=z.degrees()[k])>0:
                    u=z
                    for i in range(j):
                        u=u.derivative(k)/(i+1)
                    u,b=divmod(u*3/8,p)
                    if b:
                        print("leftover",len(b))
                        break
                    u*=r.g["P2"]**(j-1)
                    z=r.red(z-u*Q2)
                    assert z.degrees()[k]<j
                    a+=u
                print("Q0",len(a),"remainder",len(z))
                if not z:
                    assert prev==r.red(a*Q2)
                    break
            a,b=[z.derivative(r.idx[c+str(n)]) for c in "PT"]
            if not (a or b):
                continue
            L,E=divmod(r.red(a*p+b*y),G)
            R,S=divmod(r.red(a*y-b*p),G)
            assert not E and not S
            L=r.red(L*3/8)
            print("degree",n,"Q",len(L),str(L)[:160],"C",len(R),str(R)[:160])
            z=r.red(z-L*D(Q2,n-2)-(R*D(t["C"],n-3) if n>=3 else r.zero))
        print("remainder",len(z))
        assert not z
    print("PASS. Metric Q,C,M,N give every reduced identity tested, with free jet symbols.")


if __name__=="__main__":
    try:
        test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Definite metric test unfinished.")
        sys.exit(3)
