"""M277. Interval certificates for closed members OUTSIDE the range of X31's integrator (|a| < 3, |b| < 1, |rho| < 1/2),
with the same Taylor integrator and the same Cauchy tail argument, the constants computed from the actual parameters.

Run: swarm/sw run M277 swarm/M277/closed_certify2.py FAMILY > swarm/M277/closed_certify2_FAMILY.txt
     FAMILY = sm | ff | fp | fm        (writes swarm/M277/closed_certified2_FAMILY.json)

Families (closed conic geometries from closed_pairs.json, forcefree_closed.json):
  sm   S- (x31_m1_pair): n = -om, H(A, om, J, -om) = 0; second pair free.  pp is reported (pp != 0: radial convention)
  ff   force-free members of x31 with q <= 3 not covered by closed_certify.py
  fp   F+ on a plateau (first_pair_p2), members not covered by closed_certify.py
  fm   F- on a plateau (t_first): n = -2 om, I2 = J - 3 om A, 63 A^3 W^2 + 42 A^2 I2 W + 7 A I2^2 + 81 A W^2 - 54 I2 W - 14 = 0
Method: steps 0-5 of closed_certify.py.

Tail bound (X31 closure_proof.md, "Rigorous Taylor integration", with general constants).  The 36 unknowns (12 state
variables, their a- and b-derivatives) solve a linear ODE y' = M(t) y.  For complex t in a disk of radius R about a
real centre, |cos(w t)|, |sin(w t)| <= exp(|w| R) and |w| <= |rho| + 1, so with E = exp((|rho| + 1) R)
   |k1| + |k2| <= (|a + b| + |a - b|) E = 2 max(|a|, |b|) E,     |d_a k1| + |d_a k2| <= 2 E  (same for b),
and the infinity norm of M is at most c = (2 max(|a|, |b|) + 2) E (position rows have norm 1 <= c).  If B bounds the
initial values, the solution is bounded by B exp(c R) on the disk, and Cauchy's estimate bounds the Taylor remainder of
degree N at distance h < R by B exp(c R) (h/R)^(N+1) / (1 - h/R).  X31's code is the case R = 1/2, c < 24.
Here R = 1/4; closing map: 32 steps on [0, pi/2] (h = pi/64, h/R < 1/5), N = 120; embedding cells: N = 64, h/R < 1/5.
Self-test: on the member of forcefree_certify.txt this integrator and X31's give overlapping enclosures.
Embedding: X31's argument with |T'| <= kmax = max(a, b): neighbouring cells need 2 kmax h < 1.
Evidence level: interval arithmetic (Arb, 100 digits), internally checked; the tail bound above is this lane's
generalisation of X31's and has not been reviewed.
"""
import json
import sys
import time

import sympy as sp
from flint import arb, ctx, fmpq

sys.path.insert(0, "swarm/X31")
import closure_arb as CA
import embedding_arb as EA

ctx.dps = 100
T0 = time.time()
W_Q = fmpq(1, 10**24)
R_X = arb("1e-20")
R_N = arb("1e-12")
R_END = arb("1e-45")

# ---- exact formulas ----------------------------------------------------------------------------------------------
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
A_, J_, nu_, om_ = sp.symbols("A J nu om")
GX = (A_, J_, om_, nu_)


def ratfun(expr, gens):
    num, den = sp.fraction(sp.together(expr))
    return sp.Poly(sp.expand(num), *gens, domain="QQ"), sp.Poly(sp.expand(den), *gens, domain="QQ")


def peval(poly, vals):
    tot = arb(0)
    for mon, c in poly.terms():
        t = arb(fmpq(int(c.p), int(c.q)))
        for v, e in zip(vals, mon):
            if e:
                t *= v ** int(e)
        tot += t
    return tot


def reval(rf, vals):
    d = peval(rf[1], vals)
    assert d > 0 or d < 0, "denominator not certified nonzero"
    return peval(rf[0], vals) / d


Hn_expr = sp.cancel(sp.sympify(data["residuals"][0]) / nu_)
HN = ratfun(Hn_expr, GX)
DHN = ratfun(sp.diff(Hn_expr, nu_), GX)
X31 = {k: ratfun(sp.sympify(v), GX) for blk in ("Q2", "Q3") for k, v in data[blk].items()}

