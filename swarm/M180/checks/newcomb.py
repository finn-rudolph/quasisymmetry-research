"""M180 check: first variation of a cylindrical MHS equilibrium, one helical mode, general profiles.

Base: B0 = (0, Bt(r), Bz(r)), p0' = -Bz Bz' - Bt (r Bt)'/r (radial balance), periodic cylinder.
Mode: dB = (a, b, c)(r) e^{i(m theta + k z)}, dp = q(r) e^{i(...)}.
Equations: div dB = 0, curl(dB) x B0 + curl(B0) x dB = grad dp.

With F = m Bt/r + k Bz (= k.B0) and a = i F xi the script checks, exactly (rational functions of symbols):

  (1) force . B0 = -i F (q + p0' xi)                      -> q = -p0' xi where F != 0
  (2) after eliminating c (divergence) and q, the binormal row is algebraic in b with coefficient
      i |B0|^2 k0^2 / k, k0^2 = k^2 + m^2/r^2 (never zero) -> b, c, q are determined by xi, xi'
  (3) the radial row is then  (1/r) [ (f xi')' - g xi ]  with Newcomb's
          f = r F^2 / k0^2,
          g = 2 k^2 p0'/k0^2 + (k0^2 r^2 - 1)/(k0^2 r^2) r F^2 + 2 k^2/(r k0^4) (k Bz - m Bt/r) F
  (4) at a zero of F:  g = 2 k^2 p0'/k0^2.

  (5) the case k = 0, m != 0 (eliminating b from the divergence and c from the binormal row): the radial row is
      again (1/r) [ (f xi')' - g xi ] with f = r^3 F^2/m^2, g = (m^2 - 1) r F^2/m^2, so g/f = (m^2 - 1)/r^2.

Exit 0 iff (1)-(5) hold identically. No floating point.
"""
import sys
import sympy as sp

r = sp.symbols("r", positive=True)
th, zz = sp.symbols("theta z", real=True)
m, k = sp.symbols("m k", nonzero=True)
I = sp.I
E = sp.exp(I * (m * th + k * zz))

Bt = sp.Function("Bt")(r)
Bz = sp.Function("Bz")(r)
xi, b, c, q = [sp.Function(n)(r) for n in ("xi", "b", "c", "q")]
F = m * Bt / r + k * Bz
a = I * F * xi
k02 = k**2 + m**2 / r**2
p0p = -Bz * sp.diff(Bz, r) - Bt * sp.diff(r * Bt, r) / r


def curl_cyl(V):
    Vr, Vt, Vz = V
    return [
        sp.diff(Vz, th) / r - sp.diff(Vt, zz),
        sp.diff(Vr, zz) - sp.diff(Vz, r),
        (sp.diff(r * Vt, r) - sp.diff(Vr, th)) / r,
    ]


def cross(U, V):
    return [U[1] * V[2] - U[2] * V[1], U[2] * V[0] - U[0] * V[2], U[0] * V[1] - U[1] * V[0]]


B0 = [sp.Integer(0), Bt, Bz]
J0 = curl_cyl(B0)
dB = [a * E, b * E, c * E]
dJ = curl_cyl(dB)
lhs = [u + v for u, v in zip(cross(dJ, B0), cross(J0, dB))]
gdp = [sp.diff(q * E, r), sp.diff(q * E, th) / r, sp.diff(q * E, zz)]
eqs = [sp.expand((lhs[i] - gdp[i]) / E).doit() for i in range(3)]
div = sp.expand((sp.diff(r * a * E, r) / r + sp.diff(b * E, th) / r + sp.diff(c * E, zz)) / E).doit()

# replace functions and derivatives by plain symbols so that cancel() is fast
names = {}


def sym(expr):
    reps = {}
    for f, nm in ((Bt, "Bt"), (Bz, "Bz"), (xi, "xi"), (b, "b"), (c, "c"), (q, "q")):
        for n in (3, 2, 1):
            reps[sp.Derivative(f, (r, n))] = sp.Symbol(f"{nm}_{n}")
        reps[f] = sp.Symbol(f"{nm}_0")
    out = expr
    for n in (3, 2, 1):
        out = out.subs({d: s for d, s in reps.items() if isinstance(d, sp.Derivative) and d.derivative_count == n})
    out = out.subs({d: s for d, s in reps.items() if not isinstance(d, sp.Derivative)})
    assert not out.atoms(sp.Derivative) and not out.atoms(sp.Function), out.atoms(sp.Derivative)
    return out


def zero(expr):
    return sp.cancel(sp.together(sym(sp.expand(expr.doit())))) == 0


ok = True

