"""M276. Second-order lift of the first-harmonic wave with a first pair on a circle (I2 = n), for general n.

Run from the repository root:  swarm/sw run M276 swarm/M276/circlelift.py MODE
(MODE = null, return, or x1=r,s with rational numbers: the wave x1 = n (r + j s))
Uses circlewave.py (same MODE) for the rows through xi^2.  Then, with I2 = n:
  * the linear constraint L(n, pp, v) = 0 left at orders 0, 1;
  * at order xi^2 the six rows are linear in U, S, ga.  C32 has ga with the coefficient j/2 and gives ga; Q2 and Q3
    then give U, S (determinant DELTA); each P5 row R in {C43, C42, Q4} leaves the 3 x 3 determinant NUM_R, and
    the lift exists iff NUM_R = 0 for the three rows (when DELTA != 0).
  * L is used to eliminate pp (MODE = return, L is linear in pp) or v (MODE = null, L is linear in v); the real and
    imaginary parts of the three numerators are six polynomials in (n, v) or (n, pp).  Their gcd is printed, and
    for n = 1, ..., 12 the gcd of the six univariate polynomials, and the pairwise gcds.
For MODE = return, n = 2 this is the test of X312/returnmode.md (three numerators of degree eleven in C = n v,
gcd one).
Nothing is written to disk.
"""
import sys

import sympy as sp

mode = sys.argv[1] if len(sys.argv) > 1 else "null"
sys.argv = [sys.argv[0], mode]
sys.path.insert(0, "swarm/M276")
import circlewave as W  # noqa: E402

R, g, names = W.R, W.g, W.names
j, n, ni = W.j, W.n, W.ni
img = [n if t == "I2" else g[t] for t in names]


def circ(f):
    return W.red(f.compose(*img))


def lin(f):
    """(cU, cS, cga, c1) of a polynomial that is linear in U, S, ga"""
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
print("\n==== circlelift, mode", mode, "with I2 = n")
print("linear constraints:", len(left))
for f in left:
    print("L =", f)
rows2 = {s: lin(circ(f)) for s, f in W.second.items()}
cU, cS, cG, c1 = rows2["C32"]
assert cG == j/2
two = R.constant(2)


def noga(s):
    rU, rS, rG, r1 = rows2[s]
    return [W.red(rU + two*j*rG*cU), W.red(rS + two*j*rG*cS), W.red(r1 + two*j*rG*c1)]


q2, q3 = noga("Q2"), noga("Q3")
delta = W.red(q2[0]*q3[1] - q2[1]*q3[0])
print("DELTA terms", len(delta))


def det3(a, b, c):
    return W.red(a[0]*(b[1]*c[2] - b[2]*c[1]) - a[1]*(b[0]*c[2] - b[2]*c[0]) + a[2]*(b[0]*c[1] - b[1]*c[0]))


num = {s: det3(q2, q3, noga(s)) for s in ("C43", "C42", "Q4")}
for s, f in num.items():
    print("NUM", s, "terms", len(f), "degrees", {t: d for t, d in zip(names, f.degrees()) if d > 0}, flush=True)

# ---- to sympy
sn, sv, spp, sI = sp.symbols("n v pp I")


def tosym(f):
    """flint polynomial in j, n, ni, v, vi, pp -> sympy expression (j -> I, ni -> 1/n, vi -> 1/v)"""
    e = 0
    for mon, co in zip(f.monoms(), f.coeffs()):
        d = dict(zip(names, mon))
        for t, k_ in d.items():
            assert k_ == 0 or t in ("j", "n", "ni", "v", "vi", "pp"), t
        e += (sp.Rational(int(co.p), int(co.q))*sI**d["j"]*sn**(d["n"] - d["ni"])*sv**(d["v"] - d["vi"])
              * spp**d["pp"])
    return e


if len(left) != 1:
    print("more than one linear constraint in (n, pp, v): numerators and their gcd")
    Ls = [sp.Poly(sp.numer(sp.together(tosym(f))), sn, sv, spp) for f in left]
    gl = Ls[0]
    for q_ in Ls[1:]:
        gl = sp.gcd(gl, q_)
    for q_ in Ls:
        print("   constraint degrees (n, v, pp):", q_.degree_list(), "terms", len(q_.terms()))
    print("   gcd of the constraints:", sp.factor(gl.as_expr()))
    print("STOP: no second-order test for this direction")
    sys.exit(0)
L = sp.numer(sp.together(tosym(left[0])))
elim = sv if mode == "null" else spp
other = spp if mode == "null" else sv
Lp = sp.Poly(L, elim)


def split_ri(e):
    """real and imaginary part of a polynomial expression in I with real symbols"""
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