A, W = sp.symbols("A W", positive=True)
I2, pp = sp.symbols("I2 pp")
LOC = dict(A=A, W=W, I2=I2, pp=pp)
d1 = json.load(open("swarm/M277/pairs/pairs_2_1_shear.json"))
d2 = json.load(open("swarm/M277/pairs/pairs_2_1_plateau.json"))
q1 = sp.expand(sp.numer(sp.together(sp.sympify(d1["eqs"]["C32[0,0]"], locals=LOC))))
q2 = sp.expand(sp.numer(sp.together(sp.sympify(d2["eqs"]["Q3[2,0]"], locals=LOC))))
lc1, lc2 = sp.Poly(q1, pp).LC(), sp.Poly(q2, pp).LC()
lin = sp.expand(q1 * lc2 - q2 * lc1)
assert sp.Poly(lin, pp).degree() == 1
pps = sp.solve(lin, pp)[0]
Phi = sp.expand(sp.numer(sp.together(q1.subs(pp, pps))))
GP = (A, W, I2)
PHI = sp.Poly(Phi, *GP, domain="QQ")
PPS = ratfun(pps, GP)
LC1 = ratfun(lc1, GP)
V1 = ratfun(sp.sympify(d1["solved"]["b1C"], locals=LOC), (A, W, I2, pp))
Q1 = sp.Poly(q1, A, W, I2, pp, domain="QQ")
Q2P = sp.Poly(q2, A, W, I2, pp, domain="QQ")
print("H/n terms", len(HN[0].terms()), "| Phi terms", len(PHI.terms()), "| leading coefficient of C32[0,0] in pp:", lc1, flush=True)


RDISK = arb("1/4")


def up(x):
    """an upper bound of |x| (as a ball)"""
    ax = abs(x)
    return (ax.mid() + ax.rad()) * (1 + arb("1e-30"))


def norm_bound(a, b, rho, sens):
    ua, ub = up(a), up(b)
    amax = ua if ua > ub else (ub if ub > ua else ua + ub)
    E = ((up(rho) + 1) * RDISK).exp()
    c = (2 * amax + (2 if sens else 0)) * E
    if not c > 1:
        c = c + 1
    return amax, c


def integrate(a, b, rho, steps=32, order=120):
    """CA.integrate with the general tail bound of the docstring"""
    zero = arb(0)
    amax, c = norm_bound(a, b, rho, True)
    y = [arb(z) for z in [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0]] + [zero] * 24
    h = arb.pi() / (2 * steps)
    ratio = h / RDISK
    assert ratio < arb("1/5")
    max_tail = zero
    for step in range(steps):
        cm, sm = CA.trig_coeff(rho - 1, step * h, order)
        cp, sp_ = CA.trig_coeff(rho + 1, step * h, order)
        ka1 = [(cm[n] + cp[n]) / 2 for n in range(order)]
        kb1 = [(cm[n] - cp[n]) / 2 for n in range(order)]
        ka2 = [(sm[n] + sp_[n]) / 2 for n in range(order)]
        kb2 = [(sm[n] - sp_[n]) / 2 for n in range(order)]
        k1 = [a * ka1[n] + b * kb1[n] for n in range(order)]
        k2 = [a * ka2[n] + b * kb2[n] for n in range(order)]
        coeff = [y]
        for n in range(order):
            nxt = [zero] * 36
            for group in range(3):
                off = 12 * group
                for j in range(3):
                    nxt[off + j] = coeff[n][off + j + 3] / (n + 1)
                    t = sum((k1[l] * coeff[n - l][off + j + 6] + k2[l] * coeff[n - l][off + j + 9] for l in range(n + 1)), zero)
                    e1 = -sum((k1[l] * coeff[n - l][off + j + 3] for l in range(n + 1)), zero)
                    e2 = -sum((k2[l] * coeff[n - l][off + j + 3] for l in range(n + 1)), zero)
                    if group:
                        dk1, dk2 = (ka1, ka2) if group == 1 else (kb1, kb2)
                        t += sum((dk1[l] * coeff[n - l][j + 6] + dk2[l] * coeff[n - l][j + 9] for l in range(n + 1)), zero)
                        e1 -= sum((dk1[l] * coeff[n - l][j + 3] for l in range(n + 1)), zero)
                        e2 -= sum((dk2[l] * coeff[n - l][j + 3] for l in range(n + 1)), zero)
                    nxt[off + j + 3] = t / (n + 1); nxt[off + j + 6] = e1 / (n + 1); nxt[off + j + 9] = e2 / (n + 1)
            coeff.append(nxt)
        B = arb(1)
        while not all(abs(z) < B for z in y):
            B *= 2
        tail = B * (c * RDISK).exp() * ratio ** (order + 1) / (1 - ratio)
        max_tail += tail
        y = []
        for j in range(36):
            z = coeff[-1][j]
            for cf in reversed(coeff[:-1]):
                z = z * h + cf[j]
            y.append(z + arb(0, tail))
    return y, max_tail


