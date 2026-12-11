"""Compute the three chart residuals and their order groups directly from the field."""
from ast import literal_eval
from collections import defaultdict
from pathlib import Path
import re

from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
FIELD = ROOT / "swarm/M146/attach/rows/field.txt"
FROZEN = ROOT / "lean/QS/Data/TStar4.lean"
COORD = "t c d a u v e".split()
INVERSE = "ti ci di".split()
CONST = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
SOURCE = COORD + INVERSE + CONST
SOURCE_CTX = fmpq_mpoly_ctx.get(tuple(SOURCE))
HALF = fmpq(1, 2)


def field():
    """Compare each field component, including rational scale, to the frozen term table."""
    rows = {name: fmpq_mpoly(value, SOURCE_CTX) for name, value in re.findall(
        r"^poly (\w+) = ([^;]+);$", FIELD.read_text(), re.M)}
    lean = FROZEN.read_text()
    for name in ["D_" + p for p in COORD]:
        pattern = rf"def {name} : TermTable where\s+scale := 1 / (\d+)\s+chunks := \[([^\]]+)\]"
        scale, blocks = re.search(pattern, lean).groups()
        frozen_terms = {}
        for block in blocks.split(","):
            pattern = rf"def {block.strip()} : List .*? :=\s+(\[[^\]]+\])"
            for coeff, code in literal_eval(re.search(pattern, lean).group(1)):
                assert type(coeff) is int and type(code) is int and code >= 0
                powers = [0] * len(SOURCE)
                while code:
                    code, digit = divmod(code - 1, len(SOURCE))
                    powers[digit] += 1
                assert tuple(powers) not in frozen_terms
                frozen_terms[tuple(powers)] = fmpq(coeff, int(scale))
        assert SOURCE_CTX.from_dict(frozen_terms) == rows[name], name

    t, c, d, a, u, v, e = SOURCE_CTX.gens()[:7]
    dl, hF = SOURCE_CTX.gens()[10:12]
    sigma = dl*t + 2*(c-d)
    assert rows["D_t"] == t*(2*(c+d-a) - dl*t)
    assert rows["D_c"] == c*(u+sigma) and rows["D_d"] == d*(v-sigma)
    assert rows["D_a"] == hF - a**2 - 2*dl*t*c
    x = a + HALF*dl*t
    z = 2*(c-d) + HALF*dl*t
    assert rows["D_a"] + HALF*dl*rows["D_t"] == hF - x**2 - HALF*dl*t*z
    assert rows["D_u"] == rows["A"] + e - u**2 and rows["D_v"] == rows["A"] - e - v**2
    return rows


def jets(p):
    return [p + str(j) for j in range(4)]


def variables(names):
    ctx = fmpq_mpoly_ctx.get(tuple(names))
    return ctx, dict(zip(names, ctx.gens(), strict=True))


def cleared():
    """Compute F,G as polynomials in t,x and the ordinary Euler jets of ell,c,d."""
    rows = field()
    names = ["t", "x"] + jets("l") + jets("c") + jets("d") + INVERSE + CONST
    ctx, v = variables(names)
    t, x, c, d, ell = (v[n] for n in ("t", "x", "c0", "d0", "l0"))
    rates = {"t": 2*t, "ci": -v["ci"]**2*v["c1"], "di": -v["di"]**2*v["d1"], "ti": -2*v["ti"]}
    for p in "lcd":
        rates.update({p+str(j): v[p+str(j+1)] for j in range(3)})

    def D(f):
        # Every other variable lacking a rule is a coefficient-field constant.
        assert all(f.derivative(names.index(n)) == 0 for n in ("x", "l3", "c3", "d3"))
        theta_f = sum((rate*f.derivative(names.index(n)) for n, rate in rates.items()), ctx.constant(0))
        return -HALF*ell*theta_f

    sigma = v["dl"]*t + 2*(c-d)
    u = D(c)*v["ci"] - sigma
    velocity_d = D(d)*v["di"] + sigma
    r, s = D(u)+u**2, D(velocity_d)+velocity_d**2
    eta = HALF*(r-s)
    coordinates = [t, c, d, x-HALF*v["dl"]*t, u, velocity_d, eta]
    args = coordinates + [v[n] for n in INVERSE + CONST]

    def clear(f):
        # Collect Laurent monomials before taking the common denominator.
        offsets = [(names.index(pos), names.index(inv))
                   for pos, inv in zip(("t", "c0", "d0"), INVERSE, strict=True)]
        terms = defaultdict(fmpq)
        for exponents, coefficient in f.to_dict().items():
            exponents = list(exponents)
            for pos, inv in offsets:
                exponents[pos] -= exponents[inv]
                exponents[inv] = 0
            terms[tuple(exponents)] += coefficient
        terms = {ex: cf for ex, cf in terms.items() if cf}
        den = [max(0, -min(ex[i] for ex in terms)) for i in range(len(names))]
        numerator = ctx.from_dict({tuple(a+b for a, b in zip(ex, den, strict=True)): cf
                                   for ex, cf in terms.items()})
        return numerator, {n: power for n, power in zip(names, den, strict=True) if power}

    f = HALF*(r+s) - rows["A"].compose(*args, ctx=ctx)
    g = D(eta) - rows["D_e"].compose(*args, ctx=ctx)
    return names, {"F": clear(f), "G": clear(g)}


