"""M276. Search for the polarization s at which the second-order lift locus of circleall2.py passes through n = N.

Run from the repository root:  swarm/sw run M276 swarm/M276/circlefind.py N SA SB [STEPS]
(N the target value of n, e.g. 1; SA, SB two rational starting values of s; STEPS secant steps, default 8)

For a rational s the wave x1 = j n s is treated exactly as in circleall2.py: circlelift.py is executed (its
per-n loop is skipped), R_i = Res_pp(h_i, L), the gcd in Q[n] of the pairwise Res_v(R_a, R_b) is factored, and
the positive real zeros n0 of its factors of degree > 1 are located (mpmath, 60 digits) together with the common
zero (v0, pp0) of all parts there.  This script follows the zero nearest to N by the secant method in s, with s
rounded to a rational number at each step.  Each evaluation is exact up to the final root finding; the search
itself is numerical.  A sign change of n0(s) - N between two rational s is printed when it occurs.
Nothing is written to disk.
"""
import contextlib
import io
import sys
import time
from fractions import Fraction

import mpmath as mp
import sympy as sp
from flint import fmpz_mpoly_ctx, fmpz_poly

sys.path.insert(0, "swarm/M276")
import rootinfo as RI  # noqa: E402

mp.mp.dps = 60
argv0 = sys.argv[0]
N = mp.mpf(sys.argv[1])
SA, SB = Fraction(sys.argv[2]), Fraction(sys.argv[3])
STEPS = int(sys.argv[4]) if len(sys.argv) > 4 else 8
path = "swarm/M276/circlelift.py"
src = open(path).read()
assert src.count("for n0 in range(1, 13):") == 2
src = src.replace("for n0 in range(1, 13):", "for n0 in range(1, 1):")
ctx = fmpz_mpoly_ctx.get(["n", "v", "pp"])
t0 = time.time()


def univ(f):
    co = {}
    for (a, b, c_), c in f.to_dict().items():
        assert b == 0 and c_ == 0
        co[int(a)] = int(c)
    return fmpz_poly([co.get(i, 0) for i in range(max(co) + 1)]) if co else fmpz_poly([])


def engine_eval(f, names, vals):
    """|value| / (sum of |terms|) of an engine polynomial at mp numbers"""
    val, size = mp.mpc(0), mp.mpf(0)
    for mon, c in zip(f.monoms(), f.coeffs()):
        t = mp.mpf(int(c.p))/mp.mpf(int(c.q))
        for name, e in zip(names, mon):
            if e:
                t = t*vals[name]**int(e)
        val += t
        size += abs(t)
    return abs(val)/size if size else mp.mpf(0)


def lift_zeros(s):
    """[(n0, v0, pp0, relative size of the parts)] for the wave x1 = j n s, s a Fraction"""
    sys.argv = [argv0, "x1=0,%s" % s]
    sys.modules.pop("circlewave", None)
    ns = {"__name__": "circlelift_exec", "__file__": path}
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            exec(compile(src, path, "exec"), ns)
        except SystemExit:
            pass
    assert "raw" in ns, "linear branch of circlelift.py: use circleall.py"
    sn, sv, spp = ns["sn"], ns["sv"], ns["spp"]

    def toflint(h):
        P = sp.Poly(h, sn, sv, spp)
        _, P = P.clear_denoms(convert=True)
        return ctx.from_dict({tuple(int(a) for a in mon): int(c) for mon, c in P.terms()})

    Lf = toflint(ns["L"])
    hs = [toflint(h) for h in ns["raw"]]
    Rs = [h.resultant(Lf, "pp") for h in hs]
    gg = None
    for a in range(len(Rs)):
        for b in range(a + 1, len(Rs)):
            r = univ(Rs[a].resultant(Rs[b], "v"))
            assert r != 0
            gg = r if gg is None else gg.gcd(r)
    _, fac = gg.factor()
    Rd = [{(int(a_), int(b_)): c_ for (a_, b_, _), c_ in r.to_dict().items()} for r in Rs]
    out = []
    for f, m in fac:
        if f.degree() <= 1:
            continue
        for n0 in RI.positive_roots(f):
            v0, w0 = RI.common_root(Rd, n0)[0]
            Ld = {}
            for (a_, b_, c_), co in Lf.to_dict().items():
                Ld[int(c_)] = Ld.get(int(c_), 0) + mp.mpf(int(co))*n0**int(a_)*v0**int(b_)
            dl = max(Ld)
            best = None
            for q in mp.polyroots([Ld.get(dl - i, 0) for i in range(dl + 1)], maxsteps=2000, extraprec=4000):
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
            # direct check on the engine polynomials of circlelift.py (not through the resultants)
            vals = {"j": mp.mpc(0, 1), "n": n0, "ni": 1/n0, "v": v0, "vi": 1/v0, "pp": best[0]}
            direct = (engine_eval(ns["left"][0], ns["names"], vals),
                      max(engine_eval(ns["num"][t], ns["names"], vals) for t in ("C43", "C42", "Q4")),
                      engine_eval(ns["delta"], ns["names"], vals))
            out.append((n0, v0, best[0], max(w0, best[1]), direct))
    return out


def nearest(s):
    zs = lift_zeros(s)
    z = min(zs, key=lambda t: abs(t[0] - N))
    print("s = %s (%s) | positive gcd zeros %s | nearest to N: n = %s, v = %s, pp = %s, relative size of the parts %s"
          " | direct: L %s, determinants %s, DELTA %s | %.0f s"
          % (s, mp.nstr(mp.mpf(s.numerator)/s.denominator, 22), [mp.nstr(t[0], 8) for t in zs],
             mp.nstr(z[0], 30), mp.nstr(z[1], 22), mp.nstr(z[2], 22), mp.nstr(z[3], 3),
             mp.nstr(z[4][0], 3), mp.nstr(z[4][1], 3), mp.nstr(z[4][2], 3), time.time() - t0),
          flush=True)
    return z


print("\n==== circlefind, target n =", N, "| start s =", SA, SB)
hist = [(SA, nearest(SA)), (SB, nearest(SB))]
for step in range(STEPS):
    (s1, z1), (s2, z2) = hist[-2], hist[-1]
    f1, f2 = z1[0] - N, z2[0] - N
    if f1 == f2 or abs(f2) < mp.mpf(10)**(-40):
        break
    snew = mp.mpf(s2.numerator)/s2.denominator - f2*(mp.mpf(s2.numerator)/s2.denominator
                                                     - mp.mpf(s1.numerator)/s1.denominator)/(f2 - f1)
    digits = min(8 + 6*step, 40)
    snew = Fraction(int(mp.nint(snew*10**digits)), 10**digits)
    if snew == s2:
        break
    hist.append((snew, nearest(snew)))
below = [(s, z) for s, z in hist if z[0] < N]
above = [(s, z) for s, z in hist if z[0] > N]
if below and above:
    sl = max(below, key=lambda t: t[1][0])
    sh = min(above, key=lambda t: t[1][0])
    print("SIGN CHANGE of n0(s) - N between s = %s (n0 - N = %s) and s = %s (n0 - N = %s)"
          % (sl[0], mp.nstr(sl[1][0] - N, 5), sh[0], mp.nstr(sh[1][0] - N, 5)))
else:
    print("no sign change of n0(s) - N among the values tried")
print("seconds", round(time.time() - t0, 1))
