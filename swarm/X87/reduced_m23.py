"""Reconstruct the signed chart rows with M23 and compare complete polynomials."""
from flint import fmpq

from boozer import AxisRing
from reduced_faces import derive
from review.m23_laurent_compare import LOWER, UPPER, LaurentEngine
from spin_faces import converted_rows


class ReducedChart(LaurentEngine):
    def __init__(self,r):
        self.names,self.cnames=r.names,LOWER+UPPER
        self.ctx,self.idx=r.ctx,r.idx
        self.g=g=dict(r.g)
        self.red,self.dphi=r.red,r.D
        self.one,self.zero=r.one,r.zero
        self.u,self.v,self.q=r.u,r.v,r.q
        self.eta=fmpq(1)
        self.nu,self.nui=g["nu"],g["ni"]
        self.sig,self.tau=r.sigma,r.tau
        self.a,self.d,self.kap=r.ki,r.k,r.k
        self.b=r.red(r.k*r.sigma)
        g.update(L=r.ki, nui=self.nui, P0=r.red(r.ki*r.D(r.k)-r.nu*r.sigma),
                 k0=r.k, k1=r.D(r.k))
        self.iota={0:r.nu,2:g["j2"],4:g["j4"]}
        self.V,self.f,self.cond={},{},{}
        self.setB()
        self.first_order()


def build():
    ref,reference=derive()
    r=AxisRing(ref.names[:ref.idx["u"]])
    g=r.g
    k,ki,n,ni,J,R,Ri,G=(g[s] for s in ("k","ki","nu","ni","J","R0","Ri","F0"))
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni
    r.rules=[k*ki-1,n*ni-1,R*Ri-1,J**2+1]
    small=G*Ri
    x=g["s"]+J*ki**2
    p=(R+small)/2
    spin=(small-R)*J/2-ki**2
    ell=r.red(p-x)
    r.sigma,r.tau=-x,g["I2"]+n*spin
    r.derivatives.update(k=n*k*ell,ki=-n*ki*ell,Ri=-n*Ri**2*g["R1"],
                         F0=n*g["F1"],F1=n*g["F2"])
    r.derivatives["s"]=r.red(n*(1+x*x+ki**4+2*ki**2*spin)-J*r.D(ki**2))
    for j in range(6):
        r.derivatives[f"R{j}"]=n*g[f"R{j+1}"]
    r.last_jets.append("R6")
    e=ReducedChart(r)
    _,q=e.level(2)
    sep=q.derivative(r.idx["F2"])
    assert q==reference["Q2"] and sep==4*n**4/3
    r.derivatives["F1"]=r.red(-3*ni**3*(q-sep*g["F2"])/4)
    assert r.derivatives["F1"]==ref.derivatives["F1"]
    e=ReducedChart(r)
    assert e.level(2)[1]==r.zero
    cs,q3=e.level(3)
    C=cs[2]
    xi=r.red(q3+2*x*r.D(C))
    wp=r.red(xi-4*n*g["s"]*p*C)
    # From eliminating the third R derivative between C and Xi.
    c3=C.derivative(r.idx["R3"])
    x3=xi.derivative(r.idx["R3"])
    assert r.red(R*c3)==J*n**5*G
    H=r.red(G*xi+J*R*ni**5*x3*C)
    assert H.derivative(r.idx["R3"])==r.zero
    rows=dict(Q2=q,C32=C,Q3=q3,Xi=xi,Wp=wp,H=H)
    for nm,f in rows.items():
        assert f==reference[nm],nm
        print("M23 complete signed chart",nm,len(f),"terms",flush=True)
    return r,rows


def check_conversion(src,C):
    r,_,base=converted_rows()
    g=r.g
    x,p,t,J=g["x0"],g["l0"]+g["x0"],g["z0"]+r.ki**2,g["J"]
    F=r.red(p*p+t*t)
    clr=src.red(C*src.g["R0"]**3)
    assert clr.degrees()[src.idx["Ri"]]<=0
    def branch(epsilon):
        j=epsilon*J
        env=dict(g,J=j,s=r.red(x-j*r.ki**2),R0=r.red(p+j*t),F0=F,F1=r.red(r.ni*r.D(F)))
        for i in range(1,4):
            env[f"R{i}"]=r.red(r.ni*r.D(env[f"R{i-1}"]))
        assert all(clr.degrees()[src.idx[s]]<=0 for s in src.names if s not in env)
        return r.red(clr.compose(*[env.get(s,r.zero) for s in src.names],ctx=r.ctx))
    plus,minus=branch(1),branch(-1)
    assert r.red((plus+minus)/2)==base["C32r"]
    assert r.red(-J*(plus-minus)/2)==base["C32i"]
    print("M23 signed pullbacks match both full converted rows, at both choices of J.",flush=True)


if __name__=="__main__":
    src,rows=build()
    check_conversion(src,rows["C32"])
    print("M23_ALL_REDUCED_AND_CONVERTED_ROWS_MATCH")
