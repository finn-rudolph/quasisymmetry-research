"""The two Hessian parameters as well as all six free initial shear data.

W_phys=d*w, Hess w=diag(ell,1), g=d². Normalized profile coefficients
are the original coefficients multiplied by d^(k-1). In this representation
the triangular pivots divide only by ell and nonzero rational numbers.
"""

import argparse
import json
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

from higher import NAMES, design, polys, setup


VARIABLES = NAMES+["ell", "g"]


class Laurent:
    """Poly(gens)*ell^shift, keeping the polynomial primitive in ell."""

    cast_poly = None
    gen = None

    def __init__(self, f, shift=0, extract=False):
        if f and extract:
            v = int(f.term_content().degrees()[-2])
            if v:
                f = f//ell_power(v)
                shift += v
        self.f = f
        self.shift = shift if f else 0

    @classmethod
    def cast(cls, v):
        return v if isinstance(v, cls) else cls(cls.cast_poly(v), extract=True)

    def __bool__(self):
        return bool(self.f)

    def __add__(self, other):
        other = self.cast(other)
        if not self.f:
            return other
        if not other.f:
            return self
        e = min(self.shift, other.shift)
        a = self.f*ell_power(self.shift-e) if self.shift != e else self.f
        b = other.f*ell_power(other.shift-e) if other.shift != e else other.f
        return Laurent(a+b, e, extract=self.shift == other.shift)

    __radd__ = __add__

    def __neg__(self):
        return Laurent(-self.f, self.shift)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = self.cast(other)
        return Laurent(self.f*other.f, self.shift+other.shift)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        assert other.f.is_constant() and other.f
        return Laurent(self.f/other.f, self.shift-other.shift)

    def __rtruediv__(self, other):
        return self.cast(other)/self

    def __pow__(self, n):
        return Laurent(self.f**n, self.shift*n)


@lru_cache(None)
def ell_power(n):
    return Laurent.gen**n


def make(n, p, reporter):
    cast, bare = setup(VARIABLES, p)
    Laurent.cast_poly = staticmethod(cast)
    Laurent.gen = bare[-2]
    ell_power.cache_clear()
    gens = list(map(Laurent.cast, bare))
    return polys(n, gens[-2], Q(1), Laurent.cast, gens[:6], reporter, slope_factor=gens[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--prime", type=int, default=40009)
    ap.add_argument("--msolve-input")
    ap.add_argument("--projected-support", help="save exact projected supports in the six non-Hessian coordinates")
    ap.add_argument("--guards", choices=["none", "all"], default="all")
    args = ap.parse_args()
    p = args.prime
    # Verification at a fixed, fully specified exact example with nonzero
    # lower Cauchy and profile data, independent of the generic normalization.
    a, d = Q(3), Q(2)
    test = dict(zip([(2,"f"),(2,"p"),(3,"f"),(3,"p"),(4,"p"),(5,"p")],
                    [Q(2),Q(-3),Q(1),Q(2),Q(-1),Q(-2)]))
    ref = design(args.n, a, d, test)[-1]
    values = [Q(2)/d, Q(-3)/d, Q(1)/d, Q(2), Q(-1), Q(-2)*d, a/d, d*d]
    def finite(q):
        if p:
            return q.numerator*pow(q.denominator,-1,p)%p
        from flint import fmpq
        return fmpq(q.numerator,q.denominator)
    point = dict(zip(VARIABLES, map(finite, values)))
    supports = []
    def report(m, eq, sec):
        stats = []
        for _, j, v in eq:
            expected = Q(ref[m-2]["residual"].get(str((m-1-j, j)), "0"))/d
            numeric = v.f.subs(point)
            assert numeric == Laurent.cast_poly(expected/((a/d)**v.shift))
            stats.append(dict(y=j, terms=len(v.f), degrees=list(map(int,v.f.degrees())),
                              total=int(v.f.total_degree()), ell_shift=v.shift))
            if args.projected_support:
                supports.append(dict(m=m,j=j,exponents=sorted({tuple(map(int,e[:6])) for e in v.f.monoms()})))
        print(json.dumps(dict(m=m, residuals=stats, sec=round(sec,3))), flush=True)
        if args.projected_support:
            Path(args.projected_support).write_text(json.dumps(dict(prime=p,variables=NAMES,rows=supports),separators=(",",":"))+"\n")
    defects = make(args.n, p, report)
    if args.msolve_input:
        from qslib.msolve import write_input
        polynomials = [r.f for _, _, r in defects]
        v0, ell, g = [Laurent.cast_poly(0).context().gen(i) for i in (1, 6, 7)]
        guards = [v0*ell*g] if args.guards == "all" else []
        write_input(Path(args.msolve_input), polynomials, p, variables=VARIABLES,
                    guards=guards, guard_weight=4)
    print("PASS")


if __name__ == "__main__":
    main()
