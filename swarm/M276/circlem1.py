"""M276. The polarization x1 = -j n (s = -1) of the first-harmonic wave on a circle, all n at once.

Run from the repository root:  swarm/sw run M276 swarm/M276/circlem1.py

In this direction the unit-pivot elimination of circlewave.py solves I2 itself (I2 = n v/2 + 3n/4 + pp/(2n)) and
leaves b11, b02 free, with three real constraints La, b11*Mb, b11*Mc (circlelift_x1=0,-1.txt).  circlelift.py
then does NOT impose the circle condition I2 = n (its substitution I2 -> n finds no I2).  Here it is imposed:
it is linear in pp with a unit coefficient and gives pp(n, v).  After that:

Branch A, b11 = 0 (b11 = 0 is forced in the other polarizations).  One constraint La(n, v, b02) = 0: for each n
  a one-parameter family of linear first-pair modes.  Complete second-order test as in circlerank.py: real and
  imaginary parts h_i(n, v, b02) of the ten 3 x 3 minors of the five rows (q2, q3, r43, r42, r4);
  R_i = Res_b02(h_i, La); gcd in Q[n] of the pairwise Res_v(R_a, R_b), accumulated until it has no real zero
  other than 0.

Branch B, b11 != 0.  Mb = 0 is linear in b02 with a unit coefficient; then La = 0 is linear in b11^2 with a unit
  coefficient (b11^2 = beta(n, v)); then Mc = 0 becomes one equation E(n, v) = 0.  So linear modes exist only on
  the curve E = 0 (and need beta > 0 to be real).  Each minor is h0 + b11 h1 with h0, h1 in (n, v) after
  b11^2 = beta; its real and imaginary parts give conditions c = h0 (if h1 = 0) or c = h0^2 - beta h1^2.
  gcd in Q[n] of the Res_v(c_i, E), accumulated in the same way.

A lift at n0 makes every resultant of its branch vanish at n0.  Exact.  Nothing is written to disk.
"""
import contextlib
import io
import itertools
import sys
import time
from fractions import Fraction
from math import lcm

import sympy as sp
from flint import fmpz_mpoly_ctx, fmpz_poly

sys.argv = [sys.argv[0], "x1=0,-1"]
path = "swarm/M276/circlelift.py"
ns = {"__name__": "circlelift_exec", "__file__": path}
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    try:
        exec(compile(open(path).read(), path, "exec"), ns)
    except AssertionError:      # circlelift.py stops in tosym() at the leftover constant b02
        pass
W = ns["W"]
R, g, names, red = W.R, W.g, list(W.names), W.red
idx = {t: i for i, t in enumerate(names)}
left = ns["left"]
assert len(left) == 3
print("\n==== circlem1 (x1 = -j n) | engine %.0f s" % (time.time() - t0), flush=True)

# ---- the circle condition
I2val = [val for t, _, val in W.solved if t == "I2"]
assert len(I2val) == 1, "I2 was not solved by the elimination in this mode"
circle = red(I2val[0] - g["n"])
cc = W.coeff_in(circle, "pp")
inv = W.unit_inverse(cc[0])
assert inv is not None
ppval = red(-cc[1]*inv)
print("elimination: I2 =", I2val[0])
print("circle condition I2 = n:  pp =", ppval)
img = [ppval if t == "pp" else g[t] for t in names]


def sub(f):
    return red(f.compose(*img))


L3 = [sub(f) for f in left]
rown = ("Q2", "Q3", "C43", "C42", "Q4")
vec = {s: [sub(c) for c in ns["noga"](s)] for s in rown}
minors = {tr: ns["det3"](*(vec[s] for s in tr)) for tr in itertools.combinations(rown, 3)}
for f in L3 + list(minors.values()):
    for t, d in zip(names, f.degrees()):
        assert d == 0 or t in ("j", "n", "ni", "v", "b11", "b02"), t
print("constraints: terms", [len(f) for f in L3], "| minors: terms", [len(f) for f in minors.values()],
      "| %.0f s" % (time.time() - t0), flush=True)


def by_b11(f):
    out = {}
    i = idx["b11"]
    for mon, co in zip(f.monoms(), f.coeffs()):
        m = list(mon)
        k = int(m[i])
        m[i] = 0
        out.setdefault(k, {})[tuple(m)] = co
    return {k: R.from_dict(d) for k, d in out.items()}


def toz(f, ctx, vars_):
    """j-free engine polynomial in n, ni and vars_ -> fmpz_mpoly in (n,) + vars_, cleared of 1/n and denominators"""
    mons = list(zip(f.monoms(), f.coeffs()))
    if not mons:
        return None
    shift = max(int(m[idx["ni"]]) for m, _ in mons)
    d = {}
    for m, c in mons:
        for t in names:
            assert m[idx[t]] == 0 or t in ("n", "ni") + vars_, t
        key = (int(m[idx["n"]]) - int(m[idx["ni"]]) + shift,) + tuple(int(m[idx[t]]) for t in vars_)
        d[key] = d.get(key, 0) + Fraction(int(c.p), int(c.q))
    d = {k: x for k, x in d.items() if x != 0}
    if not d:
        return None
    den = lcm(*[x.denominator for x in d.values()])
    return ctx.from_dict({k: int(x*den) for k, x in d.items()})


def univ(f):
    co = {}
    for mon, c in f.to_dict().items():
        assert all(e == 0 for e in mon[1:])
        co[int(mon[0])] = int(c)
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


