"""Sparse coefficient extraction shared by X162's checks.

Compute one desired coefficient at a time. k^i means the exact scaling
factor times z^(-i). A named jet of weight d contains z^(-d) times
a regular series. The retained range is located *after* all profile
substitutions and includes every term with nonzero coefficient.
"""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq_mpoly_ctx, fmpq
import cartesian as src


class Ring:
    def __init__(self, extra):
        self.names = extra.split()+["nu","ni"]+src.profiles+src.osc
        assert len(set(self.names))==len(self.names)
        self.ctx = fmpq_mpoly_ctx.get(self.names)
        self.g = dict(zip(self.names,self.ctx.gens()))
        self.z,self.o = self.ctx.constant(0),self.ctx.constant(1)
        self.n,self.h = self.get("nu ni")
        self.rules = [self.n*self.h-1]

    def get(self, s):
        return tuple(self.g[label] for label in s.split())

    def trim(self, f):
        for rel in self.rules:
            f = f % rel
        return f

    def sub(self, f, **kw):
        return self.trim(f.compose(*(kw.get(a,self.g[a]) for a in self.names)))

    def solve(self, eq, unknown):
        pivot = eq.derivative(unknown)
        assert pivot and not pivot.derivative(unknown),(unknown,pivot)
        # Inversions are checked in this ring before use, including
        # any powers of i, n, the leading tilt and its magnitude.
        conj = self.sub(pivot,nu=self.h,ni=self.n)
        square = self.trim(pivot*conj)
        recip = self.sub(square,nu=self.h,ni=self.n)
        norm = self.trim(square*recip)
        assert norm and norm.is_constant(),(unknown,pivot,norm)
        inv = self.trim(conj*recip)//norm
        assert self.trim(pivot*inv)==1
        val = self.trim(self.g[unknown]-inv*eq)
        assert not val.derivative(unknown)
        assert not self.sub(eq,**{unknown:val})
        return val

    def scaled(self, f, power, weights, ymax, fixed, y2):
        """Separate powers and jet products before mixing coefficients."""
        pairs = [(i,a,weights[a]) for i,a in enumerate(src.names) if a in weights]
        pos,neg = [src.names.index(s) for s in ("k","ki")]
        mp = [fixed.get(a,self.g.get(a,self.z)) for a in src.names]
        for a,d in zip(src.names,f.degrees()):
            if d>0:
                assert a in weights or a in fixed or a in self.g or a in {"k","ki"},a
        raw = defaultdict(dict)
        for powers,c in f.to_dict().items():
            diff = int(powers[pos]-powers[neg])
            assert diff%2==0
            deg = power-diff
            sig = []
            m = list(powers)
            m[pos]=m[neg]=0
            for i,a,w in pairs:
                if powers[i]:
                    sig.extend([a]*int(powers[i]))
                    deg -= int(powers[i])*w
                    m[i]=0
            if deg>ymax:
                continue
            block = raw[(deg,tuple(sig))]
            m = tuple(m)
            block[m]=block.get(m,0)+c*y2**(-diff//2)
        ans=[]
        for (deg,sig),data in raw.items():
            val = self.trim(src.ring.from_dict(data).compose(*mp))
            if val:
                assert deg>=0,(deg,sig,val)
                ans.append((deg,sig,val))
        return ans

    def evaluate(self, blocks, series, j):
        """[z^j] on all blocks, sharing finite products."""
        @lru_cache(None)
        def mon(sig,d):
            if not sig:
                return self.z if d else self.o
            factors = series[sig[0]]
            assert len(factors)>d, (d,sig,len(factors))
            return self.trim(sum((factors[r]*mon(sig[1:],d-r)
                                   for r in range(d+1) if factors[r]),self.z))
        return {k:self.trim(sum((v*mon(sig,j-i) for i,sig,v in eq if i<=j),self.z))
                for k,eq in blocks.items()}

