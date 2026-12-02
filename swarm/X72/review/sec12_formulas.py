"""Referee checks (X72): the exact formulas behind Sections 9-13 of swarm/X72/lane/result.md.

Independent of the lane's check_identities.py: everything is derived from the full nonlinear expressions
H = |B|^2, LH = B.grad H, L2H = B.grad LH in cylindrical coordinates with physical components, then expanded.
Run: SW_CORES=8-11 swarm/sw run X72 swarm/X72/review/sec12_formulas.py
"""
import sys
import sympy as sp

R, ph, z, eps, t = sp.symbols('R phi z epsilon t', real=True)
R = sp.Symbol('R', positive=True)
n = sp.Symbol('n', integer=True, nonzero=True)
fails = []


def check(name, expr):
    e = sp.simplify(expr)
    ok = (e == 0)
    print(f"{'OK ' if ok else 'FAIL'} {name}" + ("" if ok else f": residual {e}"), flush=True)
    if not ok:
        fails.append(name)


def grad_phys(f):
    return (sp.diff(f, R), sp.diff(f, ph) / R, sp.diff(f, z))


def Bdot(B, f):
    g = grad_phys(f)
    return sum(B[i] * g[i] for i in range(3))


def jac3(f, g, h):
    """coefficient of dR^dphi^dz in df^dg^dh"""
    M = sp.Matrix([[sp.diff(q, v) for v in (R, ph, z)] for q in (f, g, h)])
    return M.det()


# ---------------------------------------------------------------- 1. linearisation of LH, L2H at B0 = grad phi
u = sp.Function('u')(R, ph, z)
chi = ph + eps * u
B = grad_phys(chi)
H = sum(c**2 for c in B)
LH = Bdot(B, H)
L2H = Bdot(B, LH)
H0 = R**-2
L0 = lambda f: sp.diff(f, ph) / R**2
K = -2 * R**-3 * sp.diff(u, R) + 2 * R**-4 * sp.diff(u, ph, 2)
check("H at eps=0 is R^-2", H.subs(eps, 0) - H0)
check("LH vanishes at eps=0", LH.subs(eps, 0))
check("d/deps LH at 0 = K = -2R^-3 u_R + 2R^-4 u_phiphi", sp.diff(LH, eps).subs(eps, 0) - K)
check("L2H vanishes at eps=0", L2H.subs(eps, 0))
check("d/deps L2H at 0 = L0 K", sp.diff(L2H, eps).subs(eps, 0) - L0(K))

# ---------------------------------------------------------------- 2. the limit forms used in Sec. 9 and (19), (20)
Kf = sp.Function('K')(R, ph, z)
form3 = jac3(H0, Kf, L0(Kf))
check("dH0^dK^d(L0K) = -2R^-5 (K_phi K_phiz - K_z K_phiphi) dR^dphi^dz",
      form3 + 2 * R**-5 * (sp.diff(Kf, ph) * sp.diff(Kf, ph, z) - sp.diff(Kf, z) * sp.diff(Kf, ph, 2)))
# integral over phi: int (K_z K_phiphi - K_phi K_zphi) dphi = -d/dz int K_phi^2 dphi, checked on a Fourier polynomial
a1, a2, b1, b2, c1 = [sp.Function(s)(R, z) for s in ('a1', 'a2', 'b1', 'b2', 'c1')]
Kt = c1 + a1 * sp.cos(ph) + b1 * sp.sin(ph) + a2 * sp.cos(2 * ph) + b2 * sp.sin(2 * ph)
lhs = sp.integrate(sp.expand(sp.diff(Kt, z) * sp.diff(Kt, ph, 2) - sp.diff(Kt, ph) * sp.diff(Kt, z, ph)), (ph, 0, 2 * sp.pi))
T = sp.integrate(sp.expand(sp.diff(Kt, ph)**2), (ph, 0, 2 * sp.pi))
check("int (K_z K_phiphi - K_phi K_zphi) dphi = -T_z (Fourier test polynomial)", lhs + sp.diff(T, z))
# boundary: curve (R(s), z(s)) times the circle; pull back dH0 ^ dK
s = sp.Symbol('s')
Rs, zs = sp.Function('Rc')(s), sp.Function('zc')(s)
Kb = sp.Function('K')(Rs, ph, zs)
H0b = Rs**-2
two = sp.diff(H0b, s) * sp.diff(Kb, ph) - sp.diff(H0b, ph) * sp.diff(Kb, s)
check("d_bdy H0 ^ d_bdy K = -2 R^-3 R_s K_phi ds^dphi", two + 2 * Rs**-3 * sp.diff(Rs, s) * sp.diff(Kb, ph))

