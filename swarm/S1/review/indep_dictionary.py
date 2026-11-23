"""Referee of S1: independent re-derivation of S1's dictionary D1-D5, D7 (sympy, exact).

Independent of S1's dictionary_check.py: no formula from M71 Lemma 3 is used as input. The jet is built from scratch:
- chi: the general sigma-odd harmonic cubic (sigma = half-turn about the x-axis l), normal form B(0) = e_y,
  chi_xy(0) = k0 = 1; the 4 free cubic coefficients stay symbolic;
- u: the general degree-2 polynomial field of the parity of B (u_x odd, u_y, u_z even under (y,z) -> -(y,z)),
  u(0) = e_y (axis-type point, a0 = 0), subject to the equations of level <= 3 (guide Def. 4.1, M40 Sec. 0):
  div u = O(|x|^2), [u, B] = O(|x|^2), u.B - 1 = O(|x|^3).
Line quantities from their definitions (M71 notation): h0 = -chi_xz(0) (B0' = b(k e_par - h e_perp), e_perp = e_z),
g0 = W(0)/(2 k0 b^6), W = (grad F x grad G).B, G = B.grad F, F = |B|^2; s0 = b S_u(e_x, e_par x e_x).
Then, all from these definitions:
 (a) the field line through 0 as a power series of r' = B/|B| (Picard), its Frenet frame t, n, b = t x n and torsion;
 (b) psi with grad psi = B x u (curl(B x u) = O(|x|^2) checked), Q(l) = [n b]^T Hess psi(gamma(l)) [n b] along the
     field line to O(l), with n(l), b(l) from the series (no Frenet-Serret formula used);
 (c) the transverse linearisations M_V (V = u, B) in the moving frame, from n'(0), b'(0) of the series;
 (d) sigma := Q_nb / sqrt(det Q) (LS/M23 orientation, see REVIEW.md) and sigma'(0);
 (e) the algebra of D4/D5 and the M23 bridge (T = -h <=> nu = -mu, Riccati at sigma = 0).
Run: taskset -c 12-15 .venv/bin/python swarm/S1/review/indep_dictionary.py
"""
import sympy as sp
import itertools, time

t0 = time.time()
x, y, z, l = sp.symbols('x y z l')
X = (x, y, z)
h = sp.symbols('h')

def mons(deg_max, parity):
    out = []
    for i, j, k in itertools.product(range(deg_max + 1), repeat=3):
        if 0 < i + j + k <= deg_max and (j + k) % 2 == parity:
            out.append(x**i * y**j * z**k)
    return out

def trunc(e, d):
    p = sp.Poly(sp.expand(e), *X)
    return sum((c * x**i * y**j * z**k for (i, j, k), c in p.terms() if i + j + k <= d), sp.Integer(0))

def part(e, d):
    p = sp.Poly(sp.expand(e), *X)
    return [c for (i, j, k), c in p.terms() if i + j + k == d]

# ---- chi: sigma-odd (j+k odd), harmonic cubic, normal form
c = sp.symbols('c0:6')
cub = [x**2*y, x**2*z, y**3, y**2*z, y*z**2, z**3]
chi = y + x*y - h*x*z + sum(ci*m for ci, m in zip(c, cub))
lap = sp.expand(sum(sp.diff(chi, v, 2) for v in X))
sol_h = sp.solve(sp.Poly(lap, *X).coeffs(), [c[2], c[5]], dict=True)[0]
chi = sp.expand(chi.subs(sol_h))
assert sp.expand(sum(sp.diff(chi, v, 2) for v in X)) == 0
B = [sp.diff(chi, v) for v in X]
at0 = {x: 0, y: 0, z: 0}
print('B(0) =', [b.subs(at0) for b in B], ' Hess chi(0) xy, xz =', sp.diff(chi, x, y).subs(at0), sp.diff(chi, x, z).subs(at0))