def step12(y, a, b, rho, t, h, order=64):
    """EA.step with the general tail bound"""
    zero = arb(0)
    amax, c = norm_bound(a, b, rho, False)
    ratio = h / RDISK
    assert ratio < arb("1/5")
    cm, sm = CA.trig_coeff(rho - 1, t, order)
    cp, sp_ = CA.trig_coeff(rho + 1, t, order)
    k1 = [((a + b) * cm[n] + (a - b) * cp[n]) / 2 for n in range(order)]
    k2 = [((a + b) * sm[n] + (a - b) * sp_[n]) / 2 for n in range(order)]
    coeff = [y]
    for n in range(order):
        nxt = [coeff[n][j + 3] / (n + 1) for j in range(3)] + [zero] * 9
        for j in range(3):
            nxt[j + 3] = sum((k1[l] * coeff[n - l][j + 6] + k2[l] * coeff[n - l][j + 9] for l in range(n + 1)), zero) / (n + 1)
            nxt[j + 6] = -sum((k1[l] * coeff[n - l][j + 3] for l in range(n + 1)), zero) / (n + 1)
            nxt[j + 9] = -sum((k2[l] * coeff[n - l][j + 3] for l in range(n + 1)), zero) / (n + 1)
        coeff.append(nxt)
    B = arb(1)
    while not all(abs(z) < B for z in y):
        B *= 2
    tail = B * (c * RDISK).exp() * ratio ** (order + 1) / (1 - ratio)
    out = []
    for j in range(12):
        z = coeff[-1][j]
        for cf in coeff[-2::-1]:
            z = z * h + cf[j]
        out.append(z + arb(0, tail))
    return out


def geom(a, b, rho):
    om = 1 / (a * b).sqrt()
    return (a / b + b / a) / 2, om, rho * om


def closure(a, b, rho, target):
    """X31's closing map with the angle pi p/q: (f1, d_x - target) and its Jacobian in (a, b)."""
    y, tail = integrate(a, b, rho)
    c = rho * arb.pi() / 2
    sn, cs = c.sin(), c.cos()
    d = [-sn * y[6 + j] + cs * y[9 + j] for j in range(3)]
    f = [-y[1] * d[2] + y[2] * d[1], d[0] - target]
    J = []
    for k in range(2):
        off = 12 * (k + 1)
        dd = [-sn * y[off + 6 + j] + cs * y[off + 9 + j] for j in range(3)]
        J.append([-y[off + 1] * d[2] - y[1] * dd[2] + y[off + 2] * d[1] + y[2] * dd[1], dd[0]])
    return f, [[J[j][i] for j in range(2)] for i in range(2)], tail


def inv2(Jm):
    j = [[z.mid() for z in row] for row in Jm]
    det = j[0][0] * j[1][1] - j[0][1] * j[1][0]
    return [[(j[1][1] / det).mid(), (-j[0][1] / det).mid()], [(-j[1][0] / det).mid(), (j[0][0] / det).mid()]]


