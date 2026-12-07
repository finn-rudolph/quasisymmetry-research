"""M162 brief: velocity-top constants of the raw rows after imposing K gb - Kb g = dl (w_0 fixed), i.e.
gb = (Kb g + dl) u (u = 1/K).  Raw velocity degree: g: 1; Q_j, Qb_j: j; K, Kb, u, ub, dl, constants: 0.  (This is the chart's
velocity grading in raw variables: a = g/K, b = gb/Kb = a + dl t.)  Question: does any profile constant other than
omF reach the top, and does omF reach the top of any row other than C3?  (If not, X88/M148's G = (omF-4)/(16tcd) at
the velocity boundary is C3's coefficient (4 - omF)|g|^2 = (2*2 - h_GG)|g|^2 and nothing else.)
Usage: swarm/sw run M162 swarm/M162/brief/raw_top2.py"""
import json, re
from collections import defaultdict
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq

ROOT = Path(__file__).resolve().parents[3]
CONST = ["hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
NQ = 8
names = ["K0", "Kb0", "u0", "ub0", "g0", "gb0", "dl", "I"] + CONST + [f"Q{j}" for j in range(NQ)] + [f"Qb{j}" for j in range(NQ)]
ctx = fmpq_mpoly_ctx.get(tuple(names))
V = dict(zip(names, ctx.gens()))
ix = {n: i for i, n in enumerate(names)}
VD = [0] * len(names)
VD[ix["g0"]] = 1
for j in range(NQ):
    VD[ix[f"Q{j}"]] = j
    VD[ix[f"Qb{j}"]] = j


def lnorm(p):
    out = defaultdict(lambda: fmpq(0))
    for e, c in p.to_dict().items():
        e = list(e)
        for a, b in ((ix["K0"], ix["u0"]), (ix["Kb0"], ix["ub0"])):
            m = min(e[a], e[b]); e[a] -= m; e[b] -= m
        out[tuple(e)] += c
    return ctx.from_dict({e: c for e, c in out.items() if c != 0})


def report(name, p):
    p = lnorm(p.compose(*[V[n] if n != "gb0" else (V["Kb0"] * V["g0"] + V["dl"]) * V["u0"] for n in names]))
    by = defaultdict(set)
    for e in p.monoms():
        d = sum(x * y for x, y in zip(e, VD))
        cm = "*".join(f"{n}^{e[ix[n]]}" if e[ix[n]] > 1 else n for n in CONST if e[ix[n]]) or "1"
        by[d].add(cm)
    top = max(by)
    print(f"{name}: top {top}; constants at top: {sorted(by[top])}; top-1: {sorted(by[top - 1])}", flush=True)


def from_terms(terms):
    out = ctx.constant(0)
    for num, den, mon in terms:
        m = ctx.constant(1)
        for v, k in mon:
            m *= V[v] ** k
        out += m * fmpq(num, den)
    return out


txt = (ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("\n", "").replace(" ", "")
c3 = ctx.constant(0)
for tm in re.findall(r"[+-]?[^+-]+", txt):
    sgn = -1 if tm.startswith("-") else 1
    m = ctx.constant(sgn)
    for f in tm.lstrip("+-").split("*"):
        if re.fullmatch(r"\d+(/\d+)?", f):
            nd = f.split("/")
            m *= fmpq(int(nd[0]), int(nd[1]) if len(nd) > 1 else 1)
        else:
            v, _, e = f.partition("^")
            m *= V[v] ** (int(e) if e else 1)
    c3 += m
report("C3", c3)
rows = json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text())
for k, v in rows.items():
    report(k, from_terms(v))


# ---- second question: in the top-1 layer, does l_FG occur only through k = 2 l_FG + omF omG ?
# (then the first two velocity layers see the profile only along the axis level F = 1: h_GG = omF, h_GGG = k,
#  and L_G = omG, L_GG = lGG, L_GGG = mGGG)
print("\n== top-1 layer with l_FG = (k - omF omG)/2 substituted (k a new symbol)")
ctx2 = fmpq_mpoly_ctx.get(tuple(names + ["k"]))
V2 = dict(zip(names + ["k"], ctx2.gens()))
ix2 = {n: i for i, n in enumerate(names + ["k"])}
ALONG = {"omF", "omG", "lGG", "mGGG", "k"}


def layer_consts(name, p, drop):
    p = lnorm(p.compose(*[V[n] if n != "gb0" else (V["Kb0"] * V["g0"] + V["dl"]) * V["u0"] for n in names]))
    top = max(sum(x * y for x, y in zip(e, VD)) for e in p.monoms())
    lay = ctx.from_dict({e: c for e, c in p.to_dict().items() if sum(x * y for x, y in zip(e, VD)) == top - drop})
    lay2 = lay.compose(*[V2[n] if n != "lFG" else (V2["k"] - V2["omF"] * V2["omG"]) * fmpq(1, 2) for n in names])
    cs = set()
    for e in lay2.monoms():
        cs.add("*".join(f"{n}^{e[ix2[n]]}" if e[ix2[n]] > 1 else n for n in CONST + ["k"] if e[ix2[n]]) or "1")
    off = sorted(c for c in cs if c != "1" and not set(c.replace("^2", "").replace("^3", "").split("*")) <= ALONG)
    print(f"{name}: top-{drop} constants {sorted(cs)}; NOT along F = 1: {off}", flush=True)


layer_consts("C3", c3, 1)
for k_, v in rows.items():
    layer_consts(k_, from_terms(v), 1)
