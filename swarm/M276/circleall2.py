"""M276. The second-order lift test of circlelift.py for all n at once, directions with a nonlinear constraint.

Run from the repository root:  swarm/sw run M276 swarm/M276/circleall2.py x1=r,s
(a direction in which the constraint L(n, pp, v) = 0 left at orders 0, 1 is not linear in pp; circlelift.py then
tests n = 1, ..., 12 one at a time and exits.)

circlelift.py is executed first (its output is printed).  It leaves L and the nonzero real and imaginary parts
h_1, ..., h_k of the three 3 x 3 determinants, polynomials in (n, v, pp).  A second-order lift at (n0, v0, pp0)
needs L = h_1 = ... = h_k = 0 there.  Then
    R_i(n, v) = Res_pp(h_i, L)   vanishes at (n0, v0) for every i, and
    Res_v(R_a, R_b)              vanishes at n0 for every pair.
(Resultants also vanish where leading coefficients drop, which only makes the test weaker.)  So if the gcd in Q[n]
of the pairwise resultants has no rational root other than 0, there is no lift at any integer n >= 1.
Nothing is written to disk.
"""
import sys
import time

import sympy as sp
from flint import fmpz_mpoly_ctx, fmpz_poly

path = "swarm/M276/circlelift.py"
ns = {"__name__": "circlelift_exec", "__file__": path}
try:
    exec(compile(open(path).read(), path, "exec"), ns)
except SystemExit:
    pass
assert "raw" in ns, "circlelift.py did not take its nonlinear branch for this direction"
t0 = time.time()
sn, sv, spp = ns["sn"], ns["sv"], ns["spp"]
ctx = fmpz_mpoly_ctx.get(["n", "v", "pp"])


def toflint(h):
    P = sp.Poly(h, sn, sv, spp)
    _, P = P.clear_denoms(convert=True)
    return ctx.from_dict({tuple(int(a) for a in mon): int(c) for mon, c in P.terms()})


def univ(f):
    """fmpz_mpoly in n only -> fmpz_poly"""
    co = {}
    for (a, b, c_), c in f.to_dict().items():
        assert b == 0 and c_ == 0
        co[a] = int(c)
    return fmpz_poly([co.get(i, 0) for i in range(max(co) + 1)]) if co else fmpz_poly([])


def nval(q):
    k = 0
    while q[k] == 0:
        k += 1
    return k


print("\n==== circleall2, mode", ns["mode"])
Lf = toflint(ns["L"])
hs = [toflint(h) for h in ns["raw"]]
print("L degrees (n, v, pp):", tuple(Lf.degrees()), "| parts:", len(hs), "degrees", [tuple(h.degrees()) for h in hs],
      flush=True)
Rs = []
for i, h in enumerate(hs):
    r = h.resultant(Lf, "pp")
    assert r != 0
    Rs.append(r)
    print("R_%d = Res_pp(h_%d, L): degrees (n, v) %s, terms %d, %.1f s"
          % (i, i, tuple(r.degrees())[:2], len(r), time.time() - t0), flush=True)
gR = Rs[0]
for r in Rs[1:]:
    gR = gR.gcd(r)
print("gcd of the R_i in Z[n, v]: degrees (n, v)", tuple(gR.degrees())[:2], "|", gR if len(gR) <= 3 else "(long)")
assert gR.degrees()[1] == 0, "the R_i have a common factor that depends on v"
gg = None
for a in range(len(Rs)):
    for b in range(a + 1, len(Rs)):
        r = univ(Rs[a].resultant(Rs[b], "v"))
        assert r != 0
        gg = r if gg is None else gg.gcd(r)
        print("Res_v(R_%d, R_%d): degree in n %d, divisible by n^%d | running gcd: degree %d, n^%d | %.1f s"
              % (a, b, r.degree(), nval(r), gg.degree(), nval(gg), time.time() - t0), flush=True)
c, fac = gg.factor()
print("gcd of the pairwise resultants, irreducible factors over Q:")
rational = []
xs = sp.Symbol("x")
for f, m in fac:
    line = "   degree %d, multiplicity %d" % (f.degree(), m)
    if f.degree() > 1:
        pf = sp.Poly([int(f[i]) for i in range(f.degree(), -1, -1)], xs)
        line += ", real roots %d" % pf.count_roots()
    print(line, "|", f if f.degree() <= 4 else "(long)")
    if f.degree() == 1 and f != fmpz_poly([0, 1]):
        rational.append(f)
# numerical: where the gcd vanishes at real n > 0, is there a common zero of all R_i, and with which v, pp?
import rootinfo as RI  # noqa: E402
import mpmath as mp  # noqa: E402

Rd = [{(int(a_), int(b_)): c_ for (a_, b_, _), c_ in r.to_dict().items()} for r in Rs]
for f, m in fac:
    if f.degree() <= 1:
        continue
    for n0 in RI.positive_roots(f):
        cands = RI.common_root(Rd, n0)
        v0, w0 = cands[0]
        line = "NUMERICAL: gcd zero n = %s | best common zero of the R_i: v = %s, relative size of the others %s" % (
            mp.nstr(n0, 20), mp.nstr(v0, 20), mp.nstr(w0, 3))
        line += " | next best %s" % mp.nstr(cands[1][1], 3)
        # pp from L, checked on the parts h_i
        Ld = {}
        for (a_, b_, c_), co in Lf.to_dict().items():
            Ld[int(c_)] = Ld.get(int(c_), 0) + mp.mpf(int(co))*n0**int(a_)*v0**int(b_)
        dl = max(Ld)
        pps = mp.polyroots([Ld.get(dl - i, 0) for i in range(dl + 1)], maxsteps=2000, extraprec=4000)
        best = None
        for q in pps:
            worst = mp.mpf(0)
            for h in hs:
                val = size = mp.mpf(0)
                for (a_, b_, c_), co in h.to_dict().items():
                    t = mp.mpf(int(co))*n0**int(a_)*v0**int(b_)*q**int(c_)
                    val += t
                    size += abs(t)
                worst = max(worst, abs(val)/size)
            if best is None or worst < best[1]:
                best = (q, worst)
        line += " | pp = %s, relative size of the parts h_i there %s" % (mp.nstr(best[0], 20), mp.nstr(best[1], 3))
        print(line, flush=True)
if rational:
    print("RESULT: INCONCLUSIVE at the rational roots of", rational)
else:
    print("RESULT: the gcd has no rational root other than 0: no second-order lift at any rational n != 0,"
          " in particular at any integer n >= 1 (complex v, pp)")
print("seconds", round(time.time() - t0, 1))
