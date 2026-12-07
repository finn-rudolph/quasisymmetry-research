"""M154 second derivation, step 4: the conclusions on the determinant chart and at B = 1, 4, from the chart faces
(own_polys.txt and chartlayers_h0.txt), by a route different from the first test's resultants:

 (i)   moving b, branch F:   Groebner basis over Q(b) of (F, J, den*EJ) in Q(b)[l, p]        (Singular)
 (ii)  moving b, branch G0:  Groebner basis over Q(b) of (G0, den*EG0, J, den*EJ)            (Singular)
 (iii) constant b not in {0, 1, 4} (then p = l/2): the ideal (N, J, 2Ep - El)|_{p = l/2} + (y b(b-1)(b-4) - 1)
       in Q[y, b, l]                                                                          (Singular)
 (iv)  B = 1 and B = 4 (then P = L/2): w11 gives U = dL/X^2 as a polynomial in l = L/X; gcd in Q[l] of the faces
       w30, w31, of J = E^2 f - 2 E f (from c3) and of the fixed-point condition U + l      (python-flint fmpq_poly)
E is the scaled residue derivation of the first test: E b = b(2p - l), E l = El, E p = Ep (rational, denominator
den = 4 b (b-1)(b-4)).  All derivatives are recomputed here with python-flint, not read from the first test.
"""
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx, fmpq_poly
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
    rows[k] = (to_flint(sp.sympify(n)), to_flint(sp.sympify(d)))
den = 4 * gb * (gb - 1) * (gb - 4)
assert rows["El"][1] == den and rows["Ep"][1] == den and rows["Eb"][1] == 1
Ebn, Eln, Epn = rows["Eb"][0], rows["El"][0], rows["Ep"][0]
N, J = rows["N"][0], rows["J"][0]


def En(g):
    """den * E g for a polynomial g."""
    return g.derivative(0) * Ebn * den + g.derivative(1) * Eln + g.derivative(2) * Epn


fac = N.factor()[1]
F = [q for q, e in fac if q.total_degree() == 2]
G0 = [q for q, e in fac if q.total_degree() > 2]
assert len(F) == 1 and len(G0) == 1 and all(e == 1 for q, e in fac), fac
F, G0 = F[0], G0[0]
print("N = const * F * G0;  F =", F, "; G0 total degree", G0.total_degree(), "degrees", G0.degrees())
EJ, EG0, EF = En(J), En(G0), En(F)
q, r = divmod(EF, F)
print("den*E F = (", q, ") * F + remainder", r, " (F = 0 is invariant iff remainder 0)")

V3 = ("bq", "lq", "pq")


def sing(f):
    return singular.poly(f).replace("b", "bq").replace("l", "lq").replace("p", "pq")


def run(tag, script, timeout=900):
    r = singular.run(script, timeout=timeout, max_rss_gb=0.9, log_path=f"swarm/M154/lane/second/sing_{tag}.txt")
    print(f"[{tag}] ok={r.ok} reason={getattr(r, 'reason', '')!r} seconds={r.seconds:.1f}")
    if not r.ok:
        print(f"[{tag}] NOT OK: unfinished, no result")
        return None
    return r.values


# (i), (ii): over Q(b)
for tag, gens in (("F", [F, J, EJ]), ("G0", [G0, EG0, J, EJ]), ("G0_short", [G0, EG0, J])):
    script = "ring r = (0,bq),(lq,pq),dp; short = 0;\n"
    script += "ideal I = " + ",\n".join(sing(g) for g in gens) + ";\n"
    script += "ideal G = std(I);\n" + singular.emit("std", "G") + singular.emit("dim", "dim(G)") + singular.emit("vdim", "vdim(G)")
    v = run(tag, script)
    if v is not None:
        s = v["std"]
        print(f"[{tag}] Groebner basis over Q(b) of {len(gens)} generators: {s if len(s) < 200 else s[:200] + ' ...'} ; dim {v['dim']} ; vdim {v['vdim']}")

# (iii): constant b, p = l/2, guards inverted explicitly
ctx2 = fmpq_mpoly_ctx.get(("b", "l"))
b2, l2 = ctx2.gens()


def restrict(g):
    d = {}
    for (eb, el, ep), c in g.to_dict().items():
        k = (eb, el + ep)
        d[k] = d.get(k, 0) + c / fmpq(2) ** ep
    return ctx2.from_dict(d)


K = restrict(2 * Epn - Eln)
gens = [restrict(N), restrict(J), K]
print("constant b: degrees of N, J, 2Ep-El at p = l/2:", [g.degrees() for g in gens])
script = "ring r = 0,(yq,bq,lq),dp; short = 0;\n"
script += "ideal I = " + ",\n".join(singular.poly(g).replace("b", "bq").replace("l", "lq") for g in gens) + ",\nyq*bq*(bq-1)*(bq-4)-1;\n"
script += "ideal G = std(I);\n" + singular.emit("std", "G")
v = run("const", script)
if v is not None:
    print("[const] Groebner basis over Q of (N, J, 2Ep-El)|p=l/2 + (y b (b-1)(b-4) - 1):", v["std"][:300])
# same with only two of the three, to see what each contributes
for tag, sel in (("const_NK", [0, 2]), ("const_JK", [1, 2]), ("const_NJ", [0, 1])):
    script = "ring r = 0,(yq,bq,lq),dp; short = 0;\n"
    script += "ideal I = " + ",\n".join(singular.poly(gens[i]).replace("b", "bq").replace("l", "lq") for i in sel) + ",\nyq*bq*(bq-1)*(bq-4)-1;\n"
    script += "ideal G = std(I);\n" + singular.emit("std", "G") + singular.emit("dim", "dim(G)") + singular.emit("vdim", "vdim(G)")
    v = run(tag, script)
    if v is not None:
        print(f"[{tag}] dim {v['dim']} vdim {v['vdim']} basis {v['std'][:160]}")
