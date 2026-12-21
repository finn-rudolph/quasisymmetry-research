"""First test for the X335 brief: can Landreman's exact mechanism carry an axisymmetric core?

Landreman's iota=2 family (refs/analytic_3d_equilibrium.tex, l. 106-260) is a steady Euler flow
B.grad B = -grad Q with the fixed quadratic Q = (x^2+y^2)/2 + 2 z^2; field lines in magnetic time are
orbits x = Re(a1 e^{i t}), y = Re(a2 e^{i t}), z = Re(g e^{2 i t}).  The axisymmetric seed lies on the
C*-invariant quadric P = a1^2 + a2^2 + 4 i g = 0.

Checks (exact, sympy):
 (1) the seed's orbit amplitudes satisfy P = 0;
 (2) the e^{4 i t} Fourier coefficient of the line Jacobian det(d_u r, d_v r, d_t r) equals
     (i/8) det_C[d_u V, d_v V, E V], V = (a1, a2, g), E = diag(1,1,2), for a generic polynomial family;
     so a divergence-free family needs C-dependence, i.e. its C*-saturation is a complex surface;
 (3) on P = 0 a flow is B_R = 2z/R, B_phi = F/R, B_z = (4z^2+F^2-R^4)/(2R^2) with one unknown
     F = R B_phi; the residuals of B.grad B + grad Q and of div B are exactly
       (I)  B.grad F = 0,      (II)  F_phi + F F_z + 4 z = 0;
 (4) (I) with (II) substituted has first integrals F/R^2 and (F^2+R^4+4z^2)/R^2 along its characteristics;
 (5) writing the general solution as (F^2+R^4+4z^2)/R^2 = G(F/R^2, phi), (II) becomes R^2 G_phi = 4 z G_t,
     so G is constant: only the axisymmetric family F^2 = beta R^2 - R^4 - 4 z^2 survives.
Steps (2)+(identity theorem) put any flow that agrees with the seed on an open set on P = 0; (3)-(5) then
force the axisymmetric family. The argument is written in swarm/X335/BRIEF_NOTES.md.
"""
import sys
import sympy as sp

ok = True


def check(name, expr):
    global ok
    e = sp.simplify(expr)
    res = (e == 0)
    print(f"{'PASS' if res else 'FAIL'}  {name}" + ("" if res else f"   residual: {e}"))
    ok = ok and res


# (1) seed amplitudes: a1 = L + w/L, a2 = -i (L - w/L), g = i w, w = q e^{-i theta}
L, w = sp.symbols('L w')
a1 = L + w / L
a2 = -sp.I * (L - w / L)
g = sp.I * w
check("(1) seed lies on a1^2 + a2^2 + 4 i g = 0", sp.expand(a1**2 + a2**2 + 4 * sp.I * g))

# reproduce Landreman's embedding (a = b = 1) from the amplitudes
u, v, t = sp.symbols('u v t', real=True)
Lr = sp.symbols('Lr', positive=True)
wr = u - sp.I * v  # q e^{-i theta} with u + i v = q e^{i theta}
A1 = Lr + wr / Lr
A2 = -sp.I * (Lr - wr / Lr)
G0 = sp.I * wr
xs = sp.re(sp.expand(A1 * sp.exp(sp.I * t)))
ys = sp.re(sp.expand(A2 * sp.exp(sp.I * t)))
zs = sp.re(sp.expand(G0 * sp.exp(2 * sp.I * t)))
xl = Lr * sp.cos(t) + (u * sp.cos(t) + v * sp.sin(t)) / Lr
yl = Lr * sp.sin(t) + (v * sp.cos(t) - u * sp.sin(t)) / Lr
zl = v * sp.cos(2 * t) - u * sp.sin(2 * t)
check("(1') amplitudes reproduce Landreman (eq. embedding), x", sp.expand_complex(xs - xl))
check("(1') y", sp.expand_complex(ys - yl))
check("(1') z", sp.expand_complex(zs - zl))

# (2) Fourier mode 4 of the line Jacobian for a generic polynomial family V(u, v)
s1, s2 = sp.symbols('s1 s2', real=True)
cs = sp.symbols('c0:18')
def cpoly(k):
    c = cs[6 * k:6 * k + 6]
    re = c[0] + c[1] * s1 + c[2] * s2**2
    im = c[3] + c[4] * s2 + c[5] * s1 * s2
    return re + sp.I * im
V = [cpoly(0), cpoly(1), cpoly(2)]
E = [1, 1, 2]
T = sp.symbols('T')  # T = e^{i t}
# r_k = (V_k T^{E_k} + conj(V_k) T^{-E_k})/2 ; d_t r_k = i E_k (V_k T^{E_k} - conj(V_k) T^{-E_k})/2
def conjc(e):
    return sp.conjugate(e).subs({sp.conjugate(c): c for c in cs})
