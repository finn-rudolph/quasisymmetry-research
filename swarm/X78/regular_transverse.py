"""First transverse coefficient at X75's regular zero-sum divisor, using raw harmonic rows.

x,Y,P=DY are actual bounded state functions. s=(c+d)/t and z=(D²Y-xP)/t.
Work modulo t², where t=1/k; t may be ramified at the generic point.
"""
from pathlib import Path
import sys
from functools import lru_cache

from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X75"))
from alt1_faces import raw, PARAMS


class Normal:
    def __init__(self, parabolic=False):
        names = ("x", "Y", "P", "b", "h", "g") + tuple("s"+str(j) for j in range(8)) + tuple("z"+str(j) for j in range(8))
        self.ring = C = fmpq_mpoly_ctx.get(names)
        self.v = g = dict(zip(names,C.gens()))
        x,Y,P,b,h = C.gens()[:5]
        zero,one = C.constant(0),C.constant(1)
        self.d0 = {0:h-x*x, 1:P, 2:x*P}
        self.d0.update({names.index(v+str(j)):g[v+str(j+1)] for v in ("s","z") for j in range(7)})
        self.d1 = {0:2*b*Y, 2:g["z0"]}
        if parabolic:
            h = zero
            self.d0[0] = -x*x
            self.d0[2] = x*(P+2*b*g["g"])
        self.env = env = {v:(zero,zero) for v in PARAMS}
        for v,p in dict(hF=h,hFF=5*h,hFFF=11*h,hFFFF=6*h,omF=4,lFF=-4,mFFF=8).items():
            env[v] = (one*p,zero)
        if parabolic:
            om=g["g"]
            env.update({v:(p,zero) for v,p in dict(omG=om,lFG=-2*om,lGG=-om**2,mFFG=6*om,
                                                     mFGG=4*om**2,mGGG=2*om**3).items()})
        for pref,sign in (("Q",1),("Qb",-1)):
            q0,q1 = sign*Y*fmpq(1,2),g["s0"]*fmpq(1,2)
            for j in range(7):
                env[pref+str(j)] = (q0,q1)
                q0,q1 = (self.der(q0,self.d0)-sign*2*Y*q0,
                         self.der(q1,self.d0)-2*x*q1+self.der(q0,self.d1)+sign*2*(b*q0-Y*q1))

    def der(self,f,field):
        return sum((f.derivative(i)*rhs for i,rhs in field.items()),self.ring.constant(0))

    def row(self,name):
        C=self.ring
        x,b=self.v["x"],self.v["b"]
        zero,one=C.constant(0),C.constant(1)
        terms=raw(name)
        top=max(key[0] for key in terms)
        @lru_cache(None)
        def prod(vs):
            if not vs:
                return one,zero
            a,b1=prod(vs[:-1]); c,d=self.env[vs[-1]]
            return a*c,a*d+b1*c
        o0=o1=zero
        for (k,xp,bp,mon),q in terms.items():
            shift=top-k
            assert shift%2==0
            if shift>2:
                continue
            f=fmpq(q.numerator,q.denominator)*x**xp*b**bp
            vs=[]
            for v,e in mon:
                if v=="I":
                    f*=(-1)**(e//2)
                else:
                    vs += [v]*e
            a,b1=prod(tuple(vs))
            if shift==0:
                o0+=f*a
                o1+=f*b1
            else:
                o1+=f*a
        assert not o0,(name,o0)
        return o1

def main():
    m=Normal("--parabolic" in sys.argv)
    for name in ("C3","L4_W11","W30","W31","H30","H31","H32","H33","H40","H41","H42","H43","H44"):
        print(name,m.row(name),flush=True)

if __name__=="__main__":
    main()
