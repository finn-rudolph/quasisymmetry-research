"""Referee's own check of the leading residue equations on a logarithmically regular polar prime with bounded
positions (X75 regular_position_prime.md, used by X78 regular_center.md): C3 gives DS, the mixed difference gives
the cubic, and with S=0, omega_F=4, hFF=5h the radial/mixed rows fix the profiles. Own Frenet engine, raw rows.
"""
import sys
from math import comb
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flint import fmpq, fmpq_mpoly_ctx
from frenet_regular import load_rows, PARAMS

J = 9
names = ["T", "x", "b"] + PARAMS + [f"S{j}" for j in range(J)] + [f"Y{j}" for j in range(J)]
R = fmpq_mpoly_ctx.get(tuple(names))
G = dict(zip(names, R.gens()))
T, x, b = G["T"], G["x"], G["b"]
zero, one = R.constant(0), R.constant(1)
MAXT = 4


def trunc(f):
    return R.from_dict({e: c for e, c in f.to_dict().items() if e[0] <= MAXT}) if f != 0 else f


def make(Szero, prof):
    S = zero if Szero else G["S0"]
    Y = G["Y0"]
    h = prof["hF"]
    field = {"T": T*(S - x), "x": h - x**2 + 2*b*T**2*Y - b**2*T**4}
    for j in range(J-1):
        field[f"Y{j}"] = G[f"Y{j+1}"]
        if not Szero:
            field[f"S{j}"] = G[f"S{j+1}"]

    def D(f):
        out = zero
        for k, v in field.items():
            df = f.derivative(names.index(k))
            if df != 0:
                out += df*v
        return trunc(out)
    spn = b*T**2 - Y
    val = {"K0": (1, one), "Kb0": (1, one), "u0": (-1, one), "ub0": (-1, one), "g0": (1, x + b*T**2),
           "gb0": (1, x - b*T**2)}
    q, qb = (S + Y)*fmpq(1, 2), (S - Y)*fmpq(1, 2)
    for j in range(7):
        val[f"Q{j}"], val[f"Qb{j}"] = (0, q), (0, qb)
        q, qb = D(q) + 2*spn*q, D(qb) - 2*spn*qb
    for p in PARAMS:
        val[p] = (0, prof[p])
    return val


def polar(n, j, v):
    return sum(comb(j, a)*comb(n-j, v-a)*(-1)**(v-a) for a in range(max(0, v-n+j), min(j, v)+1))


def rowsets(rows):
    out = {"C3": [(1, "C3")], "W11": [(1, "L4_W11")]}
    for n in (3, 4):
        lev = n + 1
        for v in range(n+1):
            out[f"H{n}{v}"] = [(polar(n, j, v), f"L{lev}_H{j}{n-j}") for j in range(n+1)]
    for v in range(4):
        out[f"W3{v}"] = [(polar(3, j, v), f"L5_W{j}{3-j}") for j in (1, 2)]
    return out


def evaluate(val, rows, combo):
    tot = zero
    tops = set()
    for k, nm in combo:
        tops.add(max(sum(val[v][0]*e for v, e in m) for _, m in rows[nm]))
    assert len(tops) == 1
    top = tops.pop()
    for k, nm in combo:
        if k == 0:
            continue
        for c, m in rows[nm]:
            w = sum(val[v][0]*e for v, e in m)
            if top - w > MAXT:
                continue
            g = R.constant(fmpq(c.numerator, c.denominator)*k)
            for v, e in m:
                g = trunc(g*val[v][1]**e)
            tot += g*T**(top-w)
    return trunc(tot)


def lead(f):
    for k in range(MAXT+1):
        c = R.from_dict({(0,)+e[1:]: cc for e, cc in f.to_dict().items() if e[0] == k}) if f != 0 else zero
        if c != 0:
            return k, c
    return None, zero


rows = load_rows()
RS = rowsets(rows)
# 1) general S: C3 leading and mixed difference
prof = {p: G[p] for p in PARAMS}
val = make(False, prof)
ev = {k: evaluate(val, rows, v) for k, v in RS.items() if k in ("C3", "W30", "W31", "W11")}
for k, f in ev.items():
    o, c = lead(f)
    print("general S:", k, "leading T^%s" % o, ":", c if len(c) < 40 else f"{len(c)} terms", flush=True)

# cubic: substitute S1=F, S2=D F (Dx=h-x^2 at leading order) into W31 lead
import sympy as sp
X, S, h, f, o, g = sp.symbols("x S0 hF hFF omF omG")
F = (4-o)*X**2 - 3*X*S + 5*h - f - 2*g*h*X
DF = sp.diff(F, X)*(h - X**2) + sp.diff(F, S)*F
w31 = X**2*S - 4*X*S**2 - X*F - h*S + 8*S**3 + 2*S*F - DF
cubic_X75 = (8*S**3 - 10*X*S**2 - 2*o*X**2*S + (16-4*o)*X**3 - 6*h*g*X**2 - 4*h*g*X*S + (2*h*o + 2*h - 2*f)*X
             + (12*h - 2*f)*S + 2*h**2*g)
print("W31 lead after S1,S2 substitution minus X75 cubic:", sp.expand(w31 - cubic_X75), flush=True)

# 2) S=0 (S-bar=0, all jets in tO), omega_F=4, hFF=5h; two branches
for branch in ("h!=0", "h=0"):
    prof = {p: G[p] for p in PARAMS}
    prof["omF"] = R.constant(4)
    if branch == "h!=0":
        prof["omG"] = zero
        prof["hFF"] = 5*G["hF"]
    else:
        prof["hF"] = zero
        prof["hFF"] = zero
    val = make(True, prof)
    for k in ("W11", "H30", "H31", "H32", "H33", "W30", "W31", "H40", "H41", "H42", "H43", "H44"):
        o_, c = lead(evaluate(val, rows, RS[k]))
        print(branch, k, "lead T^%s" % o_, ":", c if len(c) < 60 else f"{len(c)} terms", flush=True)
