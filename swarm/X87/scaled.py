"""Regularized Frenet recurrence at infinity with h=kappa^-2.

A_m = X_m/k^(2m-3), B_m = Y_m/k^(2m-1), C_m = Z_m/k^(2m-2).
For bounded logarithmic speed, tilt and torsion these belong to the
valuation ring. Rows at physical level m+1 are returned multiplied by h^m.
"""
from flint import fmpq

from boozer import AxisRing, Sources


class FilteredRing(AxisRing):
    """Products in a truncated univariate series with multivariate coefficients."""
    def truncate_at(self,var,degree,other_rules):
        self.order_index=self.idx[var]
        self.order_symbol=self.g[var]
        self.order_limit=degree
        self.rules=[self.order_symbol**(degree+1)]+other_rules
        self.blocks={}

    def parts(self,p):
        key=id(p)
        if key not in self.blocks:
            groups={}
            for m,c in p.to_dict().items():
                j=m[self.order_index]
                if j<=self.order_limit:
                    groups.setdefault(j,{})[m]=c
            self.blocks[key]=(p,{j:self.ctx.from_dict(d) for j,d in groups.items()})
        return self.blocks[key][1]

    def mul(self,p,q):
        if not p or not q:
            return self.zero
        if min(len(p),len(q))<16 or p.degrees()[self.order_index]+q.degrees()[self.order_index]<=self.order_limit:
            return self.red(p*q)
        left,right=self.parts(p),self.parts(q)
        return self.red(sum((a*b for i,a in left.items() for j,b in right.items() if i+j<=self.order_limit),self.zero))


class ScaledGeometry:
    def __init__(self,ring,ell,tau,constants=None,*,h=None,tilt=None):
        self.r,self.ell,self.tau=ring,ell,tau
        self.h=ring.g["h"] if h is None else h
        # E5 and the sources use only scalar profiles and the transform.
        self.src=Sources(ring,constants)
        x=ring.g["x"] if tilt is None else tilt
        self.V={1:(ring.u,ring.v-x*ring.u,ring.zero)}
        self.sp,self.al={},{}
        self.prod=ring.mul if isinstance(ring,FilteredRing) else lambda a,b:ring.red(a*b)

    def put(self,m,v):
        self.V[m]=v
        for d in [j for j in self.sp if j>=m]:
            del self.sp[d]
        for d in [j for j in self.al if j>=m]:
            del self.al[d]
        if isinstance(self.r,FilteredRing):
            self.r.blocks.clear()

    def ds(self,degree,p):
        return self.r.red(self.r.D(p)+degree*self.r.nu*self.prod(self.ell,p))

    def spatial(self,m):
        r,h=self.r,self.h
        if m in self.sp:
            return self.sp[m]
        a,b,c=self.V.get(m,(r.zero,r.zero,r.zero))
        self.sp[m]=(r.red(h*self.ds(2*m-3,a)-self.prod(self.tau,b)+c),
                r.red(self.ds(2*m-1,b)+h*self.prod(self.tau,a)),
                r.red(self.ds(2*m-2,c)-a))
        return self.sp[m]

    def along(self,m):
        r,h=self.r,self.h
        if m in self.al:
            return self.al[m]
        out=list(self.spatial(m))
        for d,scale in self.src.io.items():
            if m-d in self.V:
                a,b,c=self.V[m-d]
                sc=r.red(h**d*scale)
                out[0]+=h*self.prod(sc,r.angle(a))
                out[1]+=self.prod(sc,r.angle(b))
                out[2]+=self.prod(sc,r.angle(c))
        self.al[m]=tuple(map(r.red,out))
        return self.al[m]

    def e12(self,m,angular=False):
        r,h=self.r,self.h
        v=self.V.get(m,(r.zero,r.zero,r.zero))[2]
        res=(r.angle(v)-h**(m-1)*self.src.IS[m] if angular else
             m*v-h**(m-1)*r.q*self.src.betaS.get(m-2,r.zero))
        for i,shape in self.V.items():
            if i>=m:
                continue
            a,b,c=(map(r.angle,shape) if angular else (i*v for v in shape))
            n,y,t=self.along(m-i)
            res=r.red(res+h*self.prod(n,a)+self.prod(y,b)+h*self.prod(t,c))
        return r.red(res)

    def e3(self,m):
        r,h=self.r,self.h
        out=self.spatial(m)[2]+self.along(m)[2]-h**(m-1)*self.src.GS[m]
        for i in range(1,m):
            n,y,t=self.along(m-i)
            a,b,c=self.spatial(i)
            out=r.red(out+self.prod(n,a)+self.prod(y,b)+h*self.prod(t,c))
        return r.red(out)

    def e4(self,m):
        """Normalized E4 at physical degree m-1, including the two new shape terms."""
        r,h=self.r,self.h
        out=-h**(m-1)*self.src.S[m-1]
        for i,vi in self.V.items():
            a,b,c=(p.derivative(r.idx["u"]) for p in vi)
            for j,vj in self.V.items():
                d=m+1-i-j
                if d<0:
                    continue
                x,y,z=(p.derivative(r.idx["v"]) for p in vj)
                if d==0:
                    out=r.red(out+self.prod(a,y)-self.prod(b,x))
                else:
                    n,q,t=self.spatial(d)
                    out=r.red(out+self.prod(self.prod(b,z)-self.prod(c,y),n)
                              +h*(self.prod(self.prod(c,x)-self.prod(a,z),q)
                                  +self.prod(self.prod(a,y)-self.prod(b,x),t)))
        return r.red(out)

    def level(self,m):
        r=self.r
        C=r.red(-self.e12(m)/m)
        self.put(m,(r.zero,r.zero,C))
        A=r.red(self.e3(m)/2)
        self.put(m,(A,r.zero,C))
        B=r.red(-self.e4(m).integral(r.idx["v"]))
        self.put(m,(A,B,C))
        assert self.e12(m)==self.e3(m)==self.e4(m)==0
        F,Fp=r.g["F"],r.g["Fp"]
        self.put(m,(A,B+F*r.u**m,C))
        d=m+1
        p=r.red(self.e12(d,True)-r.angle(self.e12(d))/d)
        R,rem=divmod(p,r.q)
        assert rem==0
        co=[r.coeff(R,m-1-j,j) for j in range(m)]
        slope=-r.nu*fmpq(m*(m-1),m+1)
        assert r.red(co[1].derivative(r.idx["F"])-slope)==0
        f=r.red((co[1]-slope*F)*r.ni*fmpq(m+1,m*(m-1)))
        assert f.degrees()[r.idx["F"]]<=0 and f.degrees()[r.idx["Fp"]]<=0
        self.put(m,(A,r.red(B+f*r.u**m),C))
        g,gd=co[0].derivative(r.idx["F"]),co[0].derivative(r.idx["Fp"])
        Q=r.red((m-1)*r.nu*r.red(co[0]+self.prod(g,f-F)+self.prod(gd,r.D(f)-Fp)))
        return {**{f"C{m}{j}":co[j] for j in range(2,m)},f"Q{m}":Q}


