"""M152 referee: own unit pivoting of the referee's type-(ii) equations (type2_singular_jet.out), exact over Q, in
both branches of the referee's own dilation split (x0 = 1; x0 = 0 with dl = 1; legitimate by homog.py).  Pivot rule:
among all (generator f, variable x) with f = c*x + g, c a nonzero rational, x not in g, and f with at most MAXTERMS
terms, take the one of least Markowitz cost (terms of f - 1) x (other generators containing x).  (A first rule,
"fewest terms first", blew the system up to 19 MB.)
substitute x = -g/c into all generators (python-flint compose; own code, no line of check.py).  Writes the
remaining generators as Singular input, for std modulo two primes (full_modp.py, mode "pivoted").
Branches "split" (x0 = 1; x0 = 0, dl = 1) or "dl1" (dl = 1 only: dl != 0 has weight 3, so no split is needed).
Usage: python own_pivots.py TYPE2_OUT OUTDIR [MAXTERMS [split|dl1]]"""
import re, sys, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx

VARS = ("v1,v2,v3,v4,v5,v6,v7,w0,w1,w2,w3,w4,w5,w6,w7,x0,x1,x2,x3,x4,x5,x6,x7,"
        "dl,hF,hFF,hFFF,hFFFF,omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG").split(",")
ctx = fmpq_mpoly_ctx.get(tuple(VARS), "lex")
G = dict(zip(VARS, ctx.gens()))
idx = {n: i for i, n in enumerate(VARS)}
TERM = re.compile(r"\s*([+-]?)\s*([^+-]+)")


def parse(s):
    s = s.replace(" ", "")
    out, pos = {}, 0
    while pos < len(s):
        m = TERM.match(s, pos)
        co, ex = Fraction(-1 if m.group(1) == "-" else 1), [0] * len(VARS)
        for f in m.group(2).split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fraction(f)
            else:
                mm = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                ex[idx[mm.group(1)]] += int(mm.group(3) or 1)
        out[tuple(ex)] = out.get(tuple(ex), 0) + co
        pos = m.end()
    return ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in out.items() if v})


def to_sing(f):
    terms = []
    for mon, co in zip(f.monoms(), f.coeffs()):
        m = "*".join(f"{VARS[i]}^{e}" if e > 1 else VARS[i] for i, e in enumerate(mon) if e)
        terms.append(f"({co})" + ("*" + m if m else ""))
    return "+".join(terms) if terms else "0"


out_txt, outdir = sys.argv[1], Path(sys.argv[2])
MAXTERMS = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
outdir.mkdir(parents=True, exist_ok=True)
eqs = []
for line in open(out_txt):
    p = line.split(" ", 3)
    if p[0] == "C" and not p[1].startswith("chk_") and p[3].strip() != "0":
        eqs.append(parse(p[3].strip()))
print(len(eqs), "equations", flush=True)
BR = {"split": (("x0eq1", {"x0": 1}), ("x0eq0_dl1", {"x0": 0, "dl": 1})), "dl1": (("dl1", {"dl": 1}),)}
for bname, fix in BR[sys.argv[4] if len(sys.argv) > 4 else "split"]:
    t0 = time.time()
    sub = [G[v] if v not in fix else ctx.constant(fix[v]) for v in VARS]
    I = [f.compose(*sub) for f in eqs]
    I = [f for f in I if not f.is_zero()]
    log = []
    while True:
        best = None
        occ = [sum(1 for f in I if f.degrees()[j] > 0) for j in range(len(VARS))]
        for i, f in enumerate(I):
            if len(f) > MAXTERMS:
                continue
            for j, e in enumerate(f.degrees()):
                if e != 1:
                    continue
                c = f.derivative(j)
                if c.is_constant():
                    cost = (len(f) - 1) * (occ[j] - 1)      # Markowitz: terms moved x other generators hit
                    if best is None or cost < best[0]:
                        best = (cost, i, j, c)
        if best is None:
            break
        _, i, j, c = best
        f = I.pop(i)
        g = f - c * G[VARS[j]]
        val = -g / c.leading_coefficient()
        sub = [G[v] if k != j else val for k, v in enumerate(VARS)]
        I = [h.compose(*sub) for h in I]
        I = [h for h in I if not h.is_zero()]
        log.append(f"{VARS[j]}[{best[0]}]")
    left = sorted({VARS[k] for f in I for k, e in enumerate(f.degrees()) if e})
    print(f"{bname}: {len(log)} pivots {' '.join(log)}; {len(I)} generators left in {left} "
          f"({time.time() - t0:.1f} s)", flush=True)
    (outdir / f"{bname}.txt").write_text(",\n".join(to_sing(f) for f in I) + "\n")
