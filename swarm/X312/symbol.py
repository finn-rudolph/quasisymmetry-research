"""Leading derivatives in the flat metric rows.
Free-jet tests at the actual orders, and dual-number tests at higher orders.
"""
from flint import fmpq as Q
import sys
import traceback
from math import comb, factorial
from swarm.X157.disk import Ring
from swarm.X312.metric import Metric, rankone


class Linear(Ring):
    def __init__(self,b,h,X,top,K=1):
        m="x z dK dX fsource".split()
        ds=[f"{a}{j}" for a in 'pt' for j in range(2*top+2)]
        super().__init__(m+ds+[f"f{j}" for j in range(2,top+2)])
        x,z,dk,dx=self.get("x z dK dX")
        self.x,self.z=x,z
        self.half=Q(1,2)
        b,h,k=map(Q,(b,h,K))
        T=(b*b/k**2-X**2-b*h)*k/(2*b) if b else -h*k/2
        self.b,self.ib=self.const(b),self.const(1/b if b else 0)
        self.K=self.const(k)+dk
        self.r=self.const(1/k)-dk/k**2
        self.p=self.g["p0"]+X
        self.T=self.g["t0"]+T
        self.X=self.const(X)+(dx if b else self.zero)
        self.der["dK"]=2*k*(self.p-self.X)
        self.der["dX"]=2*X*dx+(2*b*b/k**3-2*b*T/k**2)*dk+2*b*self.g["t0"]/k
        for a in "pt":
            for j in range(2*top+1):
                self.der[f"{a}{j}"]=self.g[f"{a}{j+1}"]
        self.end=self.idx[ds[-1]]+1
        self.basep=self.const(X)
        self.baset=self.const(T)
        self.ki=self.const(1/k)
        self.top=top
        assert not self.red(self.K*self.r-1)
        assert not self.red(self.D(self.K)-2*self.K*(self.p-self.X))
        assert not self.red(self.D(self.X)-self.X**2-b*h+b*b*self.r**2-2*b*self.T*self.r)

    def red(self,v):
        if not v: return self.zero
        return self.ctx.from_dict({a:c for a,c in v.to_dict().items() if sum(a[2:self.end])<=1})


class High(Metric):
    def sources(self):
        r=self.r
        self.p=r.p
        x,z=r.x,r.z
        # The top derivative uses only these leading coefficients.
        self.volume=self.series({0:r.one})
        self.N=self.series({0:r.one,1:-2*x})
        self.gamma=[self.series({1:-z/2}),self.series({1:x/2})]
        self.w=[self.series({1:-r.X*x-r.b*z}),
                self.series({1:r.red((r.b*r.r**2-2*r.T*r.r)*x+r.X*z)})]


def check(r,m,d,p,y,ik,a="p",c="t"):
    # Fraction-free coefficient check of the symbol written in symbol.md.
    def pair(z,j):
        return r.diff(z,a+str(j)), r.diff(z,c+str(j))
    def eq(f,g):
        assert not r.red(f-g),(d,str(f)[:160],str(g)[:160])
    def same(A,B):
        for f,g in zip(A,B): eq(f,g)
    j=2*d-1
    norm=Q(8*(-1)**(d-1),factorial(d))
    for i in range(1,d+1):
        if i==1 and r.b: continue
        z=m.rows[d+1,i]
        same(pair(z,j+1),(r.zero,r.zero))
        assert all(z.degrees()[r.idx[b+str(l)]]<=0 for l in range(j+1,2*m.maxd+2)
                   for b in (a,c))
        t=norm*comb(d,i)*ik**(d-i)
        P,T=[(p,y),(-y,p),(-p,-y),(y,-p)][(i-1)%4]
        same(pair(z,j),(r.red(t*P),r.red(t*T)))
    if r.b:
        z=m.rows[d+1,0]
        u=sum((ik**(d-1-i)*(2*y*r.ib)**i for i in range(d)),r.zero)
        t=r.red(norm*r.ib*u)
        same(pair(z,j+1),(r.red(t*p),r.red(t*y)))
    else:
        z=r.der["f"+str(d+1)]
        same(pair(z,j+1),(r.zero,2*Q((-1)**(d-1),factorial(d))*ik**(d+1)))
    assert all(z.degrees()[r.idx[b+str(l)]]<=0 for l in range(j+2,2*m.maxd+2)
               for b in (a,c))
    for h in m.shapes[d]:
        assert all(h.degrees()[r.idx[b+str(l)]]<=0 for l in range(j+1,2*m.maxd+2)
                   for b in (a,c))


def run():
    for kind in "VL":
        r,m=rankone(kind)
        m.run()
        for d in range(1,4):
            check(r,m,d,r.g["p0"],r.g["t0"],r.r)
        print("Free jets",kind,"1 through 3 agree.")
    for b,h,x,k in [(2,2,-3,1),(-1,-1,1,2),(1,0,2,1),(0,1,0,1)]:
        top=7 if b else 5
        r=Linear(b,h,x,top,k)
        m=High(r,top)
        print("h,b,X,K",h,b,x,k,end=" d")
        for d in range(1,top+1):
            m.step(d)
            check(r,m,d,r.basep,r.baset,r.ki)
            print(" ",d,flush=True,end="")
        print(" agree.")
    print("PASS. All tested derivative orders and highest terms.")


if __name__=="__main__":
    try:
        run()
    except Exception:
        traceback.print_exc()
        print("FAIL. Leading term comparison unfinished.")
        sys.exit(3)