def refine_ab(a, b, rho, target, iters=7):
    for _ in range(iters):
        f, Jm, _ = closure(a, b, rho, target)
        if abs(f[0]) < arb("1e-70") and abs(f[1]) < arb("1e-70"):
            break
        Y = inv2(Jm)
        a = (a - (Y[0][0] * f[0] + Y[0][1] * f[1])).mid()
        b = (b - (Y[1][0] * f[0] + Y[1][1] * f[1])).mid()
    return a, b


def krawczyk(ac, bc, rho, radius, target, Y=None):
    f, J0, _ = closure(ac, bc, rho, target)
    _, J, _ = closure(ac + arb(0, radius), bc + arb(0, radius), rho, target)
    if Y is None:
        Y = inv2(J0)
    image, rows = [], []
    for i in range(2):
        move = abs(sum((Y[i][k] * f[k] for k in range(2)), arb(0)))
        err = sum((abs(arb(int(i == jj)) - sum((Y[i][k] * J[k][jj] for k in range(2)), arb(0))) for jj in range(2)), arb(0))
        image.append(move + radius * err)
        rows.append(err)
    return all(z < radius for z in image) and all(z < 1 for z in rows), image, rows, Y


def newton_n(a, b, rho, N):
    Av, om, J = geom(a, b, rho)
    nc = N.mid()
    dh = reval(DHN, (Av, J, om, N))
    assert dh > 0 or dh < 0, "dH/dn not certified nonzero"
    return nc - reval(HN, (Av, J, om, nc)) / dh


def inside(x, mid, rad):
    return abs(x - mid) < rad