def chart_polys(universal, chart):
    names, rows = universal
    target = ["t"] + jets("x") + jets("l") + jets("p") + CONST
    ctx, v = variables(target)
    sub = {n: v[n] for n in ["t"] + CONST + jets("l")}
    sub["x"] = v["x0"]
    for inv in INVERSE:
        assert all(poly.derivative(names.index(inv)) == 0 for poly, _ in rows.values())
        sub[inv] = ctx.constant(0)
    for j in range(4):
        x, ell, p = (v[n+str(j)] for n in ("x", "l", "p"))
        total = x - HALF*ell  # theta^j(c+d)
        if chart == "Z":
            c = (total + HALF*p - HALF**2 * 2**j * v["dl"]*v["t"]) * HALF
        elif chart == "C":
            c = p
        elif chart == "D":
            c = total - p
        else:
            raise ValueError(chart)
        sub["c"+str(j)], sub["d"+str(j)] = c, total-c
    args = [sub[n] for n in names]
    result = {r: poly.compose(*args, ctx=ctx) for r, (poly, _) in rows.items()}
    if chart == "Z":
        result["S"] = -HALF*v["l0"]*v["x1"] - v["hF"] + v["x0"]**2 + HALF*v["dl"]*v["t"]*v["p0"]
    return target, result


b, q, X, L, P = sp.symbols("b q X L P")
PARAM = dict(zip(CONST, sp.symbols(CONST), strict=True))


def groups(universal, chart):
    """Return each affine bound i*b+j*q+k and its coefficient, including zero coefficients."""
    names, rows = chart_polys(universal, chart)
    symbols = (X, L, P, b, q) + tuple(PARAM.values())
    ell_jets, p_jets = jets("l"), jets("p")
    result = {}
    for name, row in rows.items():
        grouped = defaultdict(lambda: defaultdict(fmpq))
        for exponents, coefficient in row.to_dict().items():
            powers = dict(zip(names, map(int, exponents), strict=True))
            ell_degree = sum(powers[n] for n in ell_jets)
            p_degree = sum(powers[n] for n in p_jets)
            terms = grouped[(ell_degree, p_degree, -2*powers["t"])]
            if any(powers[n] for n in jets("x")[1:]):
                continue  # keep the order key; the coefficient at that order is zero
            ell_index = sum(j*powers[n] for j, n in enumerate(ell_jets))
            p_index = sum(j*powers[n] for j, n in enumerate(p_jets))
            monomial = (powers["x0"], ell_degree, p_degree, ell_index, p_index) + tuple(powers[n] for n in CONST)
            terms[monomial] += coefficient * (-1)**(ell_index + p_index)
        result[name] = {
            key: sp.Poly.from_dict({e: sp.Rational(str(c)) for e, c in terms.items() if c},
                                   symbols, domain=sp.QQ).as_expr()
            for key, terms in grouped.items()}
    return result
