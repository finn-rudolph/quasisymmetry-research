"""Solve the radial and trace rows t-adically for S=c+d and D²Y at the flat parabolic profile.

Coefficients live in Q[x,1/x,Y,P,beta]. The implied equations are congruences of
bounded functions modulo integral powers of t and do not assume a series in the uniformizer.
"""
from collections import defaultdict
from flint import fmpq as Q, fmpq_mpoly_ctx
from functools import lru_cache
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"X75"))
from alt1_faces import raw, PARAMS

class Model:
    def __init__(self,N):
        self.N=N
        self.C=C=fmpq_mpoly_ctx.get(("x","ix","Y","P","b"))
        self.x,self.ix,self.Y,self.P,self.b=x,ix,Y,P,b=C.gens()
        self.zero=C.constant(0);self.one=C.constant(1)
        self.S=self.ser([])
        self.dp=self.ser([x*P])
        self.dx=self.ser([-x*x,2*b*Y,-b*b])
        self.dY=self.ser([P])
        self.params=dict.fromkeys(PARAMS,0)
        self.params.update(omF=4,lFF=-4,mFFF=8)

    def ser(self,items):
        return [self.one*q for q in (list(items)+[0]*(self.N+1))[:self.N+1]]

    def red(self,f):
        if not f or not (f.degrees()[0]>0 and f.degrees()[1]>0):
            return f
        terms=defaultdict(lambda:Q(0))
        for e,c in f.terms():
            i=min(e[0],e[1])
            terms[(e[0]-i,e[1]-i,*e[2:])]+=c
        return self.C.from_dict({k:c for k,c in terms.items() if c})

    def mul(self,A,B):
        return [self.red(sum((A[j]*B[n-j] for j in range(n+1)),self.zero)) for n in range(self.N+1)]

    def der(self,A):
        x,ix=self.x,self.ix
        logt=self.S[:];logt[0]-=x
        theta=[(2*j)*f for j,f in enumerate(A)]
        ds=self.mul(theta,logt)
        dx=self.mul([self.red(f.derivative(0)-ix*ix*f.derivative(1)) for f in A],self.dx)
        dy=self.mul([f.derivative(2) for f in A],self.dY)
        dp=self.mul([f.derivative(3) for f in A],self.dp)
        return [a+b+c+d for a,b,c,d in zip(ds,dx,dy,dp)]

    def env(self):
        out={}
        for pre,sgn in (("Q",1),("Qb",-1)):
            jets=self.S[:];jets[0]+=sgn*self.Y
            jets=[q*Q(1,2) for q in jets]
            spin=self.ser([-2*sgn*self.Y,2*sgn*self.b])
            for j in range(7):
                out[pre+str(j)]=jets
                jets=[f+g for f,g in zip(self.der(jets),self.mul(spin,jets))]
        return out

    @lru_cache(None)
    def grouped(self,name):
        rows=raw(name);top=max(key[0] for key in rows)
        h=defaultdict(lambda:self.zero)
        for (kp,xp,bp,mon),q in rows.items():
            assert (top-kp)%2==0
            shift=(top-kp)//2
            if shift>self.N:
                continue
            coef=self.x**xp*self.b**bp*Q(q.numerator,q.denominator)
            factors=[]
            for v,e in mon:
                if v=="I":
                    coef*=(-1)**(e//2)
                elif v in self.params:
                    coef*=self.params[v]**e
                else:
                    factors.extend([v]*e)
            h[(shift,tuple(sorted(factors)))]+=coef
        return {k:f for k,f in h.items() if f}

    def rows(self,names):
        env=self.env()
        @lru_cache(None)
        def prod(keys):
            if not keys:return self.ser([1])
            return self.mul(prod(keys[:-1]),env[keys[-1]])
        out={}
        for name in names:
            f=self.ser([])
            for (shift,keys),co in self.grouped(name).items():
                for j,q in enumerate(prod(keys)[:self.N+1-shift]):
                    f[j+shift]+=co*q
            out[name]=[self.red(u) for u in f]
        return out

    def normalize(self):
        for n in range(1,self.N+1):
            R=self.rows(("C3","H30"))
            U=R["H30"][n]-Q(38,3)*R["C3"][n]
            self.S[n]=self.red(-Q(3,4)*self.ix*U)
            self.dp[n]=self.rows(("L4_W11",))["L4_W11"][n]*Q(1,2)
        names=("C3","H30","L4_W11","W30","W31","H40")
        r=self.rows(names)
        assert not any(r["L4_W11"])
        assert all(not(f-Q(38,3)*c) for f,c in zip(r["H30"],r["C3"]))
        return r

def main():
    N=int(sys.argv[1]) if len(sys.argv)>1 else 3
    m=Model(N);r=m.normalize()
    if N>=3:
        c3=r["C3"]
        assert not c3[0]
        linear=c3[1]-2*m.b*m.Y
        assert all(e[2]+e[3]>=2 for e,a in linear.terms())
        assert all(e[2]+e[3]>=1 for e,a in c3[2].terms())
        mixed=r["W30"][:4]
        mixed[3]+=32*m.b**3
        assert all(n+2*(e[2]+e[3])>=4 for n,f in enumerate(mixed) for e,a in f.terms())
        print("C3/t forces v(Y)>=2 v(t); W30/t^3 then has residue -32 beta^3.",flush=True)
    # For Y,P=O(sqrt(t)), grade by t degree 2 and each small quadrupole degree 1.
    for name in ("C3","W30","W31","H40"):
        f=r[name]
        if name=="H40":
            f=[a-Q(93,2)*b for a,b in zip(f,r["C3"])]
        bins=defaultdict(lambda:m.zero)
        # last two symbols for y=Y/sqrt(t),p=P/sqrt(t) have the same names in this display
        for n,poly in enumerate(f):
            for e,c in poly.terms():
                deg=2*n+e[2]+e[3]
                if deg<=2*N:
                    bins[deg]+=m.C.term(c,e)
        print(name,[(j,str(g)) for j,g in sorted(bins.items()) if g],flush=True)
    for j in range(1,N+1):
        print("order",j,"number of terms S,DP",len(m.S[j]),len(m.dp[j]),flush=True)
if __name__=="__main__":
    main()
