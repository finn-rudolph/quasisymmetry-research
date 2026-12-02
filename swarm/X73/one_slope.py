"""The intrinsic complex exception Da=0, Q Qbar != 0.

A Euclidean dilation sets delta/(hF-a^2)=1. Select the frame section K=1.
k=K Kbar, l=Dk/k, n=Dl. The level-three equation gives Dn at every k!=0.
This works in the Laurent polynomial ring, without dividing by a profile or by l.
"""
import argparse
from collections import defaultdict
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

from pole_symbols import RESIDUALS


class OneSlope:
    def __init__(self):
        names = ("k","ki","l","n","p","a","U","hFF","omF","omG","lFF","lFG","lGG",
                 "hFFF","hFFFF","mFFF","mFFG","mFGG","mGGG")
        self.ring = r = fmpq_mpoly_ctx.get(names)
        self.v = v = dict(zip(names,r.gens()))
        k,ki,l,n,p,a,U = list(v.values())[:7]
        self.unit = k*ki-1
        half = fmpq(1,2)
        self.env = dict(v, K0=r.constant(1), Kb0=k, g0=a, gb0=a*k+U,
                        u0=r.constant(1), ub0=ki, Q0=r.constant(half),
                        Qb0=half*(U+k*(2*a-k-l)), hF=a*a+U)
        self.twist = 2*(a-k)
        self.acc = p
        self.jets(2)
        c3 = self.eval("C3")
        assert c3.derivative(4) == -2*k*k
        self.acc = (half*ki**2*(c3+2*k*k*p)) % self.unit
        self.env["p"] = self.acc
        self.jets(2)
        assert not self.eval("C3")

    def D(self,f):
        k,ki,l,n = list(self.v.values())[:4]
        return (l*(k*f.derivative(0)-ki*f.derivative(1)) + n*f.derivative(2)
                + self.acc*f.derivative(3)) % self.unit

    def jets(self,to):
        for j in range(to):
            for base,sign in (("Q",1),("Qb",-1)):
                prev=self.env[f"{base}{j}"]
                self.env[f"{base}{j+1}"]=(self.D(prev)+sign*self.twist*prev) % self.unit

    def eval(self,name):
        total = self.ring.constant(0)
        powers = {}
        for n,d,mono in RESIDUALS[name]:
            term = self.ring.constant(fmpq(n,d))
            imag=0
            for var,e in mono:
                if var=="I":
                    imag=e
                    continue
                key=(var,e)
                if key not in powers:
                    powers[key] = self.env[var]**e % self.unit
                term = (term*powers[key]) % self.unit
            assert imag%2 == int("_W" in name)
            total += -term if (imag//2)%2 else term
        return total % self.unit

    def by_degree(self,f,idx):
        parts = defaultdict(dict)
        for exp,co in f.terms():
            e=list(exp)
            j,e[idx]=e[idx],0
            parts[j][tuple(e)] = co
        return {j:self.ring.from_dict(p) for j,p in parts.items()}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--level",type=int,default=4,choices=(4,5))
    parser.add_argument("--detail",action="store_true")
    args=parser.parse_args()
    O=OneSlope()
    print("Dn",len(O.acc),"terms; n degree",O.acc.degrees()[3],flush=True)
    print("partial_n Dn =",O.acc.derivative(3),flush=True)
    O.jets(4 if args.level==4 else 6)
    for name in ("L4_W11","L4_H03","L5_W12","L5_W21","L5_H22"):
        if int(name[1])>args.level:
            break
        f=O.eval(name)
        parts=O.by_degree(f,3)
        print(name,"terms",len(f),"parts by n",[(j,len(p)) for j,p in sorted(parts.items())],flush=True)
        print("top n coefficient",parts[max(parts)],flush=True)
        if args.detail and name=="L4_W11":
            print(f,flush=True)
