"""All round Hessians and meridional strains in the rotational Jordan sector.

Computes the full necessary system with no sampling of g,h or other data.
See rotation_round.md for the row operations and the guard.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path
import sys
from jordan import Poly, mon, compose, inverse_radius, poisson, power, setup

class Local:
    """A polynomial numerator over a single power of the unit h²+4."""
    cast_scalar=None
    unit=None

    def __init__(self,num,den=0,cancel=False):
        if cancel:
            while den and num:
                quotient,rest=divmod(num,self.unit)
                if rest:break
                num=quotient
                den-=1
        self.num=num
        self.den=den if num else 0

    @classmethod
    def cast(cls,v):
        return v if isinstance(v,cls) else cls(cls.cast_scalar(v))

    def __bool__(self):return bool(self.num)
    def __add__(self,other):
        other=Local.cast(other)
        if not self:return other
        if not other:return self
        d=max(self.den,other.den)
        return Local(self.num*unit_power(d-self.den)+other.num*unit_power(d-other.den),
                     d,cancel=True)
    __radd__=__add__
    def __neg__(self):return Local(-self.num,self.den)
    def __sub__(self,v):return self+(-Local.cast(v))
    def __rsub__(self,v):return (-self)+v
    def __mul__(self,other):
        other=Local.cast(other)
        return Local(self.num*other.num,self.den+other.den)
    __rmul__=__mul__
    def __truediv__(self,k):return Local(self.num/self.cast_scalar(k),self.den)
    def over_unit(self):return Local(self.num,self.den+1,cancel=True)

@lru_cache(None)
def unit_power(k):return Local.unit**k


def build(n,p,point_check=True,return_state=False):
    names=['h','g','j','v','k','s']
    cast,gens=setup(names,p)
    Local.cast_scalar=staticmethod(cast)
    Local.unit=gens[0]**2+4
    unit_power.cache_clear()
    c=Local.cast
    h,g,j,v,k,s=map(c,gens)
    Poly.scalar=staticmethod(c)
    Poly.degree=n
    w=mon(Q(1,2),2)+mon(Q(1,2),0,2)
    w2=Poly(w)
    A,Z=Poly(),mon(h,1)
    S=[c(0)]*(n+1);V=S.copy()
    S[0]=c(-2)
    output=[]
    for m in range(3,n+1):
        Poly.degree=m
        R=mon(1)+mon(1,1)
        Ri=inverse_radius()
        K=(m-2)//2
        hnew,profile={3:(j,v),4:(k,s)}.get(m,(c(0),c(0)))
        pr=V if m%2 else S
        pr[K]=profile
        q,r=w.dx(),w.dy()
        slope=(q*q+r*r)*g
        rho=(Ri*q-compose(S,w)*(1+slope)-compose(V,w)*(R*R-1-slope)).hom(m-2)
        w+=poisson(m,rho)
        q,r=w.dx(),w.dy()
        A+=(R*(r*r*(A.dx()-1)-q*r*(A.dy()+Z.dx())+q*q*(Z.dy()+1))*g).hom(m-1)
        Z+=(-A.dx()-Ri*A).hom(m-2).int_y()+mon(hnew,m-1)
        def closure():
            q,r=w.dx(),w.dy()
            D=A.dy()+Z.dx()
            return ((Ri*(q*D-2*r*(A.dx()-1))).dy()
                    -(Ri*(-r*D+2*q*(Z.dy()+1))).dx()).hom(m-2)
        if m>=5:
            base=closure()
            dr=base.dx().dx()+base.dy().dy()
            # Column for a unit fresh profile in Delta w_m.
            src=-power(w2,K)
            if m%2:src=src*mon(2,1)
            dc=2*(src.dy().dy()-src.dx().dx()+src.dx().dy()*h)
            first=dc[m-4,0]
            assert not first.den and first.num.is_constant()
            dprof=-dr.get((m-4,0),c(0))/first.num
            dh=-(dr.get((m-5,1),c(0))+dprof*dc.get((m-5,1),c(0)))/((m-1)*(m-2)*(m-3)*(m-4))
            Z+=mon(dh,m-1)
            w+=poisson(m,src)*dprof
            pr[K]=dprof
        left=closure()
        N=m-2
        x=left.get((N,0),c(0))/(2*m*(m-1))
        y=left.get((N-1,1),c(0))/(2*m*(m-1)*N)
        # -[[-2,h],[-h,-2]]^-1 times the two residuals.
        real=(2*x+h*y).over_unit()
        imag=(-h*x+2*y).over_unit()
        for l in range(m+1):
            w+=mon((imag if l%2 else real)*((-1)**(l//2)*comb(m,l)),m-l,l)
        left=closure()
        assert not left.get((N,0)) and not left.get((N-1,1))
        final=left.dx().dx()+left.dy().dy()
        if m>=5:
            assert not final.get((m-4,0)) and not final.get((m-5,1))
        new=[(i,z) for (i,_),z in sorted(final.items()) if z]
        output.extend(t for _,t in new)
        print('degree',m,'rows',[(len(z.num),int(z.num.total_degree()),z.den) for _,z in new],flush=True)
        if point_check and m==4:
            pred=(g*h+2*j)*(g*h+2*j)+(g*h*h+8*g-2*h*j)*(1+2*v)
            assert not (final[0,0]-4*pred.over_unit())
    if return_state:return names,output,(w,A,Z,S,V)
    return names,output

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',default=9,type=int)
    ap.add_argument('--prime',default=40009,type=int)
    ap.add_argument('--input')
    args=ap.parse_args()
    names,polys=build(args.n,args.prime)
    if args.input:
        from qslib.msolve import write_input
        c=Local.cast_scalar
        h,g,j,v,k,s=c(0).context().gens()
        guard=g*v*(h*h+4)
        write_input(Path(args.input),[z.num for z in polys],args.prime,variables=names,
                    guards=[guard],guard_weight=4)
    print('PASS',flush=True)

if __name__=='__main__':main()
