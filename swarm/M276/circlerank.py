"""M276. The complete second-order lift test for a circle wave, all n at once: all ten 3 x 3 minors.

Run from the repository root:  swarm/sw run M276 swarm/M276/circlerank.py MODE
(MODE = return, null, or x1=0,s with a rational s other than -1.)

Why.  circlelift.py and circleall*.py use the three minors det(q2, q3, r), r one of the P5 rows, of the five rows
(q2, q3, r43, r42, r4) in (U, S | 1) that remain at order xi^2 after C32 has given ga.  Their vanishing is
necessary for a lift.  It is sufficient only where q2 and q3 are independent.  circleall*.py found common zeros
of the three minors at isolated irrational n, and circlefind.py showed that DELTA = det of the (U, S) part of
(q2, q3) vanishes there as well: these are points where q2 and q3 are proportional, and the three minors vanish
for that reason.  A lift needs the 5 x 3 augmented matrix to have rank <= 2, that is, all ten minors to vanish.

What.  circlelift.py is executed (per-n loops skipped).  The real and imaginary parts h_i(n, v, pp) of all ten
minors are formed, R_i = Res_pp(h_i, L) with the constraint L of orders 0, 1, and the gcd in Q[n] of the
pairwise Res_v(R_a, R_b) is accumulated: first over the parts of the three old minors (stage 1, reproduces
circleall*.py), then over further pairs (stage 2), stopping when the gcd has no real zero other than 0 (Sturm
count on its irreducible factors).  A common zero (n0, v0, pp0) of L and all minors makes every such resultant
vanish at n0.  So if the final gcd has no real zero other than 0, the wave has no second-order lift at any real
n != 0 (complex v, pp).  Exact.  Nothing is written to disk.
"""
import contextlib
import io
import itertools
import sys
import time

import sympy as sp
from flint import fmpz_mpoly_ctx, fmpz_poly

path = "swarm/M276/circlelift.py"
src = open(path).read()
assert src.count("for n0 in range(1, 13):") == 2
src = src.replace("for n0 in range(1, 13):", "for n0 in range(1, 1):")
ns = {"__name__": "circlelift_exec", "__file__": path}
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    try:
        exec(compile(src, path, "exec"), ns)
    except SystemExit:
        pass
sn, sv, spp = ns["sn"], ns["sv"], ns["spp"]
print("\n==== circlerank, mode", ns["mode"], "| engine %.0f s" % (time.time() - t0), flush=True)
assert len(ns["left"]) == 1
ctx = fmpz_mpoly_ctx.get(["n", "v", "pp"])


def toflint(h):
    P = sp.Poly(h, sn, sv, spp)
    _, P = P.clear_denoms(convert=True)
    return ctx.from_dict({tuple(int(a) for a in mon): int(c) for mon, c in P.terms()})


def univ(f):
    co = {}
    for (a, b, c_), c in f.to_dict().items():
        assert b == 0 and c_ == 0
        co[int(a)] = int(c)
    return fmpz_poly([co.get(i, 0) for i in range(max(co) + 1)]) if co else fmpz_poly([])


def nval(q):
    k = 0
    while q[k] == 0:
        k += 1
    return k


rowname = ("Q2", "Q3", "C43", "C42", "Q4")
vec = {s: ns["noga"](s) for s in rowname}
Lf = toflint(ns["L"])
hs, labels, old = [], [], []
for tr in itertools.combinations(rowname, 3):
    e = ns["det3"](*(vec[s] for s in tr))
    if e == 0:
        print("minor", tr, "is identically zero")
        continue
    for t, d in zip(ns["names"], e.degrees()):
        assert d == 0 or t in ("j", "n", "ni", "v", "pp"), t      # in particular no 1/v
    for lab, h in zip(("re", "im"), ns["split_ri"](sp.numer(sp.together(ns["tosym"](e))))):
        if h != 0:
            hs.append(toflint(h))
            labels.append("%s %s" % ("/".join(tr), lab))
            old.append(tr[0] == "Q2" and tr[1] == "Q3")
