"""M277. Interval certificate: a closed force-free member of x31 exists (p/q = 1/3, three cells).

Run: swarm/sw run M277 swarm/M277/forcefree_certify.py > swarm/M277/forcefree_certify.txt

Claim certified here (Arb ball arithmetic, 100 digits; X31's validated integrator closure_arb.integrate):
there is a conic (a, b, rho) and a transform n with
   f1 = 0, d_x = 1/2   (X31's closing map: the axis closes after three cells, closure_proof.md),
   H(A, om, J, n) / n = 0   (X31's obstruction: third order holds on the particular branch),
   pp(A, om, J, n) = 0      (force-free),
inside the box printed at the end.

Method (no derivative in rho is needed):
 1. Parametric Krawczyk test: for EVERY rho in R = [rho0 - w, rho0 + w] the map (a, b) -> (f1, f2)(a, b, rho) has
    exactly one zero in the box X, and its Jacobian is invertible on X x R.  So the zero (a(rho), b(rho)) is a
    continuous function of rho on R.
 2. Interval Newton in n: for every (a, b, rho) in X x R, H/n has exactly one root n in the interval N, and it is
    simple.  So n(rho) is continuous on R.
 3. At the two end points rho0 -+ w (exact rationals) the zero is enclosed to 1e-45 by a second Krawczyk test (it lies
    in X, so it is the zero of step 1), n is enclosed by interval Newton, and pp is evaluated: the two signs differ.
 4. Intermediate value theorem for rho -> pp(a(rho), b(rho), rho, n(rho)) on R.
Evidence level: exact / interval arithmetic, internally checked; relies on X31's integrator and its tail bound, on
X31's formulas for H and pp (runs/pressure_frequency_solutions.json) and on X31's closure criterion.
Start values: forcefree_mp.txt (34-digit mpmath run).
"""
import json
import sys
import time

import sympy as sp
from flint import arb, fmpq

sys.path.insert(0, "swarm/X31")
import closure_arb as CA  # sets ctx.dps = 100

T0 = time.time()
A0 = "2.140434107921469907804628348"
B0 = "0.5544058631890631635157625873"
RHO0 = "-0.3182774992224553673027939476"
N0 = "1.352755347741991339353420982"
W = fmpq(1, 10**24)      # half width in rho
R_X = arb("1e-20")       # radius of the box X in (a, b)
R_N = arb("1e-12")       # radius of the interval N (1e-13 with X of radius 1e-16 failed: N(N) too wide)
R_END = arb("1e-45")     # radius of the end-point boxes


def q_of(s):
    return fmpq(*sp.Rational(s).as_numer_denom()) if False else fmpq(int(sp.Rational(s).p), int(sp.Rational(s).q))


# ---- X31's formulas as exact rational functions, evaluated in Arb -------------------------------------------------
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
A_, J_, nu_, om_ = sp.symbols("A J nu om")
GENS = (A_, J_, om_, nu_)


def ratfun(expr):
    num, den = sp.fraction(sp.together(sp.sympify(expr)))
    return sp.Poly(sp.expand(num), *GENS, domain="QQ"), sp.Poly(sp.expand(den), *GENS, domain="QQ")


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
    num, den = rf
    d = peval(den, vals)
    assert d > 0 or d < 0, "denominator not certified nonzero"
    return peval(num, vals) / d