def ring(cap,depth=13):
    names=["h","ni","nu","J","x"]+[f"{s}{j}" for s in ("l","z") for j in range(depth+1)]
    r=AxisRing(names)
    g=r.g
    h,nu,ell,z=g["h"],g["nu"],g["l0"],g["z0"]
    r.rules=[h**(cap+1),g["ni"]*nu-1,g["J"]**2+1]
    r.k=r.ki=r.one
    r.nu,r.ni,r.sigma,r.tau=nu,g["ni"],r.zero,g["I2"]-nu
    r.derivatives.update(h=-2*h*nu*ell,x=nu*(1+g["x"]**2+h**2+2*h*z))
    for s in ("l","z"):
        r.derivatives.update({f"{s}{j}":nu*g[f"{s}{j+1}"] for j in range(depth)})
        r.last_jets.append(f"{s}{depth}")
    return r


def coeff(r,p,d,var="h"):
    ix=r.idx[var]
    mon=p.to_dict()
    vals={}
    for ex,v in mon.items():
        if ex[ix]==d:
            e=list(ex)
            e[ix]=0
            vals[tuple(e)]=v
    return r.ctx.from_dict(vals)


def orders(r,p):
    ix=r.idx["h"]
    return sorted({e[ix] for e in p.monoms()})


def solve_speed(r,cap):
    """Q2/h is monic in dot(l) at h=0; its h-adic implicit differential solution."""
    g=r.g
    geo=ScaledGeometry(r,g["l0"],g["I2"]+r.nu*g["z0"])
    q=geo.level(2)["Q2"]
    div,rem=divmod(q,g["h"])
    assert rem==0
    p=r.red(fmpq(3,2)*r.ni**2*div)
    l0=coeff(r,p,0)
    assert l0.derivative(r.idx["l1"])==1
    jetmax=max(j for j in range(13) if p.degrees()[r.idx[f"l{j}"]]>0)
    F=r.zero
    def composed(F):
        env=dict(g)
        env["l1"]=F
        r.derivatives["l0"]=r.red(r.nu*F)
        for j in range(2,jetmax+1):
            env[f"l{j}"]=r.red(r.ni*r.D(env[f"l{j-1}"]))
        return r.red(p.compose(*[env[s] for s in r.names]))
    # Q2 is available only through h^cap, hence the monic equation through h^(cap-1).
    for j in range(cap):
        error=coeff(r,composed(F),j)
        F=r.red(F-g["h"]**j*error)
    residual=composed(F)
    assert all(j>=cap for j in orders(r,residual))
    return F


def calc(r,cap,maxm,tag,solve=False):
    g=r.g
    if solve:
        f=solve_speed(r,cap)
        print("Q2 implicit speed term counts",[(j,len(coeff(r,f,j))) for j in orders(r,f)],flush=True)
    geo=ScaledGeometry(r,g["l0"],g["I2"]+r.nu*g["z0"])
    for m in range(2,maxm+1):
        for nm,p in geo.level(m).items():
            print(nm,[(j,len(coeff(r,p,j))) for j in orders(r,p)],flush=True)
            if not p:
                continue
            if tag:
                from euler_rows import SCRATCH
                data={str(j):str(coeff(r,p,j)) for j in orders(r,p)}
                import json
                (SCRATCH/f"{tag}_{nm}.json").write_text(json.dumps(data,separators=(",",":")))


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("cap",type=int)
    p.add_argument("order",type=int)
    p.add_argument("--solve",action="store_true")
    p.add_argument("--tag")
    o=p.parse_args()
    calc(ring(o.cap),o.cap,o.order,o.tag,o.solve)