# ---- u: parity of B, degree <= 2, u(0) = e_y
ux_m = [m for m in mons(2, 1)]
uyz_m = [m for m in mons(2, 0)]
A_ = sp.symbols('ax0:%d' % len(ux_m)); By_ = sp.symbols('by0:%d' % len(uyz_m)); Cz_ = sp.symbols('cz0:%d' % len(uyz_m))
u = [sum(a*m for a, m in zip(A_, ux_m)), 1 + sum(a*m for a, m in zip(By_, uyz_m)), sum(a*m for a, m in zip(Cz_, uyz_m))]
unk = list(A_) + list(By_) + list(Cz_)
divu = sum(sp.diff(u[i], X[i]) for i in range(3))
br = [sum(u[j]*sp.diff(B[i], X[j]) - B[j]*sp.diff(u[i], X[j]) for j in range(3)) for i in range(3)]
uB = sum(u[i]*B[i] for i in range(3)) - 1
eqs = part(divu, 0) + part(divu, 1)
for i in range(3):
    eqs += part(br[i], 0) + part(br[i], 1)
eqs += part(uB, 0) + part(uB, 1) + part(uB, 2)
eqs = [e for e in eqs if e != 0]
# the equations also fix one cubic coefficient of chi (u(0) = e_y, i.e. a0 = 0, means G_y(0) = 0: M71 Lemma 3 proof)
sol_u = sp.solve(eqs, unk + [c[0]], dict=True)
print('level<=3 equations:', len(eqs), ' solutions:', len(sol_u))
sol_u = sol_u[0]
u = [sp.expand(ui.subs(sol_u)) for ui in u]
chi = sp.expand(chi.subs(sol_u)); B = [sp.diff(chi, v) for v in X]
print('fixed by the equations:', {k: v for k, v in sol_u.items() if k == c[0]})
free_u = sorted(set().union(*[ui.free_symbols for ui in u]) - set(X), key=str)
print('free parameters left (chi cubic, h, u):', free_u)

# ---- line quantities from definitions
F = sp.expand(sum(b**2 for b in B))
k0 = (sp.diff(F, x) / (2 * F)).subs(at0)
G = sp.expand(sum(B[i]*sp.diff(F, X[i]) for i in range(3)))
gF = [sp.diff(F, v).subs(at0) for v in X]; gG = [sp.diff(G, v).subs(at0) for v in X]
N0 = sp.Matrix(gF).cross(sp.Matrix(gG))
W0 = sp.simplify(N0.dot(sp.Matrix([b.subs(at0) for b in B])))
g0 = sp.simplify(W0 / (2 * k0))
Ju0 = sp.Matrix(3, 3, lambda i, j: sp.diff(u[i], X[j]).subs(at0))
S0 = (Ju0 + Ju0.T) / 2
e_par = sp.Matrix([0, 1, 0]); ex = sp.Matrix([1, 0, 0])
s0 = sp.simplify((ex.T * S0 * e_par.cross(ex))[0])
print('k0 =', k0, ' g0 =', g0, ' s0 =', s0)
gs, ss = sp.symbols('g s')
# express everything through (h, g, s): solve g0 = g, s0 = s for two of the free parameters
pars = sp.solve([sp.Eq(g0, gs), sp.Eq(s0, ss)], [p for p in free_u if p in g0.free_symbols | s0.free_symbols][:2], dict=True)
print('parametrisation by (g, s):', pars)
rep = pars[0]
def R(e):
    return sp.simplify(sp.expand(e).subs(rep))
chi = sp.expand(chi.subs(rep)); B = [sp.expand(b.subs(rep)) for b in B]; u = [sp.expand(ui.subs(rep)) for ui in u]
Ju0 = Ju0.subs(rep)
print("M71 Lemma 3 (c) check: r = -d_z u_x - (h - g/2) =", sp.simplify(-Ju0[0, 2] - (h - gs/2)),
      ";  t = -d_x u_z - (2s - r) =", sp.simplify(-Ju0[2, 0] - (2*ss - (h - gs/2))))

