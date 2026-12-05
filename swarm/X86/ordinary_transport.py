"""Fourth-order transport of position-scalar angular rows on the ordinary W graph."""
from affine_graph import Scalars,tables,graph,Rat
from functools import lru_cache
from hashlib import sha256
import sys
import sympy as sp


class Dual:
    def __init__(self,v,s):self.v,self.s=v,s
    @property
    def n(self):return bool(self.v.n or self.s.n)
    def __add__(self,b):return Dual(self.v+b.v,self.s+b.s)
    def __neg__(self):return Dual(-self.v,-self.s)
    def __sub__(self,b):return self+(-b)
    def __mul__(self,b):return Dual(self.v*b.v,self.v*b.s+self.s*b.v)
    def __truediv__(self,b):
        q=self.v/b.v
        return Dual(q,(self.s-q*b.s)/b.v)
    def __pow__(self,k):
        if k==0:return Dual(self.v**0,self.v-self.v)
        a=self.v**(k-1)
        ds=a*self.s
        return Dual(a*self.v,Rat(k*ds.n,ds.d))


class Direction:
    def __init__(self,position,sub=None):
        c,d=position
        data=dict.fromkeys("kap rho beta hF hFF hFFF hFFFF omG lFF lGG mFFF mFFG mFGG mGGG".split(),0)
        data.update({"c":c,"d":d})
        if sub:data.update(sub)
        self.base=p=Scalars(data)
        self.Z,self.O=(Dual(v,p.Z) for v in (p.Z,p.O))
        self.val={k:Dual(v,p.Z) for k,v in p.val.items()}
        self.uc=p.val["U"]/p.val["c"];self.vd=p.val["V"]/p.val["d"]
    def from_expr(self,x):return Dual(self.base.from_expr(x),self.base.Z)
    def scalar(self,terms,names):
        p=self.base;v=p.scalar(terms,names)
        if not terms:return self.Z
        ci,ci0,di,di0=(names.index(k) for k in ("c","ic","d","id"))
        def euler(i,j):
            other={e:f*(e[i]-e[j]) for e,f in terms.items() if e[i]!=e[j]}
            return p.scalar(other,names)
        return Dual(v,self.uc*euler(ci,ci0)+self.vd*euler(di,di0))


def diff(y,x):
    return Rat(y.n.derivative(x)*y.d-y.n*y.d.derivative(x),y.d**2)


def calc(engine,pos,sub=None,angular_only=False,rank=False):
    sc=Direction(pos,sub)
    p=sc.base
    keys=("W30","W31","H30","DH30","H41","H42")
    degree=3 if angular_only else 4
    t=tables("graded_"+engine,degree,sc,keys)
    _,ser,out=graph(t,sc,degree,("W30","W31"))
    def pair(row,j):return out[j][row],out[j+1][row] if j<degree else sc.Z
    c=Dual(p.val["c"],p.val["U"]);d=Dual(p.val["d"],p.val["V"])
    f41,g41=pair("H41",3);f42,g42=pair("H42",3)
    a={"H":pair("H30",2),"DH":pair("DH30",3),
       "c_sum":(c*(f41+f42),c*(g41+g42)),"d_difference":(d*(f41-f42),d*(g41-g42))}
    rr,hh=p.val["r"],p.val["h"]
    def zcoef(r,h):
        C=p.from_expr
        return -(h*r**2-C(16)*h*r+C(7)*h-C(3)*r**2-C(8)*r+C(19))/(C(32)*(C(3)*h*r-h-r-C(1)))
    R=p.from_expr(16)*(zcoef(rr,hh)-p.from_expr(2)*p.val["U"])
    V=p.from_expr(16)*(zcoef(hh,rr)-p.from_expr(2)*p.val["V"])
    ans={}
    rank_rows={}
    for name,(f,g) in a.items():
        assert not f.s.n,("nonconstant position coefficient",name)
        ans[name]=f.v
        if not angular_only:ans["T_"+name]=diff(f.v,"r")*R+diff(f.v,"h")*V+g.s
        if rank:
            # At f=0 its denominator is a unit, while derivatives of that
            # denominator multiply its vanishing numerator.
            rank_rows[name]=(g.v.d*f.v.n.derivative("r"),g.v.d*f.v.n.derivative("h"),f.v.d*g.v.n)
    return (p,ans,rank_rows) if rank else (p,ans)


def main(engine,c,d):
    p,ans=calc(engine,(int(c),int(d)))
    print("positions",c,d,"highest spatial degree",flush=True)
    for name,y in ans.items():
        payload=(str(y.n)+"/"+str(y.d)).encode()
        print(name,"terms",len(y.n),len(y.d),"sha256",sha256(payload).hexdigest(),flush=True)
    print("complete")


if __name__=="__main__":main(*sys.argv[1:])
