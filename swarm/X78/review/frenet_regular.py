"""Referee's own check of X78 regular_center.md (first transverse coefficient), from the raw rows.

Own Frenet dictionary (derived in REVIEW.md from X64 polys/README conventions): K0=Kb0=kappa=1/T, u0=ub0=T,
g0=a*kappa, gb0=b*kappa, a=x+beta T^2, b=x-beta T^2 (T^2=t=1/k), Q0=c=(S+Y)/2, Qb0=d=(S-Y)/2,
Q_{j+1}=(D+2sp)Q_j, Qb_{j+1}=(D-2sp)Qb_j, sp=i tau=beta T^2-Y, DT/T=S-x, Dx=hF-x^2+2 beta T^2 Y-beta^2 T^4.
Rows: X64 C3.txt and X73 res_L45.json only (no lane code). Polarized: H30=sum_j L4_H{j}{3-j},
H40=sum_j L5_H{j}{4-j}, W30=L5_W12+L5_W21, W11=L4_W11; I stripped from W rows.
"""
import json, sys
from fractions import Fraction
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
PARAMS = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


def load_rows():
    rows = {}
    poly = sp.Poly(sp.sympify((ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")))
    gens = [str(g) for g in poly.gens]
    rows["C3"] = [(Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)), [(gens[i], e) for i, e in enumerate(m) if e])
                  for m, c in poly.terms()]
    for name, tl in json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text()).items():
        out = []
        for n, d, f in tl:
            fac = dict(f)
            if "_W" in name:
                assert fac.pop("I") == 1
            else:
                assert "I" not in fac
            out.append((Fraction(n, d), list(fac.items())))
        rows[name] = out
    return rows


def run(parabolic, N=2):
    J = 10
    names = ["T", "x", "b", "Y", "P"] + PARAMS + [f"s{j}" for j in range(J)] + [f"z{j}" for j in range(J)] + ["g"]
    R = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, R.gens()))
    T, x, b, Y, P = (G[k] for k in "T x b Y P".split())
    zero, one = R.constant(0), R.constant(1)
    h = zero if parabolic else G["hF"]
    g = G["g"] if parabolic else zero
    S = T**2 * G["s0"]
    field = {"T": T * (S - x), "x": h - x**2 + 2*b*T**2*Y - b**2*T**4, "Y": P, "P": x*(P + 2*b*g) + T**2*G["z0"]}
    for j in range(J - 1):
        field[f"s{j}"] = G[f"s{j+1}"]
        field[f"z{j}"] = G[f"z{j+1}"]
    MAXT = 2 * N + 12   # keep T powers below this (rows have top weight <= 8 in kappa)

    def trunc(f):
        return R.from_dict({e: c for e, c in f.to_dict().items() if e[0] <= MAXT}) if f != 0 else f

    def D(f):
        out = zero
        for k, v in field.items():
            i = names.index(k)
            df = f.derivative(i)
            if df != 0:
                out += df * v
        return trunc(out)

    prof = {p: G[p] for p in PARAMS}
    if parabolic:
        o = G["g"]
        prof.update(hF=zero, hFF=zero, hFFF=zero, hFFFF=zero, omF=R.constant(4), omG=o, lFF=R.constant(-4),
                    lFG=-2*o, lGG=-o**2, mFFF=R.constant(8), mFFG=6*o, mFGG=4*o**2, mGGG=2*o**3)
    else:
        prof.update(hFF=5*h, hFFF=11*h, hFFFF=6*h, omF=R.constant(4), omG=zero, lFF=R.constant(-4), lFG=zero,
                    lGG=zero, mFFF=R.constant(8), mFFG=zero, mFGG=zero, mGGG=zero)
    spn = b*T**2 - Y
    a_, b_ = x + b*T**2, x - b*T**2
    # values as (kappa weight, polynomial in T): monomial value = kappa^w * poly
    val = {"K0": (1, one), "Kb0": (1, one), "u0": (-1, one), "ub0": (-1, one), "g0": (1, a_), "gb0": (1, b_)}
    q, qb = (S + Y) * fmpq(1, 2), (S - Y) * fmpq(1, 2)
    for j in range(8):
        val[f"Q{j}"], val[f"Qb{j}"] = (0, q), (0, qb)
        q, qb = D(q) + 2*spn*q, D(qb) - 2*spn*qb
    for p in PARAMS:
        val[p] = (0, prof[p])

    def row(terms):
        top = max(sum(val[v][0]*e for v, e in m) for _, m in terms)
        out = zero
        for c, m in terms:
            w = sum(val[v][0]*e for v, e in m)
            f = R.constant(fmpq(c.numerator, c.denominator))
            for v, e in m:
                f = trunc(f * val[v][1]**e)
            out += f * T**(top - w)   # normalized row = kappa^{-top} * row, kappa = 1/T
        return trunc(out)

    def coef(f, k):
        return R.from_dict({(0,)+e[1:]: c for e, c in f.to_dict().items() if e[0] == k}) if f != 0 else f

    rows = load_rows()
    pol = {
        "C3": rows["C3"], "W11": rows["L4_W11"],
        "H30": sum((rows[f"L4_H{j}{3-j}"] for j in range(4)), []),
        "H40": sum((rows[f"L5_H{j}{4-j}"] for j in range(5)), []),
        "W30": rows["L5_W12"] + rows["L5_W21"],
    }
    # sum of term lists = sum of rows only if they share the same top weight; check it.
    for k, tl in pol.items():
        tops = set()
        if k in ("H30", "H40", "W30"):
            for j in range({"H30": 4, "H40": 5, "W30": 2}[k]):
                nm = {"H30": f"L4_H{j}{3-j}", "H40": f"L5_H{j}{4-j}", "W30": f"L5_W{j+1}{2-j}"}[k]
                tops.add(max(sum(val[v][0]*e for v, e in m) for _, m in rows[nm]))
            assert len(tops) == 1, (k, tops)
    ev = {k: row(tl) for k, tl in pol.items()}
    for k, f in ev.items():
        print(k, "T^0:", coef(f, 0), " | T^1:", coef(f, 1))
    F = ev["H30"] - fmpq(38, 3)*ev["C3"]
    Qc = ev["H40"] - fmpq(93, 2)*ev["C3"] - fmpq(13, 2)*F
    M = ev["W30"] - fmpq(35, 4)*ev["W11"]
    for nm, f in (("H4-H3-C3", Qc), ("W30-35/4 W11", M)):
        print(("parabolic " if parabolic else "h!=0 ") + nm, "T^0:", coef(f, 0), "T^1:", coef(f, 1), "T^2:", coef(f, 2))
    return R, G, ev, coef


if __name__ == "__main__":
    run(False)
    run(True)