def sgn(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def g_fp(a, b, rho):
    Av, om, J = geom(a, b, rho)
    return peval(PHI, (Av, om, J + om * Av))


def g_sm(a, b, rho):
    Av, om, J = geom(a, b, rho)
    return reval(HN, (Av, J, om, -om))


def g_fm(a, b, rho):
    Av, om, J = geom(a, b, rho)
    i2 = J - 3 * om * Av
    return 63 * Av**3 * om**2 + 42 * Av**2 * i2 * om + 7 * Av * i2**2 + 81 * Av * om**2 - 54 * i2 * om - 14


GFUN = {"fp": g_fp, "sm": g_sm, "fm": g_fm}


def embedded(a, b, rho, q):
    amax, _ = norm_bound(a, b, rho, False)
    assert a > 0 and b > 0
    for M in (128 * q, 256 * q, 512 * q):
        h = q * arb.pi() / M
        y = [arb(z) for z in [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0]]
        y = step12(y, a, b, rho, arb(0), h / 2)
        cen = [y[:3]]
        for i in range(1, M):
            y = step12(y, a, b, rho, (arb(i) - arb("1/2")) * h, h)
            cen.append(y[:3])
        bad = 0
        minratio = arb(10000)
        h2 = h * h
        for i in range(M):
            ci = cen[i]
            for j in range(i + 2, M):
                if M - (j - i) < 2:
                    continue
                cj = cen[j]
                ds = (ci[0] - cj[0]) ** 2 + (ci[1] - cj[1]) ** 2 + (ci[2] - cj[2]) ** 2
                if not ds > h2:
                    bad += 1
                r = ds / h2
                if r < minratio:
                    minratio = r
        if bad == 0 and 2 * amax * h < 1:
            return True, M, minratio
    return False, M, minratio


def certify(kind, p, q, a_f, b_f, rho_f, n_f=None):
    out = dict(kind=kind, p=p, q=q, certified_closed=False, certified_embedded=False)
    target = (arb.pi() * p / q).cos()

    def gpoint(rho, a, b, n):
        a, b = refine_ab(a, b, rho, target)
        if kind == "ff":
            for _ in range(8):
                Av, om, J = geom(a, b, rho)
                n = (n - reval(HN, (Av, J, om, n)) / reval(DHN, (Av, J, om, n))).mid()
            Av, om, J = geom(a, b, rho)
            return reval(X31["pp"], (Av, J, om, n)), a, b, n
        return GFUN[kind](a, b, rho), a, b, n

    # step 0: refinement (secant in rho)
    a, b = arb(a_f), arb(b_f)
    n = arb(n_f) if n_f is not None else None
    r0 = arb(rho_f)
    r1 = (r0 + arb("1e-9")).mid()
    g0, a, b, n = gpoint(r0, a, b, n)
    g1, a, b, n = gpoint(r1, a, b, n)
    for it in range(10):
        r2 = (r1 - g1 * (r1 - r0) / (g1 - g0)).mid()
        r0, g0 = r1, g1
        r1 = r2
        g1, a, b, n = gpoint(r1, a, b, n)
        if abs(r1 - r0) < arb("1e-34"):
            break
    rho_c, ac, bc, nc = r1, a, b, n
    print(f"   refined: a = {ac.str(30)}, b = {bc.str(30)}, rho = {rho_c.str(30)}" + (f", n = {nc.str(30)}" if kind == "ff" else ""),
          f"| g = {g1.str(5)} ({time.time() - T0:.0f} s)", flush=True)

    # step 1
    w = arb(W_Q)
    rho_lo, rho_hi = rho_c - w, rho_c + w
    R = rho_c + arb(0, w * arb("1.000001"))
    assert R.contains(rho_lo) and R.contains(rho_hi)
    ok, image, rows, Y = krawczyk(ac, bc, R, R_X, target)
    print("   step 1 (parametric Krawczyk): image", [z.str(5) for z in image], "< 1e-20; contraction", [z.str(5) for z in rows],
          "PASS" if ok else "FAIL", flush=True)
    assert ok, "step 1"
    X = (ac + arb(0, R_X), bc + arb(0, R_X))
    Av, om, J = geom(X[0], X[1], R)
    assert Av > 1 and om > 0
    # step 2
    N = None
    if kind == "ff":
        N = nc + arb(0, R_N)
        Nn = newton_n(X[0], X[1], R, N)
        ok2 = inside(Nn, nc, R_N)
        print("   step 2 (interval Newton in n): N(N) =", Nn.str(25), "inside N:", ok2, flush=True)
        assert ok2, "step 2"
        assert N > 0 or N < 0
        N = Nn
    # step 3
    signs, gs = [], []
    for rho_e in (rho_lo, rho_hi):
        ae, be = ac, bc
        for it in range(3):
            fe, _, _ = closure(ae, be, rho_e, target)
            ae = (ae - (Y[0][0] * fe[0] + Y[0][1] * fe[1])).mid()
            be = (be - (Y[1][0] * fe[0] + Y[1][1] * fe[1])).mid()
        oke, image, rows, _ = krawczyk(ae, be, rho_e, R_END, target, Y)
        aB, bB = ae + arb(0, R_END), be + arb(0, R_END)
        in_X = inside(aB, ac, R_X) and inside(bB, bc, R_X)
        assert oke and in_X, "step 3 (Krawczyk at an end point)"
        if kind == "ff":
            Ne = N
            for it in range(6):
                Nn = newton_n(aB, bB, rho_e, Ne)
                assert inside(Nn, nc, R_N)
                Ne = Nn
            Ae, ome, Je = geom(aB, bB, rho_e)
            g = reval(X31["pp"], (Ae, Je, ome, Ne))
        else:
            g = GFUN[kind](aB, bB, rho_e)
        signs.append(sgn(g))
        gs.append(g)
    print("   step 3: g at the two ends =", [z.str(8) for z in gs], "signs", signs, flush=True)
    assert signs[0] * signs[1] < 0, "step 3/4: no certified sign change"
    out["certified_closed"] = True
    out.update(a=X[0].str(25), b=X[1].str(25), rho=R.str(30), A=Av.str(25), om=om.str(25), J=J.str(25),
               L=(q * arb.pi() / om).str(20))
    if kind == "ff":
        vals = (Av, J, om, N)
        out.update(n=N.str(20), I2=(J + (N - om) * Av).str(15), w=(q * N / (2 * om)).str(15),
                   **{k: reval(X31[k], vals).str(12) for k in ("b20", "b02", "c30", "c12", "I4", "j2")})
        assert (N - om) > 0 or (N - om) < 0  # G != 0
    elif kind == "sm":
        vals = (Av, J, om, -om)
        ppv = reval(X31["pp"], vals)
        out.update(n=(-om).str(25), I2=(J - 2 * om * Av).str(20), w=f"{-q}/2", pp=ppv.str(12),
                   pp_nonzero=bool(ppv > 0 or ppv < 0), j2=reval(X31["j2"], vals).str(12), I4=reval(X31["I4"], vals).str(12))
    elif kind == "fm":
        out.update(n=(-2 * om).str(25), I2=(J - 3 * om * Av).str(20), w=str(-q))
    else:
        i2 = J + om * Av
        vp = (Av, om, i2)
        l1 = reval(LC1, vp)
        assert l1 > 0 or l1 < 0, "leading coefficient of C32[0,0] in pp vanishes"
        ppv = reval(PPS, vp)
        v1 = reval(V1, (Av, om, i2, ppv))
        assert v1 > 0 or v1 < 0, "first pair not certified nonzero"
        out.update(n=(2 * om).str(25), I2=i2.str(20), pp=ppv.str(12), V1=v1.str(12), w=(q * arb(1)).str(5))
    print("   CERTIFIED CLOSED:", {k: v for k, v in out.items() if k not in ("kind", "p", "q")}, flush=True)
    # step 5
    try:
        emb, M, ratio = embedded(X[0], X[1], R, q)
        out["certified_embedded"] = bool(emb)
        out["embedding"] = f"M = {M} cells, least |c_i - c_j|^2 / h^2 = {ratio.str(10)}"
        print("   embedding:", "CERTIFIED EMBEDDED" if emb else "NOT certified (the test failed; this proves nothing either way)",
              out["embedding"], f"({time.time() - T0:.0f} s)", flush=True)
    except AssertionError as e:
        out["embedding"] = "test not applicable: " + str(e)
        print("   embedding: test not applicable", e, flush=True)
    return out


fam = sys.argv[1]
# self-test of the generalised integrator against X31's on the member of forcefree_certify.txt
ta, tb, tr = arb("2.140434107921469907804628348"), arb("0.5544058631890631635157625873"), arb("-0.3182774992224553673027939476")
y1, _ = CA.integrate(ta, tb, tr)
y2, _ = integrate(ta, tb, tr)
assert all(u.overlaps(v) for u, v in zip(y1, y2)), "self-test failed"
print("self-test: generalised integrator overlaps X31's on 36 components; largest radius", max(v.rad() for v in y2).str(5), flush=True)


def in_x31_range(x):
    return abs(x["a"]) < 3 and abs(x["b"]) < 1 and abs(x["rho"]) < 0.5


ff = json.load(open("swarm/M277/forcefree_closed.json"))
cp = json.load(open("swarm/M277/closed_pairs.json"))
jobs = []
if fam == "ff":
    for x in ff:
        if not in_x31_range(x) and x["q"] <= 3:
            jobs.append(("ff", x["p"], x["q"], x["a"], x["b"], x["rho"], x["n"]))
else:
    key = {"sm": "S- (x31_m1_pair)", "fp": "F+ plateau (first_pair_p2)", "fm": "F- plateau (t_first)"}[fam]
    for x in cp[key]:
        if fam == "sm" or fam == "fm" or not in_x31_range(x):
            jobs.append((fam, x["p"], x["q"], x["a"], x["b"], x["rho"], None))
res = []
for job in jobs:
    print(f"\n{job[0]}  p/q = {job[1]}/{job[2]}  start a = {job[3]:.6f}, b = {job[4]:.6f}, rho = {job[5]:.6f}", flush=True)
    try:
        res.append(certify(*job))
    except AssertionError as e:
        print("   NOT CERTIFIED:", e, flush=True)
        res.append(dict(kind=job[0], p=job[1], q=job[2], certified_closed=False, certified_embedded=False, reason=str(e)))
    json.dump(res, open(f"swarm/M277/closed_certified2_{fam}.json", "w"), indent=1)
print("\nsummary:")
for r in res:
    print(f"   {r['kind']} p/q = {r['p']}/{r['q']}: closed {'CERTIFIED' if r['certified_closed'] else 'not certified'}, "
          f"embedded {'CERTIFIED' if r['certified_embedded'] else 'not certified'}")
print(f"({time.time() - T0:.0f} s)")