# ---- (a) field line through 0 by Picard iteration, r(l) to O(l^3)
def Tfield(P):
    sub = {x: P[0], y: P[1], z: P[2]}
    Bp = [sp.series(b.subs(sub), l, 0, 3).removeO() for b in B]
    nrm2 = sp.series(sum(bb**2 for bb in Bp), l, 0, 3).removeO()
    inv = sp.series(1 / sp.sqrt(nrm2), l, 0, 3).removeO()
    return [sp.expand(sp.series(bb*inv, l, 0, 3).removeO()) for bb in Bp]
r = [sp.Integer(0)]*3
for it in range(4):
    T = Tfield(r)
    r = [sp.integrate(Ti, (l, 0, l)) for Ti in T]
r = [sp.expand(sp.series(ri, l, 0, 4).removeO()) for ri in r]
r1 = sp.Matrix([sp.diff(ri, l) for ri in r])
r2 = r1.diff(l); r3 = r2.diff(l)
R1, R2, R3 = [v.subs(l, 0).applyfunc(sp.simplify) for v in (r1, r2, r3)]
kap = sp.simplify(R2.norm())
tau = sp.simplify(R1.cross(R2).dot(R3) / kap**2)
print("(a) gamma'(0) =", list(R1), " gamma''(0) =", list(R2), " curvature =", kap)
print("    torsion =", sp.factor(tau), " ; torsion - (g/2 - h) =", sp.simplify(tau - (gs/2 - h)))
# moving frame along gamma to O(l): t(l), n(l) = t'/|t'|, b = t x n
tl = r1.applyfunc(lambda e: sp.expand(sp.series(e, l, 0, 2).removeO()))
tp = r2.applyfunc(lambda e: sp.expand(sp.series(e, l, 0, 2).removeO()))
kl = sp.series(sp.sqrt(tp.dot(tp)), l, 0, 2).removeO()
nl = tp.applyfunc(lambda e: sp.expand(sp.series(e / kl, l, 0, 2).removeO()))
bl = tl.cross(nl).applyfunc(lambda e: sp.expand(sp.series(e, l, 0, 2).removeO()))
n0, b0, t0v = nl.subs(l, 0), bl.subs(l, 0), tl.subs(l, 0)
dn0, db0 = nl.diff(l).subs(l, 0).applyfunc(sp.simplify), bl.diff(l).subs(l, 0).applyfunc(sp.simplify)
print('    frame at 0: t =', list(t0v), ' n =', list(n0), ' b =', list(b0),
      " ; b.n'(0) - tau =", sp.simplify(b0.dot(dn0) - tau), " ; n.b'(0) + tau =", sp.simplify(n0.dot(db0) + tau))

# ---- (b) psi from grad psi = B x u
V = sp.Matrix(B).cross(sp.Matrix(u)).applyfunc(lambda e: trunc(e, 2))
curlV = [sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x), sp.diff(V[1], x) - sp.diff(V[0], y)]
print('(b) curl(B x u) through degree 1:', [sp.simplify(trunc(cv, 1)) for cv in curlV])
tt = sp.symbols('tt')
psi = sp.expand(sp.integrate(sum(V[i].subs({x: tt*x, y: tt*y, z: tt*z}) * X[i] for i in range(3)), (tt, 0, 1)))
grad_err = [sp.simplify(trunc(sp.diff(psi, X[i]) - V[i], 1)) for i in range(3)]
print('    grad psi - B x u through degree 1:', grad_err)
H = sp.Matrix(3, 3, lambda i, j: sp.diff(psi, X[i], X[j]))
Hl = H.subs({x: r[0], y: r[1], z: r[2]}).applyfunc(lambda e: sp.expand(sp.series(e, l, 0, 2).removeO()))
NB = sp.Matrix.hstack(nl, bl)
Ql = (NB.T * Hl * NB).applyfunc(lambda e: sp.expand(sp.series(e, l, 0, 2).removeO()))
Q0 = Ql.subs(l, 0).applyfunc(sp.simplify)
dQ0 = Ql.diff(l).subs(l, 0).applyfunc(sp.simplify)
v_ = gs - 4*h + 4*ss
print('    H t at 0 (must vanish):', list((H.subs(at0) * t0v).applyfunc(sp.simplify)))
print('    Q(0) =', Q0.tolist(), ' ; Q(0) - diag(-v/2, -g/2) =', (Q0 - sp.diag(-v_/2, -gs/2)).applyfunc(sp.simplify).tolist())
print("    Q'(0) =", dQ0.tolist(), " ; Q'_nb(0) - g s =", sp.simplify(dQ0[0, 1] - gs*ss))

