"""M276. The second-order lift test of circlelift.py for all n at once (directions with a linear constraint).

Run from the repository root:  swarm/sw run M276 swarm/M276/circleall.py MODE [factor]
(MODE = return, null, or x1=r,s for a direction in which circlelift.py takes its linear branch.)

circlelift.py (same MODE) leaves three nonzero real polynomials P_1, P_2, P_3 in (n, y), y = v or pp: the real or
imaginary parts of the three 3 x 3 determinants after the linear constraint is used.  A second-order lift at
(n0, y0) needs P_1 = P_2 = P_3 = 0 there.  Then every pairwise resultant in y vanishes at n0 (a resultant also
vanishes where both leading coefficients do, which only makes the test weaker).  So:

    if the gcd in Q[n] of the pairwise resultants is a constant times a power of n, there is no common zero
    (n0, y0) with n0 != 0, for complex n0 and y0.

With the argument `factor` the pairwise resultants are also factored over Q and their rational roots printed:
the values of n at which two of the three rows alone could admit a lift.
Nothing is written to disk.
"""
import sys
import time

import sympy as sp
from flint import fmpz_mpoly_ctx, fmpz_poly

extra = sys.argv[2:]  # circlelift.py resets sys.argv
sys.path.insert(0, "swarm/M276")
import circlelift as CL  # noqa: E402  (runs circlelift.py for MODE and prints its output)

t0 = time.time()
ctx = fmpz_mpoly_ctx.get(["n", "y"])


def toflint(h):
    P = sp.Poly(h, CL.sn, CL.other)
    _, P = P.clear_denoms(convert=True)
    return ctx.from_dict({(int(a), int(b)): int(c) for (a, b), c in P.terms()})


def univ(f):
    """fmpz_mpoly in n only -> fmpz_poly"""
    co = {}
    for (a, b), c in f.to_dict().items():
        assert b == 0
        co[a] = int(c)
    return fmpz_poly([co.get(i, 0) for i in range(max(co) + 1)]) if co else fmpz_poly([])


def nval(q):
    k = 0
    while q[k] == 0:
        k += 1
    return k


print("\n==== circleall, mode", CL.mode, "| y =", CL.other)
polys = [toflint(h) for h in CL.nz]
print("polynomials:", len(polys), "| degrees in (n, y):", [tuple(f.degrees()) for f in polys], flush=True)
res = {}
for a in range(len(polys)):
    for b in range(a + 1, len(polys)):
        r = univ(polys[a].resultant(polys[b], "y"))
        assert r != 0
        res[a, b] = r
        print("resultant in y of parts %d, %d: degree in n %d, divisible by n^%d, %.1f s"
              % (a, b, r.degree(), nval(r), time.time() - t0), flush=True)
gg = None
for r in res.values():
    gg = r if gg is None else gg.gcd(r)
k = nval(gg)
print("gcd of the pairwise resultants: degree", gg.degree(), "| n-adic valuation", k)
if gg.degree() == k:
    print("RESULT: the gcd is", gg[k], "* n^%d: no common zero of the %d parts at any n != 0 (complex n, y)"
          % (k, len(polys)))
else:
    # leading coefficients in y of the parts: a factor of the gcd that divides all of them is where the degree
    # in y drops for every part, not necessarily a common zero
    lead = []
    for f in polys:
        d = f.degrees()[1]
        lead.append(univ(ctx.from_dict({(a, 0): c for (a, b), c in f.to_dict().items() if b == d})))
    c, fac = gg.factor()
    print("the gcd has other factors (irreducible over Q):")
    rational = []
    for f, m in fac:
        inlead = all(q.gcd(f).degree() == f.degree() for q in lead)
        print("   degree %d, multiplicity %d, divides all leading coefficients in y: %s | %s"
              % (f.degree(), m, inlead, f))
        if f.degree() == 1 and f != fmpz_poly([0, 1]):
            rational.append(f)
        if f.degree() > 1:
            xs = sp.Symbol("x")
            pf = sp.Poly([int(f[i]) for i in range(f.degree(), -1, -1)], xs)
            print("      real roots of this factor:", pf.count_roots())
    # numerical: where the gcd vanishes at real n > 0, is there a common zero of all parts, and with which y?
    import mpmath as mp
    import rootinfo as RI
    pd = [{(int(a), int(b)): c for (a, b), c in f.to_dict().items()} for f in polys]
    for f, m in fac:
        if f.degree() <= 1:
            continue
        for n0 in RI.positive_roots(f):
            cands = RI.common_root(pd, n0)
            y0, w0 = cands[0]
            sub = {CL.sn: sp.Float(mp.nstr(n0, 50), 50), CL.other: sp.Float(mp.nstr(mp.re(y0), 50), 50)}
            e0 = (-CL.L0/CL.L1).subs(sub)
            print("NUMERICAL: gcd zero n = %s | best common zero of the parts: %s = %s (imaginary part %s), relative"
                  " size of the others %s | next best %s | then %s = %s"
                  % (mp.nstr(n0, 20), CL.other, mp.nstr(mp.re(y0), 20), mp.nstr(mp.im(y0), 3), mp.nstr(w0, 3),
                     mp.nstr(cands[1][1], 3), CL.elim, sp.N(e0, 20)), flush=True)
    if rational:
        print("RESULT: INCONCLUSIVE at the rational roots of", rational)
    else:
        print("RESULT: the gcd has no rational root other than 0: no common zero of the %d parts at any rational"
              " n != 0, in particular at any integer n >= 1 (complex y)" % len(polys))
if "factor" in extra:
    for (a, b), r in res.items():
        t1 = time.time()
        c, fac = r.factor()
        lin = [(f, m) for f, m in fac if f.degree() == 1]
        print("parts %d, %d: factor degrees %s | rational roots (as linear factors): %s | %.1f s"
              % (a, b, sorted((f.degree(), m) for f, m in fac), lin, time.time() - t1), flush=True)
print("seconds", round(time.time() - t0, 1))
