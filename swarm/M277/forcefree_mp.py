"""M277. Two closed force-free members of x31 at 30 digits (mpmath; X31's Taylor integrator closure_mp.integrate).

Run: swarm/sw run M277 swarm/M277/forcefree_mp.py > swarm/M277/forcefree_mp.txt
Unknowns (a, b, rho, n); equations f1 = 0, d_x = cos(pi p/q), H/n = 0, pp = 0 (as forcefree_polish.py).
Start values: swarm/M277/forcefree_closed.json (float64).  Evidence level: numerical (to 1e-28).
"""
import json
import sys
import mpmath as mp
import sympy as sp

sys.path.insert(0, "swarm/X31")
import closure_mp as CM

mp.mp.dps = 34
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
A_, J_, nu_, om_ = sp.symbols("A J nu om")
Hn = sp.lambdify((A_, J_, om_, nu_), sp.cancel(sp.sympify(data["residuals"][0]) / nu_), "mpmath")
FORMS = {k: sp.lambdify((A_, J_, om_, nu_), sp.sympify(v), "mpmath") for blk in ("Q2", "Q3") for k, v in data[blk].items()}
recs = json.load(open("swarm/M277/forcefree_closed.json"))
WANT = [(1, 2), (1, 3)]


def geom(a, b, rho):
    om = 1 / mp.sqrt(a * b)
    al2 = a / b
    return (al2 + 1 / al2) / 2, om, rho * om


for (p, q) in WANT:
    r = next(x for x in recs if x["p"] == p and x["q"] == q)
    target = mp.cos(mp.pi * p / q)

    def F(a, b, rho, n):
        y = CM.integrate(a, b, rho, mp.pi / 2, 8, 60)
        c = rho * mp.pi / 2
        d = [-mp.sin(c) * y[6 + j] + mp.cos(c) * y[9 + j] for j in range(3)]
        A, om, J = geom(a, b, rho)
        return [-y[1] * d[2] + y[2] * d[1], d[0] - target, Hn(A, J, om, n), FORMS["pp"](A, J, om, n)]

    sol = mp.findroot(F, [mp.mpf(r["a"]), mp.mpf(r["b"]), mp.mpf(r["rho"]), mp.mpf(r["n"])], tol=mp.mpf("1e-28"), maxsteps=12)
    a, b, rho, n = [sol[i] for i in range(4)]
    res = F(a, b, rho, n)
    A, om, J = geom(a, b, rho)
    # whole curve: q cells
    y = CM.integrate(a, b, rho, q * mp.pi, 16 * q, 60)
    clo = mp.norm(y[:3]) / om
    print(f"p/q = {p}/{q}: closed after {q} cells")
    for nm, val in (("A", A), ("om", om), ("J", J), ("n", n), ("I2", J + (n - om) * A), ("a", a), ("b", b), ("rho", rho)):
        print(f"   {nm} = {mp.nstr(val, 28)}")
    for k in ("b20", "b02", "pp", "c30", "c12", "I4", "j2"):
        print(f"   {k} = {mp.nstr(FORMS[k](A, J, om, n), 20)}")
    print("   residuals (f1, d_x - cos, H/n, pp):", [mp.nstr(z, 3) for z in res])
    print("   whole curve: |x(L) - x(0)| =", mp.nstr(clo, 3), " |T(L) - T(0)| =",
          mp.nstr(mp.norm([y[3], y[4], y[5] - 1]), 3), " L =", mp.nstr(q * mp.pi / om, 15), " w = n g =", mp.nstr(q * n / (2 * om), 15),
          flush=True)
