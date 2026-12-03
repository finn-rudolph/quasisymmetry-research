"""Laurent coefficients of unreduced harmonic rows at k=-4/t^2, Dt -> 1.
Run from the repository root with swarm/sw run X75 swarm/X75/pole_series.py.
Each component is stored with its nominal t exponent and Taylor coefficients.
"""
import argparse
import sys
from pathlib import Path
from collections import defaultdict
from functools import lru_cache

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X73"))
from pole_symbols import RESIDUALS, PARAMS


class Expansion:
    def __init__(self, n, fixed=None):
        self.n = n
        names = ["b", "X"] + [f"v{i}" for i in range(1, n+1)] + [f"z{i}" for i in range(n+1)] + sorted(PARAMS)
        self.ring = ring = fmpq_mpoly_ctx.get(tuple(names))
        g = dict(zip(names, ring.gens()))
        self.vars = g
        fix = {} if fixed is None else (fixed(g) if callable(fixed) else fixed)
        self.fixed = fix
        def coefficient(name):
            return fix.get(name, g[name])
        v = [ring.constant(1)] + [coefficient(f"v{i}") for i in range(1, n+1)]
        z = [coefficient(f"z{i}") for i in range(n+1)]
        b = coefficient("b")
        x = [coefficient("X")]
        for i in range(n):
            h = coefficient("hF") if i == 0 else ring.constant(0)
            h -= sum(x[j]*x[i-j] for j in range(i+1))
            if i >= 2:
                h -= b*z[i-2]*fmpq(1,4)
            h -= sum(v[j]*(i-j+1)*x[i-j+1] for j in range(1,i+1))
            x.append(h*fmpq(1,i+1))
        # With the Frenet frame chosen so K=1/t, Kbar=-4/t, the spin
        # correction to each Bishop quadrupole derivative is +/- (b/k-z).
        spin = [-u for u in z]
        if n >= 2: spin[2] -= b*fmpq(1,4)
        a = x.copy()
        ab = x.copy()
        if n >= 2:
            a[2] -= b*fmpq(1,4)
            ab[2] += b*fmpq(1,4)
        self.env = env = {}
        for var, degree, scale in [("K0",-1,1),("Kb0",-1,-4),("u0",1,1),("ub0",1,fmpq(-1,4))]:
            env[var] = (degree,[ring.constant(scale)])
        env["g0"] = (-1,a)
        env["gb0"] = (-1,[-4*u for u in ab])
        for sign, base, factor in [(1,"Q",fmpq(-1,16)),(-1,"Qb",-1)]:
            q = [2*u for u in v]
            for j in range(1,n+1):
                q[j] += 2*x[j-1]+sign*z[j-1]
            if n>=3: q[3] -= sign*b*fmpq(1,4)
            q = [u*factor for u in q]
            for j in range(7):
                degree = -1-j
                env[f"{base}{j}"] = (degree,q)
                dq = [(degree+i)*u for i,u in enumerate(q)]
                dq = self.product(v,dq)
                twist = self.product(spin,q)
                q = [u+(sign*twist[i-1] if i else 0) for i,u in enumerate(dq)]
        for var in PARAMS:
            env[var] = (0,[coefficient(var)])

    def product(self,a,b):
        n = min(len(a)+len(b)-1,self.n+1)
        if len(a)==1: return [a[0]*u for u in b[:n]]
        if len(b)==1: return [b[0]*u for u in a[:n]]
        return [sum(a[j]*b[i-j] for j in range(max(0,i+1-len(b)),min(i+1,len(a)))) for i in range(n)]

    def row(self, name):
        terms = defaultdict(lambda:defaultdict(lambda:self.ring.constant(0)))
        for a,d,mon in RESIDUALS[name]:
            shift, imag = 0, 0
            factor = self.ring.constant(fmpq(a,d))
            rest = []
            for var,power in mon:
                if var=="I":
                    imag += power
                    continue
                val,coef = self.env[var]
                shift += power*val
                if len(coef)==1:
                    factor *= coef[0]**power
                else:
                    rest.extend([var]*power)
            assert imag%2 == ("_W" in name)
            if imag//2%2: factor=-factor
            terms[shift][tuple(sorted(rest))] += factor
        floor = min(terms)
        ans = [self.ring.constant(0) for _ in range(self.n+1)]
        @lru_cache(maxsize=None)
        def prod(mono):
            if not mono: return [self.ring.constant(1)]
            return self.product(prod(mono[:-1]),self.env[mono[-1]][1])
        for shift,group in terms.items():
            off = shift-floor
            if off>self.n:continue
            for mono,factor in group.items():
                if factor:
                    for i,u in enumerate(prod(mono)[:self.n+1-off]):
                        ans[off+i] += factor*u
        return dict(enumerate(ans,floor))


def print_rows(n, rows):
    e = Expansion(n)
    for row in rows:
        series = e.row(row)
        print(row,flush=True)
        for i,value in series.items():
            if value:
                print(i,sp.factor(str(value).replace("^","**")) if len(value)<100 else f"{len(value)} terms",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("order",type=int,nargs="?",default=5)
    p.add_argument("rows",nargs="*",default=["C3","L4_W11","L5_W12","L5_W21"])
    args=p.parse_args()
    print_rows(args.order,args.rows)