print("L degrees (n, v, pp):", tuple(Lf.degrees()), "| nonzero parts of the ten minors:", len(hs),
      "| of the three old minors:", sum(old), "| %.0f s" % (time.time() - t0), flush=True)
for lab, h in zip(labels, hs):
    print("   part", lab, "degrees (n, v, pp)", tuple(h.degrees()))
Rs = []
for h in hs:
    r = h.resultant(Lf, "pp")
    assert r != 0
    Rs.append(r)
gR = Rs[0]
for r in Rs[1:]:
    gR = gR.gcd(r)
print("gcd of all R_i = Res_pp(h_i, L): degrees (n, v)", tuple(gR.degrees())[:2], "|",
      gR if len(gR) <= 3 else "(long)", flush=True)
assert gR.degrees()[1] == 0, "the R_i have a common factor that depends on v"


def describe(gg):
    k = nval(gg)
    if gg.degree() == k:
        return "constant * n^%d" % k
    _, fac = gg.factor()
    return "n^%d times irreducible factors of degrees %s" % (k, sorted((f.degree(), m) for f, m in fac
                                                                      if f != fmpz_poly([0, 1])))


def real_zeros(gg):
    """number of real zeros other than 0 of the irreducible factors of gg (Sturm, exact)"""
    xs = sp.Symbol("x")
    tot = 0
    for f, m in gg.factor()[1]:
        if f != fmpz_poly([0, 1]):
            tot += sp.Poly([int(f[i]) for i in range(f.degree(), -1, -1)], xs).count_roots()
    return tot


def pure(gg):
    """True when gg has no real zero other than 0"""
    return gg.degree() == nval(gg) or real_zeros(gg) == 0


idx_old = [i for i, o in enumerate(old) if o]
gg = None
for a, b in itertools.combinations(idx_old, 2):
    r = univ(Rs[a].resultant(Rs[b], "v"))
    assert r != 0
    gg = r if gg is None else gg.gcd(r)
print("STAGE 1 (three old minors, %d parts): gcd = %s | %.0f s" % (len(idx_old), describe(gg), time.time() - t0),
      flush=True)
used = 0
if not pure(gg):
    done = set(itertools.combinations(idx_old, 2))
    for a, b in itertools.combinations(range(len(Rs)), 2):
        if (a, b) in done:
            continue
        r = univ(Rs[a].resultant(Rs[b], "v"))
        used += 1
        if r == 0:
            print("   Res_v of parts %d, %d is identically zero" % (a, b))
            continue
        g2 = gg.gcd(r)
        if g2.degree() != gg.degree():
            print("   with parts (%s) and (%s): gcd = %s | %.0f s" % (labels[a], labels[b], describe(g2),
                                                                      time.time() - t0), flush=True)
        gg = g2
        if pure(gg):
            break
print("STAGE 2 (all ten minors; %d further pairs used): gcd = %s" % (used, describe(gg)))
if gg.degree() == nval(gg):
    print("RESULT: no common zero of L and the ten minors at any n != 0: no second-order lift for this wave,"
          " for any n != 0 (complex n, v, pp)")
elif pure(gg):
    print("RESULT: the gcd has no real zero other than 0: no common zero of L and the ten minors at any real"
          " n != 0, so no second-order lift for this wave at any real n != 0 (complex v, pp)")
    for f, m in gg.factor()[1]:
        if f != fmpz_poly([0, 1]):
            print("   remaining factor without real zeros, multiplicity %d: %s" % (m, f if f.degree() <= 8 else
                                                                                  "degree %d" % f.degree()))
else:
    _, fac = gg.factor()
    rational = [f for f, m in fac if f.degree() == 1 and f != fmpz_poly([0, 1])]
    print("RESULT: the gcd keeps other factors; rational roots other than 0:", rational,
          "| no lift at integer n >= 1" if not rational else "| INCONCLUSIVE there")
print("seconds", round(time.time() - t0, 1))