# (1) force along B0
along = eqs[1] * Bt + eqs[2] * Bz
t1 = zero(along + I * F * (q + p0p * xi))
print("(1) force.B0 = -i F (q + p0' xi):", t1)
ok &= t1

# (2) eliminate c from the divergence, q = -p0' xi, then binormal row
c_sol = sp.solve(div, c)[0]
q_sol = -p0p * xi
binorm = (eqs[1] * Bz - eqs[2] * Bt).subs(c, c_sol).subs(q, q_sol).doit()
bs = sym(sp.expand(binorm))
b0 = sp.Symbol("b_0")
coef_b = sp.cancel(sp.diff(bs, b0))
rest = sp.cancel(bs - coef_b * b0)
alg = (not coef_b.has(b0)) and (not rest.has(b0)) and not any(s.name.startswith("b_") for s in bs.free_symbols if s != b0)
ratio = sp.factor(sp.cancel(coef_b / sym(F * k02)))
print("(2) binormal row algebraic in b:", alg, "| coefficient of b / (F k0^2) =", ratio)
ok &= alg and ratio != 0 and not any(s.name.startswith(("xi", "b_", "c_", "q_")) for s in ratio.free_symbols)
b_sol_s = sp.cancel(-rest / coef_b)

# (3) radial row -> Newcomb
f = r * F**2 / k02
g = 2 * k**2 * p0p / k02 + (k02 * r**2 - 1) / (k02 * r**2) * r * F**2 + 2 * k**2 / (r * k02**2) * (k * Bz - m * Bt / r) * F
b_expr = sp.solve(sp.expand(binorm), b)[0]
radial = eqs[0].subs(c, c_sol).subs(q, q_sol).doit().subs(b, b_expr).doit()
rs = sym(sp.expand(radial))
x0, x1, x2, x3 = sp.symbols("xi_0 xi_1 xi_2 xi_3")
A2, A1, A0 = [sp.cancel(sp.diff(rs, x)) for x in (x2, x1, x0)]
lin = sp.cancel(rs - A2 * x2 - A1 * x1 - A0 * x0) == 0 and not rs.has(x3)
fs, fps, gs = sym(sp.expand(f)), sym(sp.expand(sp.diff(f, r))), sym(sp.expand(g))
lam = sp.factor(sp.cancel(A2 / fs))
t3a = sp.cancel(A1 - lam * fps) == 0
t3b = sp.cancel(A0 + lam * gs) == 0
print("(3) radial row linear in xi, xi', xi'':", lin, "| A2/f =", lam, "| A1 = (A2/f) f':", t3a, "| A0 = -(A2/f) g:", t3b)
if not t3b:
    print("    g_actual - g_formula =", sp.factor(sp.cancel(-A0 / lam - gs)))
t3 = lin and t3a and t3b
ok &= t3

# (4) g at a zero of F: put Bz = -m Bt/(k r) in g (not in its derivative-free part only: g has no F')
g_s = sym(sp.expand(g))
g_res = sp.cancel(g_s.subs(sp.Symbol("Bz_0"), -m * sp.Symbol("Bt_0") / (k * r)))
p_res = sp.cancel(sym(sp.expand(2 * k**2 * p0p / k02)).subs(sp.Symbol("Bz_0"), -m * sp.Symbol("Bt_0") / (k * r)))
t4 = sp.cancel(g_res - p_res) == 0
print("(4) at F = 0: g = 2 k^2 p0'/k0^2:", t4)
ok &= t4

# (5) k = 0
eq0 = [e.subs(k, 0) for e in eqs]
div0 = div.subs(k, 0)
F0 = m * Bt / r
t5a = zero(eq0[1] * Bt + eq0[2] * Bz + I * F0 * (q + p0p * xi))
b_sol0 = sp.solve(div0, b)[0]
binorm0 = (eq0[1] * Bz - eq0[2] * Bt).subs(b, b_sol0).subs(q, q_sol).doit()
c_sol0 = sp.solve(sp.expand(binorm0), c)
radial0 = eq0[0].subs(b, b_sol0).subs(q, q_sol).doit().subs(c, c_sol0[0]).doit()
f0 = r**3 * F0**2 / m**2
g0 = (m**2 - 1) * r * F0**2 / m**2
t5b = zero(radial0 - (sp.diff(f0 * sp.diff(xi, r), r) - g0 * xi) / r)
print("(5) k = 0: force.B0 = -i F (q + p0' xi):", t5a, "| c determined:", len(c_sol0) == 1,
      "| radial row = (1/r)[(f xi')' - g xi], g/f = (m^2-1)/r^2:", t5b)
ok &= t5a and t5b and len(c_sol0) == 1

print("RESULT:", "all five identities hold" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
