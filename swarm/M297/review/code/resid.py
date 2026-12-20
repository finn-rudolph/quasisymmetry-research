"""M297. Consistency of a residual system (pickle from two21/two25) over Q with j^2+1, n h-1, extra nonzero guards."""
import sys, pickle, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, ".")
from qslib import singular
import sympy as sp
from fractions import Fraction

path = sys.argv[1]
nonzero = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else []
res = pickle.load(open(path, "rb"))
exprs = [sp.sympify(s.replace("^", "**")) for _, s in res]
syms = sorted(set().union(*[e.free_symbols for e in exprs]) | {sp.Symbol("j"), sp.Symbol("n"), sp.Symbol("h")}, key=str)
vs = [str(s) for s in syms] + [f"s_{v}" for v in nonzero]
polys = [sp.Poly(e, *syms) for e in exprs]
J, Nn, Hh = sp.symbols("j n h")
polys += [sp.Poly(J**2 + 1, *syms), sp.Poly(Nn * Hh - 1, *syms)]
allsyms = syms + [sp.Symbol(f"s_{v}") for v in nonzero]
polys = [sp.Poly(p.as_expr(), *allsyms) for p in polys]
polys += [sp.Poly(sp.Symbol(v) * sp.Symbol(f"s_{v}") - 1, *allsyms) for v in nonzero]
PR = 65537
CH = int(sys.argv[3]) if len(sys.argv) > 3 else 0
if CH:
    jidx = [str(x) for x in allsyms].index("j")
    def red(p):
        out = {}
        for m, c in p.terms():
            c = Fraction(int(c.p), int(c.q))
            v = c.numerator * pow(c.denominator, -1, CH) * pow(256, m[jidx], CH) % CH
            mm = tuple(0 if i == jidx else e for i, e in enumerate(m))
            out[mm] = (out.get(mm, 0) + v) % CH
        return {m: Fraction(v) for m, v in out.items() if v}
    dicts = [red(p) for p in polys]
    dicts = [d for d in dicts if d]
else:
    dicts = [{m: Fraction(int(c.p), int(c.q)) for m, c in p.terms()} for p in polys]
script = singular.ring(CH, vs, "dp") + "\n" + singular.ideal(dicts, vs, char=(CH or None), name="I0") + "\n"
script += "option(redSB);\nideal G = std(I0);\n" + singular.emit("one", "reduce(1,G)") + "\n" + singular.emit("dim", "dim(G)") + "\n"
script += singular.emit("G", "G") + "\n"
ELIM = __import__("os").environ.get("ELIM")
if ELIM:
    script += "ideal E = eliminate(G, " + "*".join(v for v in vs if v not in ELIM.split(",")) + ");\n" + singular.emit("E", "E") + "\n"
t0 = time.time()
run = singular.run(script, timeout=int(__import__('os').environ.get('RES_TIMEOUT','500')), max_rss_gb=2.5, cores="12-13")
print(f"[{path}] ok={run.ok} {time.time()-t0:.1f}s", end=" ")
if not run.ok:
    print(run.summary()); sys.exit(3)
print("reduce(1,G) =", run.values["one"], "dim =", run.values["dim"])
print("G:", run.values["G"][:1500])
if ELIM:
    print("E:", run.values["E"][:3000])