def verdict(gg, what):
    if gg.degree() == nval(gg):
        print("RESULT %s: the gcd is a constant times a power of n: no second-order lift at any n != 0" % what)
    elif real_zeros(gg) == 0:
        print("RESULT %s: the gcd has no real zero other than 0: no second-order lift at any real n != 0" % what)
    else:
        _, fac = gg.factor()
        rational = [f for f, m in fac if f.degree() == 1 and f != fmpz_poly([0, 1])]
        print("RESULT %s: the gcd keeps real zeros; rational roots other than 0: %s | %s"
              % (what, rational, "no lift at integer n >= 1" if not rational else "INCONCLUSIVE there"))
        for f, m in fac:
            if f != fmpz_poly([0, 1]) and f.degree() <= 8:
                print("   factor, multiplicity %d: %s" % (m, f))


# ================= Branch A: b11 = 0
print("\n---- branch A: b11 = 0")
assert all(0 not in by_b11(f) for f in L3[1:]), "second and third constraint: factor b11"
ctxA = fmpz_mpoly_ctx.get(["n", "v", "b02"])
reA, imA = W.split(by_b11(L3[0])[0])
assert imA == 0
La = toz(reA, ctxA, ("v", "b02"))
print("La degrees (n, v, b02):", tuple(La.degrees()))
hs, labels = [], []
for tr, e in minors.items():
    e0 = by_b11(e).get(0)
    if e0 is None:
        continue
    for lab, h in zip(("re", "im"), W.split(e0)):
        z = toz(h, ctxA, ("v", "b02"))
        if z is not None:
            hs.append(z)
            labels.append("/".join(tr) + " " + lab)
print("nonzero parts of the ten minors:", len(hs))
for lab, h in zip(labels, hs):
    print("   part", lab, "degrees (n, v, b02)", tuple(h.degrees()))
Rs = [h.resultant(La, "b02") for h in hs]
assert all(r != 0 for r in Rs)
gR = Rs[0]
for r in Rs[1:]:
    gR = gR.gcd(r)
print("gcd of the R_i = Res_b02(h_i, La): degrees (n, v)", tuple(gR.degrees())[:2], "| %.0f s" % (time.time() - t0),
      flush=True)
assert gR.degrees()[1] == 0, "the R_i have a common factor that depends on v"
gg = None
used = 0
for a, b in itertools.combinations(range(len(Rs)), 2):
    r = univ(Rs[a].resultant(Rs[b], "v"))
    used += 1
    if r == 0:
        print("   Res_v of parts %d, %d is identically zero" % (a, b))
        continue
    g2 = r if gg is None else gg.gcd(r)
    if gg is None or g2.degree() != gg.degree():
        print("   after (%s) x (%s): gcd = %s | %.0f s" % (labels[a], labels[b], describe(g2), time.time() - t0),
              flush=True)
    gg = g2
    if gg.degree() == nval(gg) or real_zeros(gg) == 0:
        break
print("pairs used:", used)
verdict(gg, "branch A (b11 = 0)")

# ================= Branch B: b11 != 0
print("\n---- branch B: b11 != 0")
Mb = by_b11(L3[1])
assert set(Mb) == {1}
cb = W.coeff_in(Mb[1], "b02")
invb = W.unit_inverse(cb[0])
assert invb is not None
b02val = red(-cb[1]*invb)
img2 = [b02val if t == "b02" else g[t] for t in names]


def sub2(f):
    return red(f.compose(*img2))


LaB = by_b11(sub2(L3[0]))
assert set(LaB) <= {0, 2}
inv2 = W.unit_inverse(LaB[2])
assert inv2 is not None
beta = red(-LaB[0]*inv2)
McB = by_b11(sub2(L3[2]))
assert set(McB) <= {1, 3}
Ee = red(McB[1] + beta*McB.get(3, W.zero))
ctxB = fmpz_mpoly_ctx.get(["n", "v"])
reE, imE = W.split(Ee)
assert imE == 0
E = toz(reE, ctxB, ("v",))
reb, imb = W.split(beta)
assert imb == 0
print("b02 = (terms %d), b11^2 = beta (terms %d) | E degrees (n, v): %s | %.0f s"
      % (len(b02val), len(beta), tuple(E.degrees()), time.time() - t0), flush=True)
c, facE = E.factor()
print("E factors: degrees (n, v) and multiplicities", [(tuple(f.degrees()), m) for f, m in facE])
gg = None
used = 0
for tr, e in minors.items():
    d = by_b11(sub2(e))
    h0, h1 = W.zero, W.zero
    for k, cf in d.items():
        if k % 2 == 0:
            h0 = h0 + cf*beta**(k//2)
        else:
            h1 = h1 + cf*beta**((k - 1)//2)
    h0, h1 = red(h0), red(h1)
    for lab, a0, a1 in zip(("re", "im"), W.split(h0), W.split(h1)):
        cond = a0 if a1 == 0 else red(a0*a0 - beta*a1*a1)
        z = toz(cond, ctxB, ("v",))
        if z is None:
            continue
        r = univ(z.resultant(E, "v"))
        used += 1
        if r == 0:
            print("   minor %s %s: resultant with E identically zero" % ("/".join(tr), lab))
            continue
        g2 = r if gg is None else gg.gcd(r)
        if gg is None or g2.degree() != gg.degree():
            print("   after %s %s (degrees (n, v) %s, b11-odd part %s): gcd = %s | %.0f s"
                  % ("/".join(tr), lab, tuple(z.degrees()), "absent" if a1 == 0 else "present", describe(g2),
                     time.time() - t0), flush=True)
        gg = g2
    if gg is not None and (gg.degree() == nval(gg) or real_zeros(gg) == 0):
        break
print("conditions used:", used)
verdict(gg, "branch B (b11 != 0)")
print("seconds", round(time.time() - t0, 1))
