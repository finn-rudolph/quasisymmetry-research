"""M154 second derivation: controls for conclude_own.py (the Groebner-basis route must be able to return a
non-unit answer).  Over Q(b), without the derivatives: (F, J) and (G0, J) are expected zero-dimensional and not (1),
and (F) alone one-dimensional.  conclude_own.py's own output has the controls for constant b (two of the three
generators: vdim 11, 18, 34)."""
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx
sys.path.insert(0, str(Path(".").resolve()))
from qslib import singular

sb, sl, sp_ = sp.symbols("b l p")
ctx = fmpq_mpoly_ctx.get(("b", "l", "p"))
gb, gl, gp = ctx.gens()
def to_flint(expr):
    P_ = sp.Poly(sp.expand(expr), sb, sl, sp_)
    return ctx.from_dict({m: fmpq(int(sp.Rational(c).p), int(sp.Rational(c).q)) for m, c in P_.terms()})
rows = {}
for ln in Path("swarm/M154/lane/second/own_polys.txt").read_text().splitlines():
    k, n, d = ln.split("|")
    rows[k] = to_flint(sp.sympify(n))
N, J = rows["N"], rows["J"]
fac = N.factor()[1]
F = [q for q, e in fac if q.total_degree() == 2][0]
G0 = [q for q, e in fac if q.total_degree() > 2][0]
def sing(f): return singular.poly(f).replace("b", "bq").replace("l", "lq").replace("p", "pq")
for tag, gens in (("ctl_F_J", [F, J]), ("ctl_G0_J", [G0, J]), ("ctl_F", [F])):
    script = "ring r = (0,bq),(lq,pq),dp; short = 0;\nideal I = " + ",\n".join(sing(g) for g in gens) + ";\nideal G = std(I);\n"
    script += singular.emit("dim", "dim(G)") + singular.emit("vdim", "vdim(G)") + singular.emit("n", "size(G)")
    r = singular.run(script, timeout=600, max_rss_gb=0.9)
    print(tag, "ok", r.ok, "| dim", r.values["dim"], "vdim", r.values["vdim"], "basis elements", r.values["n"])
