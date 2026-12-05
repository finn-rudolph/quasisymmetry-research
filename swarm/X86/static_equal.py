"""The static W graph at F=0, including its multiplicity along the exponential solution."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X84"))
from stationary_chart import Chart, table
from tie_balance import Ring, Q
from axial_free import expr
import sympy as sp


class Static(Chart):
    def __init__(self, engine, small, order):
        self.engine = engine
        self.r = r = Ring(["c", "ic", "d", "id", "k", "n", "b0"],
                          ["c", "d"], small, order)
        g = r.g
        c, d, k, n, b0 = (g[i] for i in ("c", "d", "k", "n", "b0"))
        U = Q(1, 8) + k*c
        V = Q(1, 8) - k*d + n
        z = k*U + b0
        w = r.red(((U+V)/8 - 2*U*V - d*z)*g["ic"])
        third = r.red(((Q(1, 8)-2*V)*z-U*w)*g["id"])
        dk = b0*g["ic"]
        self.field = {}
        self.put("c", U)
        self.put("d", V)
        self.put("k", dk)
        self.put("n", w + dk*d + k*V)
        self.put("b0", third - dk*U - k*z)
        self.profile = {}
        self.jets = self.make_jets()
        assert r.red(self.jets["c2"] - z) == r.zero
        assert r.red(self.jets["d2"] - w) == r.zero
        assert not self.row("C3") and not self.row("W11")

    def row(self, key):
        r = self.r
        val = r.zero
        for tpower, _, apower, factors, coefficient in table(self.engine, key):
            if tpower or apower:
                continue
            term = r.one*coefficient
            for name, power in factors:
                term = r.red(term*self.jets[name]**power)
            val += term
        return r.red(val)


def main(engine):
    ch = Static(engine, ["n", "b0"], 1)
    r = ch.r
    rows = {k:ch.row(k) for k in ("W30", "W31", "H30")}
    at = dict.fromkeys(r.small, 0)
    assert all(not f.subs(at) for f in rows.values())
    w = rows["W30"]
    for k, f in rows.items():
        minor = r.red(w.derivative("n")*f.derivative("b0") - w.derivative("b0")*f.derivative("n"))
        assert not minor, (k, minor)
    print("Exponential base: W30, W31, H30 vanish. After W30, their first b0 derivatives vanish identically in k.")
    print("W30 n pivot at k=0", sp.factor(expr(ch, w.derivative("n").subs({"k":0}))))

    # Use ordinary total degree in (k,b0,n) for the intersection of the branches.
    ch = Static(engine, ["k", "n", "b0"], 3)
    n, k, b0, c, d = sp.symbols("n k b0 c d")
    W, B, H = [sp.Poly(expr(ch, ch.row(i)), n, k, b0) for i in ("W30", "W31", "H30")]
    pivot = W.coeff_monomial(n)
    def degree(p, j):
        return sum(v*n**a*k**b*b0**h for (a,b,h),v in p.terms() if a+b+h == j)
    n1 = sp.factor(-degree(W,1).subs(n,0)/pivot)
    n2 = sp.factor(-degree(W,2).subs(n,n1)/pivot)
    def third(p):
        assert sp.factor(degree(p,1).subs(n,n1)) == 0
        p1 = p.coeff_monomial(n)/pivot
        f2 = degree(p,2)-p1*degree(W,2)
        assert sp.factor(f2.subs(n,n1)) == 0
        return sp.factor((degree(p,3)-p1*degree(W,3)+n2*f2.diff(n)).subs(n,n1))
    cubic = third(B)
    print("W31 cubic after W30", cubic)
    print("H30 cubic after W30", third(H))
    quotient = sp.factor(cubic/((k/8+b0)*b0**2))
    assert quotient and not ({k,b0} & quotient.free_symbols)
    print("unit of W31 / (z b0^2) at the crossing", quotient)
    print("complete")


if __name__ == "__main__":
    main(sys.argv[1])