rows = []
for k in range(3):
    Vk, Vc = V[k], conjc(V[k])
    rows.append([(sp.diff(Vk, s1) * T**E[k] + sp.diff(Vc, s1) * T**(-E[k])) / 2,
                 (sp.diff(Vk, s2) * T**E[k] + sp.diff(Vc, s2) * T**(-E[k])) / 2,
                 sp.I * E[k] * (Vk * T**E[k] - Vc * T**(-E[k])) / 2])
Jac = sp.expand(sp.Matrix(rows).det())
J4 = sp.expand(Jac).coeff(T, 4)
Mc = sp.Matrix([[sp.diff(V[k], s1), sp.diff(V[k], s2), E[k] * V[k]] for k in range(3)])
check("(2) e^{4it} coefficient of the Jacobian = (i/8) det_C[dV, dV, EV]", sp.expand(J4 - sp.I / 8 * Mc.det()))
modes = sorted({sp.degree(m, T) if m.has(T) else 0 for m in sp.Add.make_args(sp.expand(Jac * T**4))})
print("      Fourier modes of the Jacobian (shifted by 4):", modes)

# (3) the flow on the quadric P = 0 in cylindrical coordinates
R = sp.symbols('R', positive=True)
ph, z = sp.symbols('phi z', real=True)
F = sp.Function('F')(R, ph, z)
BR = 2 * z / R
Bp = F / R
Bz = (4 * z**2 + F**2 - R**4) / (2 * R**2)
def Bgrad(f):
    return BR * sp.diff(f, R) + Bp / R * sp.diff(f, ph) + Bz * sp.diff(f, z)
acc_R = Bgrad(BR) - Bp**2 / R
acc_p = Bgrad(Bp) + BR * Bp / R
acc_z = Bgrad(Bz)
Q = R**2 / 2 + 2 * z**2
divB = sp.diff(R * BR, R) / R + sp.diff(Bp, ph) / R + sp.diff(Bz, z)
I_ = Bgrad(F)
II_ = sp.diff(F, ph) + F * sp.diff(F, z) + 4 * z
check("(3) radial force residual vanishes identically", acc_R + sp.diff(Q, R))
check("(3) azimuthal residual = (I)/R", acc_p - I_ / R)
# vertical residual in terms of (I): B.grad B_z + 4z = (F/R^2) B.grad F  (since B_z depends on F)
check("(3) vertical residual = (F/R^2) (I)", acc_z + sp.diff(Q, z) - F / R**2 * I_)
check("(3) div B = (II)/R^2", divB - II_ / R**2)

# (4) characteristic integrals of (I') = R^2 * [(I) with F_phi replaced from (II)]
Rs, zs_, Fs = sp.symbols('R z F')
dR = 4 * zs_ * Rs
dz = 4 * zs_**2 - Fs**2 - Rs**4
dF = 8 * zs_ * Fs
Ip = sp.expand(2 * R**2 * I_.subs(sp.diff(F, ph), -F * sp.diff(F, z) - 4 * z))
target = 4 * z * R * sp.diff(F, R) + (4 * z**2 - F**2 - R**4) * sp.diff(F, z) - 8 * z * F
check("(4) 2R^2 (I) with (II) substituted = I'", Ip - sp.expand(target))
for name, inv in [("F/R^2", Fs / Rs**2), ("(F^2+R^4+4z^2)/R^2", (Fs**2 + Rs**4 + 4 * zs_**2) / Rs**2)]:
    d = sp.diff(inv, Rs) * dR + sp.diff(inv, zs_) * dz + sp.diff(inv, Fs) * dF
    check(f"(4) {name} is constant along the characteristics of I'", d)

# (5) general solution (F^2+R^4+4z^2)/R^2 = G(F/R^2, phi) inserted into (II).
# Implicit differentiation of r = tau^2 R^2 + R^2 + 4 z^2/R^2 - G(tau, phi) = 0 at fixed R,
# with the partials G_t = a, G_phi = b of G kept as symbols.
tau, a, b = sp.symbols('tau G_t G_phi')
r_tau = 2 * tau * R**2 - a
r_z = 8 * z / R**2
r_phi = -b
tau_z = -r_z / r_tau
tau_phi = -r_phi / r_tau
II_sub = R**2 * tau_phi + (tau * R**2) * R**2 * tau_z + 4 * z   # F = tau R^2 at fixed R
num = sp.factor(sp.numer(sp.together(II_sub)))
print("      (II) numerator after substitution:", num, "  over", sp.factor(sp.denom(sp.together(II_sub))))
check("(5) (II) <=> R^2 G_phi = 4 z G_t", sp.expand(num - (R**2 * b - 4 * z * a)))
seed = sp.sqrt(2 * R**2 - R**4 - 4 * z**2)
check("(5') seed F^2 = 2R^2 - R^4 - 4z^2 solves (I)", sp.simplify(Bgrad(F).subs(F, seed).doit()))
check("(5') seed solves (II)", sp.simplify(II_.subs(F, seed).doit()))

if not ok:
    print("SOME CHECK FAILED")
    sys.exit(1)
print("ALL CHECKS PASSED")
