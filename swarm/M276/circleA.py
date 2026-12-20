"""M276. First-harmonic waves on a circle with constant K = A (elongated axisymmetric background): complete
second-order test, all n at once.

Run from the repository root:  swarm/sw run M276 swarm/M276/circleA.py MODE A0
(MODE as in circlewave.py: return, null, x1=0,s.  A0 a positive rational number; the background has K = A = A0^2.)

Background: K = A, x = p = 0, Y = -n (A - 1/A)/2 from Riccati, and zero torsion means I2 = n (A + 1/A)/2.
Wave: K = A + xi + U xi^2, the rest as in circlewave.py, whose source is executed with three changes (the series
of k and 1/k, and the xi-order of T0 = Y, which is now 0).  For A0 = 1 this is circlewave.py itself, and the
results of circlerank.py must come out again (regression check).

Then, as in circlelift.py and circlerank.py: the single relation L(n, v, pp) left at orders 0, 1 (the script
stops if there is not exactly one, or if the elimination has solved I2); C32 gives ga at order xi^2; the real
and imaginary parts of the ten 3 x 3 minors of the five remaining rows; R_i = Res_pp(h_i, L); gcd in Q[n] of the
pairwise Res_v(R_a, R_b), first for the three minors that contain Q2 and Q3 (stage 1), then with further pairs
until the gcd has no real zero other than 0 (stage 2).  A lift at n0 makes every resultant vanish at n0.
The script also reports whether 1/v occurs (if not, v = 0 is covered) and evaluates the gcd test separately on
the slice v = 0 (wave without a first pair): R_i(n) = Res_pp(h_i(n, 0, pp), L(n, 0, pp)), gcd over i.
Exact.  Nothing is written to disk.
"""
import contextlib
import io
import itertools
import sys
import time
import types
from fractions import Fraction

import sympy as sp
from flint import fmpz_mpoly_ctx, fmpz_poly

mode = sys.argv[1]
A0 = Fraction(sys.argv[2])
assert A0 > 0
p_, q_ = A0.numerator, A0.denominator
t0 = time.time()
wsrc = open("swarm/M276/circlewave.py").read()
reps = [
    ("half = one/2\n", "half = one/2\nA0P, A0Q = %d, %d\n" % (p_, q_)),
    ("k = [one, half, U/2 - one/8]\n",
     "k = [one*A0P/A0Q, one*A0Q/(2*A0P), U*A0Q/(2*A0P) - one*A0Q**3/(8*A0P**3)]\n"),
    ("ki = [one, -half, one*3/8 - U/2]\n",
     "ki = [one*A0Q/A0P, -one*A0Q**3/(2*A0P**3), one*3*A0Q**5/(8*A0P**5) - U*A0Q**3/(2*A0P**3)]\n"),
    ("        series[t], order[t] = T[int(t[1:])], 1\n",
     "        series[t], order[t] = T[int(t[1:])], (0 if t == \"T0\" else 1)\n"),
]
for a, b in reps:
    assert wsrc.count(a) == 1, a
    wsrc = wsrc.replace(a, b)
sys.argv = [sys.argv[0], mode]
W = types.ModuleType("circlewaveA")
W.__dict__["__file__"] = "swarm/M276/circlewave.py"
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(wsrc, "swarm/M276/circlewave.py (K = A)", "exec"), W.__dict__)
R, g, names = W.R, W.g, list(W.names)
j, n, ni = W.j, W.n, W.ni
solved = [t for t, _, _ in W.solved]
print("\n==== circleA, mode", mode, "| A0 =", A0, "| K = A =", A0*A0, "| engine %.0f s" % (time.time() - t0))
print("solved constants:", solved)
assert "I2" not in solved, "the elimination has solved I2: the circle condition cannot be imposed by substitution"
I2N, I2D = p_**4 + q_**4, 2*p_**2*q_**2            # I2 = n (A + 1/A)/2
img = [n*I2N/I2D if t == "I2" else g[t] for t in names]