# ---- (c) transverse linearisations in the moving frame
def Mframe(Vf):
    J = sp.Matrix(3, 3, lambda i, j: sp.diff(Vf[i], X[j]).subs(at0))
    E = [n0, b0]
    Mm = sp.Matrix(2, 2, lambda i, j: (E[i].T * J * E[j])[0])
    Mm[0, 1] += b0.dot(dn0)      # xi_n' gets xi_b (b . n')
    Mm[1, 0] += n0.dot(db0)      # xi_b' gets xi_n (n . b')
    return Mm.applyfunc(sp.simplify)
M_u = Mframe(u); M_B = Mframe(B)
Jrot = sp.Matrix([[0, 1], [-1, 0]]); K = sp.Matrix([[0, 1], [1, 0]])
print('(c) M_u =', M_u.tolist(), ' ; M_B =', M_B.tolist())
print('    M_B - (h K + tau J) =', (M_B - (h*K + tau*Jrot)).applyfunc(sp.simplify).tolist())
D = M_u - M_B
print('    D - J Q(0) =', (D - Jrot*Q0).applyfunc(sp.simplify).tolist(), ' ; det D - g v/4 =', sp.simplify(D.det() - gs*v_/4))
print("    transport Q' = -(M^T Q + Q M) for M = M_B:", (dQ0 + M_B.T*Q0 + Q0*M_B).applyfunc(sp.simplify).tolist(),
      " ; for M = M_u:", (dQ0 + M_u.T*Q0 + Q0*M_u).applyfunc(sp.simplify).tolist())

# ---- (d) sigma and sigma'
Amb, mu = sp.symbols('A mu', positive=True)       # elliptic region with g > 0 (the other sign: mirror K55)
detQ = sp.simplify(Q0.det())
print('(d) det Q(0) - g v/4 =', sp.simplify(detQ - gs*v_/4))
on_ell = {gs: 2*mu*Amb, ss: sp.solve(sp.Eq(v_.subs(gs, 2*mu*Amb), 2*mu/Amb), ss)[0]}
sigp = sp.simplify((dQ0[0, 1] / sp.sqrt(detQ)).subs(on_ell))
s_on = sp.simplify(on_ell[ss])
print("    sigma'(0) = Q'_nb/sqrt(det Q) =", sigp, " ; minus 2 A s =", sp.simplify(sigp - 2*Amb*s_on))
print('    A^2 = Q_nn/Q_bb inverse check: (Q_bb/Q_nn) - g/v =', sp.simplify(Q0[1, 1]/Q0[0, 0] - gs/v_))