Hn_expr = sp.cancel(sp.sympify(data["residuals"][0]) / nu_)
HN = ratfun(Hn_expr)
DHN = ratfun(sp.diff(Hn_expr, nu_))
FORMS = {k: ratfun(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
print("H/n: numerator terms", len(HN[0].terms()), "denominator", HN[1].as_expr(), flush=True)


def geom(a, b, rho):
    om = 1 / (a * b).sqrt()
    return (a / b + b / a) / 2, om, rho * om


def krawczyk(ac, bc, rho, radius, Y=None):
    """Krawczyk test for (a, b) -> closure(a, b, rho) on the box of the given radius around the points (ac, bc).
    Returns (ok, image bounds, row sums, Y, f at the centre)."""
    f, J0, _ = CA.closure(ac, bc, rho)
    _, J, tail = CA.closure(ac + arb(0, radius), bc + arb(0, radius), rho)
    if Y is None:
        j = [[z.mid() for z in row] for row in J0]
        det = j[0][0] * j[1][1] - j[0][1] * j[1][0]
        Y = [[(j[1][1] / det).mid(), (-j[0][1] / det).mid()], [(-j[1][0] / det).mid(), (j[0][0] / det).mid()]]
    image, rows = [], []
    for i in range(2):
        move = abs(sum((Y[i][k] * f[k] for k in range(2)), arb(0)))
        err = sum((abs(arb(int(i == jj)) - sum((Y[i][k] * J[k][jj] for k in range(2)), arb(0))) for jj in range(2)), arb(0))
        image.append(move + radius * err)
        rows.append(err)
    ok = all(z < radius for z in image) and all(z < 1 for z in rows)
    return ok, image, rows, Y, f, tail


def newton_n(a, b, rho, N):
    """One interval Newton step for H/n in n on the interval N, uniformly on the given (a, b, rho)."""
    A, om, J = geom(a, b, rho)
    nc = N.mid()
    h = reval(HN, (A, J, om, nc))
    dh = reval(DHN, (A, J, om, N))
    assert dh > 0 or dh < 0, "dH/dn not certified nonzero"
    return nc - h / dh


def inside(x, box_mid, box_rad):
    """certified: the ball x lies in the open interval (box_mid - box_rad, box_mid + box_rad)"""
    return abs(x - box_mid) < box_rad


# ---- step 1: parametric Krawczyk ---------------------------------------------------------------------------------
a0, b0 = arb(q_of(A0)), arb(q_of(B0))
rho_q = q_of(RHO0)
rho_lo, rho_hi = arb(rho_q - W), arb(rho_q + W)
R = arb(rho_q) + arb(0, arb(W) * arb("1.000001"))
assert R.contains(rho_lo) and R.contains(rho_hi)
ok, image, rows, Y, f, tail = krawczyk(a0, b0, R, R_X)
print("\nstep 1: parametric Krawczyk, rho in", RHO0, "+-", W, ", X = (a0, b0) +-", R_X)
print("   f(centre, R)      =", [str(z) for z in f])
print("   image bounds      =", [str(z) for z in image], "< radius", R_X)
print("   contraction sums  =", [str(z) for z in rows], "< 1")
print("   Taylor tail sum   =", tail)
print("   ", "PASS" if ok else "FAIL", f"({time.time() - T0:.0f} s)", flush=True)
assert ok
X = (a0 + arb(0, R_X), b0 + arb(0, R_X))

# ---- step 2: n on X x R ------------------------------------------------------------------------------------------
n0 = arb(q_of(N0))
N = n0 + arb(0, R_N)
Nnew = newton_n(X[0], X[1], R, N)
ok2 = inside(Nnew, n0, R_N)
print("\nstep 2: interval Newton for H/n in n on X x R, N = n0 +-", R_N)
print("   N(N) =", Nnew, "inside N:", ok2)
A, om, J = geom(X[0], X[1], R)
dh = reval(DHN, (A, J, om, N))
print("   d(H/n)/dn on the box =", dh)
print("   ", "PASS" if ok2 else "FAIL", flush=True)
assert ok2
assert A > 1 and om > 0 and N > 0

# ---- step 3: the two end points ----------------------------------------------------------------------------------
signs = []
for name, rho_e in (("rho0 - w", rho_lo), ("rho0 + w", rho_hi)):
    ac, bc = a0, b0
    for it in range(3):
        fe, _, _ = CA.closure(ac, bc, rho_e)
        ac = (ac - (Y[0][0] * fe[0] + Y[0][1] * fe[1])).mid()
        bc = (bc - (Y[1][0] * fe[0] + Y[1][1] * fe[1])).mid()
    oke, image, rows, _, fe, _ = krawczyk(ac, bc, rho_e, R_END, Y)
    in_X = inside(ac + arb(0, R_END), a0, R_X) and inside(bc + arb(0, R_END), b0, R_X)
    ae, be = ac + arb(0, R_END), bc + arb(0, R_END)
    Ne = N
    for it in range(6):
        Nn = newton_n(ae, be, rho_e, Ne)
        assert inside(Nn, n0, R_N)
        Ne = Nn
    Ae, ome, Je = geom(ae, be, rho_e)
    pp = reval(FORMS["pp"], (Ae, Je, ome, Ne))
    print(f"\nstep 3, end point {name}:")
    print("   f(centre)         =", [str(z) for z in fe])
    print("   image bounds      =", [str(z) for z in image], "< radius", R_END)
    print("   contraction sums  =", [str(z) for z in rows])
    print("   end-point box inside X:", in_X)
    print("   a =", ae.str(40), " b =", be.str(40))
    print("   n =", Ne.str(40))
    print("   pp =", pp)
    sg = 1 if pp > 0 else (-1 if pp < 0 else 0)
    print("   sign of pp:", sg, "PASS" if (oke and in_X and sg) else "FAIL", f"({time.time() - T0:.0f} s)", flush=True)
    assert oke and in_X and sg
    signs.append(sg)

# ---- step 4 ------------------------------------------------------------------------------------------------------
print("\nstep 4: signs of pp at the two ends:", signs)
assert signs[0] * signs[1] < 0
A, om, J = geom(X[0], X[1], R)
print("\nCERTIFIED: a closed force-free member of x31 exists with")
print("   a   in", X[0])
print("   b   in", X[1])
print("   rho in", R)
print("   n   in", N)
for nm, val in (("A", A), ("om", om), ("J", J), ("I2 = J + (n - om) A", J + (N - om) * A)):
    print(f"   {nm} in", val)
for k in ("b20", "b02", "c30", "c12", "I4", "j2"):
    print(f"   {k} in", reval(FORMS[k], (A, J, om, N)))
print("   pp on the whole box (contains 0):", reval(FORMS["pp"], (A, J, om, N)))
print("   closed after 3 cells: L = 3 pi / om in", 3 * arb.pi() / om, "  w = n g = 3 n / (2 om) in", 3 * N / (2 * om))
print(f"   ({time.time() - T0:.0f} s)")