def circ(f):
    return W.red(f.compose(*img))


def lin(f):
    out, rest = [], f
    for t in ("U", "S", "ga"):
        cc = W.coeff_in(rest, t)
        if cc is None:
            assert rest == 0 or rest.degrees()[names.index(t)] == 0
            out.append(W.zero)
        else:
            out.append(cc[0])
            rest = cc[1]
    for t in ("U", "S", "ga"):
        for cf in out + [rest]:
            assert cf == 0 or cf.degrees()[names.index(t)] == 0
    return out + [rest]


left = [circ(f) for _, f in W.left]
left = [f for f in left if f != 0]
print("relations left at orders 0, 1 (with I2 = n (A + 1/A)/2):", len(left))
if len(left) != 1:
    for f in left:
        txt = str(f)
        print("   L =", txt if len(txt) < 600 else txt[:600] + " ...")
    print("STOP: not exactly one relation; no second-order test in this script")
    sys.exit(0)
rows2 = {s: lin(circ(f)) for s, f in W.second.items()}
cU, cS, cG, c1 = rows2["C32"]
assert len(cG) == 1 and cG.degrees()[names.index("j")] == 1 and sum(cG.degrees()) == 1, "C32: coefficient of ga"
ginv = W.red(-j*(1/cG.coeffs()[0]))
assert W.red(cG*ginv) == W.one
print("C32: coefficient of ga =", cG)


def noga(s):
    rU, rS, rG, r1 = rows2[s]
    return [W.red(rU - rG*ginv*cU), W.red(rS - rG*ginv*cS), W.red(r1 - rG*ginv*c1)]


def det3(a, b, c):
    return W.red(a[0]*(b[1]*c[2] - b[2]*c[1]) - a[1]*(b[0]*c[2] - b[2]*c[0]) + a[2]*(b[0]*c[1] - b[1]*c[0]))


sn, sv, spp, sI = sp.symbols("n v pp I")
has_vi = [False]


def tosym(f):
    e = 0
    for mon, co in zip(f.monoms(), f.coeffs()):
        d = dict(zip(names, mon))
        for t, k_ in d.items():
            assert k_ == 0 or t in ("j", "n", "ni", "v", "vi", "pp"), t
        if d["vi"]:
            has_vi[0] = True
        e += (sp.Rational(int(co.p), int(co.q))*sI**int(d["j"])*sn**(int(d["n"]) - int(d["ni"]))
              * sv**(int(d["v"]) - int(d["vi"]))*spp**int(d["pp"]))
    return e


def split_ri(e):
    re = im = 0
    for (k_,), c in sp.Poly(sp.expand(e), sI).terms():
        if k_ % 4 == 0:
            re += c
        elif k_ % 4 == 1:
            im += c
        elif k_ % 4 == 2:
            re -= c
        else:
            im -= c
    return sp.expand(re), sp.expand(im)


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


def real_zeros(gg):
    xs = sp.Symbol("x")
    tot = 0
    for f, m in gg.factor()[1]:
        if f != fmpz_poly([0, 1]):
            tot += sp.Poly([int(f[i]) for i in range(f.degree(), -1, -1)], xs).count_roots()
    return tot


def describe(gg):
    k = nval(gg)
    if gg.degree() == k:
        return "constant * n^%d" % k
    _, fac = gg.factor()
    return "n^%d times irreducible factors of (degree, multiplicity) %s; real zeros other than 0: %d" % (
        k, sorted((f.degree(), m) for f, m in fac if f != fmpz_poly([0, 1])), real_zeros(gg))


def settled(gg):
    return gg.degree() == nval(gg) or real_zeros(gg) == 0