# ---------------------------------------------------------------- 3. Fourier modes of the linear condition
a = sp.Function('a')(z)
hn = R**(-n**2) * a * sp.cos(n * ph)
lap = lambda f: sp.diff(f, R, 2) + sp.diff(f, R) / R + sp.diff(f, ph, 2) / R**2 + sp.diff(f, z, 2)
check("R h_R - h_phiphi = 0 for h = R^(-n^2) a(z) cos(n phi)", R * sp.diff(hn, R) - sp.diff(hn, ph, 2))
check("Lap(R^(-n^2) a cos n phi) = R^(-n^2-2) (R^2 a'' + (n^4-n^2) a) cos",
      sp.expand(lap(hn) - R**(-n**2 - 2) * (R**2 * sp.diff(a, z, 2) + (n**4 - n**2) * a) * sp.cos(n * ph)))
for f in (sp.cos(ph) / R, sp.sin(ph) / R, z * sp.cos(ph) / R, z * sp.sin(ph) / R):
    check(f"rigid mode {f}: harmonic and K = 0", sp.Abs(lap(f)) + sp.Abs(sp.simplify(R * sp.diff(f, R) - sp.diff(f, ph, 2))))

# identity (22) on a mode u_n(R, z): 2(n^4-n^2) u_n = (D^2 - 2D + R^2 dz^2 + n^2) g_n with g_n = (D + n^2) u_n,
# using harmonicity (D^2 - n^2 + R^2 dz^2) u_n = 0 to eliminate u_zz. Check on a general u_n: the difference
# must be a multiple of the harmonic operator applied to u_n.
un = sp.Function('w')(R, z)
D = lambda f: R * sp.diff(f, R)
Ln = lambda f: D(D(f)) - n**2 * f + R**2 * sp.diff(f, z, 2)
gn = D(un) + n**2 * un
rhs = D(D(gn)) - 2 * D(gn) + R**2 * sp.diff(gn, z, 2) + n**2 * gn
diff22 = sp.expand(rhs - 2 * (n**4 - n**2) * un)
# claim: diff22 = (D + n^2 - 2) L_n u + (something) ... find it: diff22 - (D + n^2 - 2)(L_n u) should vanish
check("(22): rhs - 2(n^4-n^2)u_n = (D + n^2 - 2) L_n u_n", sp.expand(diff22 - (D(Ln(un)) + (n**2 - 2) * Ln(un))))

# n = 1: v = R u_1, v_R = g_1, v_zz = -d_R g_1 + g_1/R on harmonic u_1
u1 = sp.Function('w')(R, z)
g1 = D(u1) + u1
v = R * u1
check("n=1: v_R = g_1", sp.diff(v, R) - g1)
harm1 = sp.diff(u1, R, 2) + sp.diff(u1, R) / R - u1 / R**2 + sp.diff(u1, z, 2)
uzz = sp.solve(sp.Eq(harm1, 0), sp.diff(u1, z, 2))[0]
check("n=1: v_zz = -d_R g_1 + g_1/R (harmonic)", (sp.diff(v, z, 2) - (-sp.diff(g1, R) + g1 / R)).subs(sp.diff(u1, z, 2), uzz))

# ---------------------------------------------------------------- 4. Sec. 11 helical modes make the interior limit form vanish
w = sp.Function('w')(R)
m, k = sp.symbols('m k', positive=True)
hm = w * sp.cos(m * ph + k * z)
Km = -2 * R**-3 * sp.diff(hm, R) + 2 * R**-4 * sp.diff(hm, ph, 2)
check("Sec 11: K = -2R^-4 (R w' + m^2 w) cos(m phi + k z)", Km + 2 * R**-4 * (R * sp.diff(w, R) + m**2 * w) * sp.cos(m * ph + k * z))
check("Sec 11: dH0^dK^d(L0K) = 0 identically", jac3(H0, Km, L0(Km)))

# ---------------------------------------------------------------- 5. Sec. 13: mean azimuthal field
bphi = sp.Function('bphi')(R, z)
I = R * bphi
# curl of bphi(R,z) e_phi (physical components): (-d_z bphi, 0, (1/R) d_R (R bphi))
j = (-sp.diff(bphi, z), 0, sp.diff(R * bphi, R) / R)
B0 = (0, 1 / R, 0)
cross = (j[1] * B0[2] - j[2] * B0[1], j[2] * B0[0] - j[0] * B0[2], j[0] * B0[1] - j[1] * B0[0])
check("Sec 13: (curl(bphi e_phi) x B0)_R = -R^-2 I_R", cross[0] + R**-2 * sp.diff(I, R))
check("Sec 13: (curl(bphi e_phi) x B0)_z = -R^-2 I_z", cross[2] + R**-2 * sp.diff(I, z))

# Sec. 5 witness and Sec. 10 order count: see sec5_sec10_orders.py (expanded order by order).

print()
if fails:
    print(f"{len(fails)} FAILED: {fails}")
    sys.exit(1)
print("all checks passed")