if Lp.degree() != 1:
    # General direction: L is not linear in pp.  For each n, a common zero (v, pp) of L and of the real and
    # imaginary parts of the three numerators makes every resultant in pp vanish at that v.  A constant gcd of
    # the resultants therefore excludes a lift; a nonconstant gcd is inconclusive.
    print("L has degree", Lp.degree(), "in pp: test by resultants in pp, one n at a time")
    raw = []
    for s in ("C43", "C42", "Q4"):
        raw += [h for h in split_ri(sp.numer(sp.together(tosym(num[s])))) if h != 0]
    print("nonzero real parts of the numerators:", len(raw))
    for n0 in range(1, 13):
        Ln = sp.Poly(L.subs(sn, n0), spp)
        res = [sp.Poly(sp.resultant(sp.Poly(h.subs(sn, n0), spp), Ln, spp), sv) for h in raw]
        res = [q_ for q_ in res if not q_.is_zero]
        gu = res[0]
        for q_ in res[1:]:
            gu = sp.gcd(gu, q_)
        verdict = "no lift" if gu.degree() == 0 else "INCONCLUSIVE"
        print("n = %d: %d resultants, degrees in v %s | gcd: %s | %s"
              % (n0, len(res), [q_.degree() for q_ in res], sp.factor(gu.as_expr()), verdict), flush=True)
    sys.exit(0)
L1, L0 = Lp.all_coeffs()
print("eliminate", elim, "=", sp.factor(-L0/L1))
# the exceptional locus L1 = 0: there the linear constraint needs L0 = 0 as well
sol1 = sp.solve(sp.Eq(L1, 0), other)
assert len(sol1) == 1
print("L1 = 0 at", other, "=", sp.factor(sol1[0]), "| L0 there =", sp.factor(sp.together(L0.subs(other, sol1[0]))))


def parts(f):
    """numerator of f at elim = -L0/L1, split into real and imaginary part (polynomials in n and `other`)"""
    e = sp.numer(sp.together(tosym(f)))
    pe = sp.Poly(e, elim)
    d = pe.degree()
    e2 = sp.expand(sum(c*(-L0)**(d - i)*L1**i for i, c in enumerate(pe.all_coeffs())))
    pI = sp.Poly(e2, sI)
    re = im = 0
    for (k_,), c in pI.terms():
        if k_ % 4 == 0:
            re += c
        elif k_ % 4 == 1:
            im += c
        elif k_ % 4 == 2:
            re -= c
        else:
            im -= c
    return sp.expand(re), sp.expand(im)


six = []
for s in ("C43", "C42", "Q4"):
    re, im = parts(num[s])
    six += [re, im]
    for lab, h in (("re", re), ("im", im)):
        ph = sp.Poly(h, sn, other) if h != 0 else None
        print("PART", s, lab, "zero" if ph is None else "degree in (n, %s) = %s, terms %d"
              % (other, ph.degree_list(), len(ph.terms())), flush=True)
dre, dim_ = parts(delta)
print("DELTA after elimination: re terms", len(sp.Add.make_args(dre)), "im terms", len(sp.Add.make_args(dim_)))

nz = [h for h in six if h != 0]
gg = sp.Poly(nz[0], sn, other)
for h in nz[1:]:
    gg = sp.gcd(gg, sp.Poly(h, sn, other))
print("gcd of the", len(nz), "nonzero parts in Q[n, %s]:" % other, sp.factor(gg.as_expr()))
for a_i in range(len(nz)):
    for b_i in range(a_i + 1, len(nz)):
        g2 = sp.gcd(sp.Poly(nz[a_i], sn, other), sp.Poly(nz[b_i], sn, other))
        print("gcd of nonzero parts", a_i, "and", b_i, ":", sp.factor(g2.as_expr()))
for n0 in range(1, 13):
    polys = [sp.Poly(h.subs(sn, n0), other) for h in nz]
    polys = [q for q in polys if not q.is_zero]
    gu = polys[0]
    for q in polys[1:]:
        gu = sp.gcd(gu, q)
    degs = [q.degree() for q in polys]
    print("n = %d: degrees in %s %s | gcd: %s" % (n0, other, degs, sp.factor(gu.as_expr())), flush=True)
    if mode == "return" and n0 == 2:
        Cs = sp.symbols("C")
        print("   n = 2, C = 2 v: pp =", sp.factor((-L0/L1).subs(sn, 2).subs(sv, Cs/2)))
        for s, q in zip(("C43 re", "C43 im", "C42 re", "C42 im", "Q4 re", "Q4 im"), six):
            if q != 0:
                qc = sp.factor(sp.Poly(q.subs(sn, 2), sv).as_expr().subs(sv, Cs/2))
                print("   n = 2, C = 2 v:", s, "=", qc)
