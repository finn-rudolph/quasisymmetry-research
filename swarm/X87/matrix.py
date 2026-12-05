"""Symbolic variable-curvature variation. Export in x=-sigma, h=kappa^-2."""
import sympy as sp

from boozer import Geometry, Sources, UPPER, general_variation


def variations():
    r = general_variation()
    src = Sources(r)
    base = Sources(r, {s: 0 for s in UPPER})
    full = Geometry(r,src)
    low = Geometry(r,base)
    g = r.g
    quintic = sum((g[name]*r.u**(5-i)*r.v**i for i,name in enumerate(UPPER[:6])),r.zero)
    dg6 = r.red(src.Gcoef[6]-base.Gcoef[6])
    assert r.red(dg6+g["I2"]*g["j4"]/3+r.nu*g["I6"]+g["pp4"]/6) == 0
    assert src.beta == base.beta
    assert r.red(src.IS[6]-base.IS[6]-g["I6"]*r.q**3) == 0
    assert r.red(src.GS[5]-base.GS[5]+2*quintic) == 0
    rows = full.level(5,difference=low)
    assert full.V[5][2] == 0 and r.red(full.V[5][0]-r.ki*quintic) == 0
    assert all(sum(mon[r.idx[nm]] for nm in UPPER) == 1 for p in rows.values() for mon in p.monoms())
    assert all(p.derivative(r.idx["pp4"]) == 0 for p in rows.values())
    return r,rows


def dimensionless(r,rows):
    syms = {name: sp.Symbol(name) for name in r.names+["h","j","i"]}
    s = syms
    s["nu"] = s["ni"] = sp.Integer(1)
    s["j4"],s["I6"] = s["j"],s["i"]
    def convert(p):
        out = sp.S.Zero
        for mon,c in p.to_dict().items():
            ex = mon[r.idx["L"]]-mon[r.idx["k"]]
            assert ex%2 == 0
            term = sp.Rational(int(c.p),int(c.q))*s["h"]**(ex//2)
            for name,power in zip(r.names,mon):
                if power and name not in ("L","k"):
                    term *= s[name]**power
            out += term
        return sp.expand(out)
    out = {}
    for name,p in rows.items():
        normalized = r.red(6*r.ki**2 * (r.ni**2 if name=="Q5" else r.ni) * p)
        for mon in normalized.monoms():
            assert mon[r.idx["nu"]]-mon[r.idx["ni"]]+mon[r.idx["j4"]]+mon[r.idx["I6"]] == 0
        out[name] = convert(normalized)
    return out


if __name__ == "__main__":
    ring,raw = variations()
    print("E5 mean delta G6 = -I2*j4/3 - nu*I6 - pp4/6; delta beta through degree 4 = 0.")
    print("Rows normalized by 6h/nu (C) or 6h/nu^2 (Q); j=j4/nu, i=I6/nu.")
    dim = dimensionless(ring,raw)
    for nm,p in dim.items():
        print(nm, sp.collect(p,sp.symbols("g50 g41 g32 g23 g14 g05 j i"),func=sp.factor))