# ---- (e) algebra: LS/M23 sigma equation at sigma = 0, the M23 bridge, D5
tau_e = sp.simplify(tau.subs(on_ell))
print('(e) on the ellipse chart: s =', s_on, ' tau =', tau_e)
print('    identity mu (1 + A^2) - 2 A tau - 2 A s =', sp.simplify(mu*(1 + Amb**2) - 2*Amb*tau_e - 2*Amb*s_on))
nu = sp.symbols('nu')
# M23 Lemma 1 (i): Hess Phi in (n, b, t) = [[-P, -T, kappa], [-T, P, 0], [kappa, 0, 0]], T = tau + nu A (kappa = 1)
Hchi = sp.Matrix(3, 3, lambda i, j: sp.diff(chi, X[i], X[j]).subs(at0))
Fr = sp.Matrix.hstack(n0, b0, t0v)
HF = (Fr.T * Hchi * Fr).applyfunc(sp.simplify)
print('    Hess chi(0) in (n, b, t):', HF.tolist(), ' -> P =', -HF[0, 0], ', T =', -HF[0, 1])
nu_sol = sp.solve(sp.Eq((tau + nu*Amb).subs(on_ell), -HF[0, 1].subs(on_ell)), nu)
print('    T = tau + nu A  <=>  nu =', nu_sol)
sig_M23 = sp.simplify((-nu*(1 + Amb**2) - 2*tau*Amb).subs(on_ell).subs(nu, nu_sol[0]))
print("    M23 Riccati at sigma = 0: sigma' =", sig_M23, " ; minus 2 A s =", sp.simplify(sig_M23 - 2*Amb*s_on))
h_s0 = sp.solve(sp.Eq(s_on, 0), h)[0]
print('    D5 on s = 0: h =', sp.factor(h_s0), ' tau =', sp.factor(tau_e.subs(h, h_s0)),
      ' tau^2 - h^2 - mu^2 =', sp.simplify(tau_e.subs(h, h_s0)**2 - h_s0**2 - mu**2))
print('    rotation jets (s = 0, tau = 0 <=> g = 2h): g v =', sp.factor((gs*v_).subs({ss: 0, gs: 2*h})))

# ---- (f) the sign symmetry K55 as the mirror z -> -z through the osculating plane at 0
Rz = {x: x, y: y, z: -z}
chi_m = sp.expand(chi.subs(Rz, simultaneous=True))
u_m = [u[0].subs(Rz, simultaneous=True), u[1].subs(Rz, simultaneous=True), -u[2].subs(Rz, simultaneous=True)]
B_m = [sp.diff(chi_m, v) for v in X]
ok_sig = sp.expand(chi_m.subs({y: -y, z: -z}, simultaneous=True) + chi_m) == 0
F_m = sp.expand(sum(b**2 for b in B_m)); G_m = sp.expand(sum(B_m[i]*sp.diff(F_m, X[i]) for i in range(3)))
N_m = sp.Matrix([sp.diff(F_m, v).subs(at0) for v in X]).cross(sp.Matrix([sp.diff(G_m, v).subs(at0) for v in X]))
k_m = (sp.diff(F_m, x)/(2*F_m)).subs(at0)
g_m = sp.simplify(N_m.dot(sp.Matrix([b.subs(at0) for b in B_m])) / (2*k_m))
h_m = -sp.diff(chi_m, x, z).subs(at0)
Ju_m = sp.Matrix(3, 3, lambda i, j: sp.diff(u_m[i], X[j]).subs(at0))
s_m = sp.simplify(-(Ju_m[0, 2] + Ju_m[2, 0])/2)
eq_m = [sp.simplify(trunc(sum(sp.diff(u_m[i], X[i]) for i in range(3)), 1))]
eq_m += [sp.simplify(trunc(sum(u_m[j]*sp.diff(B_m[i], X[j]) - B_m[j]*sp.diff(u_m[i], X[j]) for j in range(3)), 1)) for i in range(3)]
eq_m += [sp.simplify(trunc(sum(u_m[i]*B_m[i] for i in range(3)) - 1, 2))]
print('(f) mirror z -> -z: sigma-odd:', ok_sig, ' B(0) =', [b.subs(at0) for b in B_m], ' k0 =', k_m,
      ' level<=3 equations still hold:', all(e == 0 for e in eq_m))
print('    (h, g, s) -> (', h_m, ',', g_m, ',', s_m, ')  ; sum with (h, g, s):', [sp.simplify(h_m + h), sp.simplify(g_m + gs), sp.simplify(s_m + ss)])
print('    time %.1f s' % (time.time() - t0))