Ls = sp.numer(sp.together(tosym(left[0])))
print("L =", sp.factor(Ls) if len(sp.Add.make_args(sp.expand(Ls))) < 40 else "(long)")
Lf = toflint(Ls)
rowname = ("Q2", "Q3", "C43", "C42", "Q4")
vec = {s: noga(s) for s in rowname}
hs, labels, old = [], [], []
for tr in itertools.combinations(rowname, 3):
    e = det3(*(vec[s] for s in tr))
    if e == 0:
        print("minor", tr, "is identically zero")
        continue
    for lab, h in zip(("re", "im"), split_ri(sp.numer(sp.together(tosym(e))))):
        if h != 0:
            hs.append(toflint(h))
            labels.append("%s %s" % ("/".join(tr), lab))
            old.append(tr[0] == "Q2" and tr[1] == "Q3")
print("1/v occurs in L or in a minor:", has_vi[0])
print("L degrees (n, v, pp):", tuple(Lf.degrees()), "| nonzero parts of the ten minors:", len(hs),
      "| of the three old minors:", sum(old), "| %.0f s" % (time.time() - t0), flush=True)
Rs = []
for h in hs:
    r = h.resultant(Lf, "pp")
    assert r != 0
    Rs.append(r)
gR = Rs[0]
for r in Rs[1:]:
    gR = gR.gcd(r)
print("gcd of all R_i = Res_pp(h_i, L): degrees (n, v)", tuple(gR.degrees())[:2], flush=True)
assert gR.degrees()[1] == 0, "the R_i have a common factor that depends on v"
idx_old = [i for i, o in enumerate(old) if o]
gg = None
for a, b in itertools.combinations(idx_old, 2):
    r = univ(Rs[a].resultant(Rs[b], "v"))
    assert r != 0
    gg = r if gg is None else gg.gcd(r)
print("STAGE 1 (three old minors, %d parts): gcd = %s | %.0f s" % (len(idx_old), describe(gg), time.time() - t0),
      flush=True)
used = 0
if not settled(gg):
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
        if settled(gg):
            break
print("STAGE 2 (all ten minors; %d further pairs used): gcd = %s" % (used, describe(gg)))
if gg.degree() == nval(gg):
    print("RESULT: no second-order lift for this wave at any n != 0 (complex n, v, pp)")
elif real_zeros(gg) == 0:
    print("RESULT: no second-order lift for this wave at any real n != 0 (complex v, pp)")
else:
    _, fac = gg.factor()
    rational = [f for f, m in fac if f.degree() == 1 and f != fmpz_poly([0, 1])]
    print("RESULT: the gcd keeps real zeros; rational roots other than 0: %s" % rational)
    for f, m in fac:
        if f != fmpz_poly([0, 1]) and f.degree() <= 8:
            print("   factor, multiplicity %d: %s" % (m, f))

# ---- the slice v = 0: the wave without a first pair
if not has_vi[0]:
    ctx0 = fmpz_mpoly_ctx.get(["n", "pp"])

    def slice0(f):
        return ctx0.from_dict({(int(a), int(c_)): c for (a, b, c_), c in f.to_dict().items() if b == 0})

    L0 = slice0(Lf)
    g0 = None
    zero_parts = 0
    for h in hs:
        h0 = slice0(h)
        if h0 == 0:
            zero_parts += 1
            continue
        r = h0.resultant(L0, "pp")
        co = {}
        for (a, b), c in r.to_dict().items():
            assert b == 0
            co[int(a)] = int(c)
        r1 = fmpz_poly([co.get(i, 0) for i in range(max(co) + 1)]) if co else fmpz_poly([])
        if r1 == 0:
            continue
        g0 = r1 if g0 is None else g0.gcd(r1)
    print("SLICE v = 0: L degrees (n, pp) %s | parts vanishing identically at v = 0: %d of %d | gcd over the parts"
          " of Res_pp(h_i, L) at v = 0: %s" % (tuple(L0.degrees()), zero_parts, len(hs),
                                               "no nonzero resultant" if g0 is None else describe(g0)))
    if g0 is not None and (g0.degree() == nval(g0) or real_zeros(g0) == 0):
        print("RESULT v = 0: the wave without a first pair has no second-order lift at any real n != 0")
    else:
        print("RESULT v = 0: not excluded by this test (see the gcd above)")
print("seconds", round(time.time() - t0, 1))
