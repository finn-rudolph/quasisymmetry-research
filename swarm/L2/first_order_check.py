"""L2: symbolic check of the first order of the (W) closed-line tower at a regular axis (C1 NOTES item 10).

Frame along the axis (per th): t' = s(k1 n1 + k2 n2), n1' = s(-k1 t + w n2), n2' = s(-k2 t - w n1), s = sigma = |r0'|.
X = r0 + r X1, X1 = A cos z + B sin z, A = At t + a1 n1 + a2 n2, B = Bt t + b1 n1 + b2 n2.
Checks: (a)_1 E^(1) = 2 s t.X1_th; (b)_1 g_thz^(1) = s t.X1_z; (c)_1 Jac^(1) = X1.(s t x X1_z);
and Phi_2 = A.B' - A'.B for the solution A = (c/s) t + (c/|v|) e_v + q beta e_perp, B = beta e_perp.
"""
import sympy as sp

th, z = sp.symbols('theta zeta', real=True)
f = lambda n: sp.Function(n)(th)
s, k1, k2, w = f('sigma'), f('k1'), f('k2'), f('w')
At, a1, a2, Bt, b1, b2 = [f(n) for n in ('At', 'a1', 'a2', 'Bt', 'b1', 'b2')]
# vectors as component triples in the frame (t, n1, n2); derivative rule for frame components
def d(v):
    vt, v1, v2 = v
    return (sp.diff(vt, th) - s * (k1 * v1 + k2 * v2),
            sp.diff(v1, th) + s * k1 * vt - s * w * v2,
            sp.diff(v2, th) + s * k2 * vt + s * w * v1)
dot = lambda u, v: sum(ui * vi for ui, vi in zip(u, v))
A, B = (At, a1, a2), (Bt, b1, b2)
dA, dB = d(A), d(B)
# (a)_1: t.X1_th = 0 for both harmonics
ta, tb = sp.simplify(dA[0]), sp.simplify(dB[0])
print('(a)_1  t.A\' =', ta, ';  t.B\' =', tb)
# with (b)_1: s At = c_a, s Bt = c_b
ca, cb = sp.symbols('c_a c_b')
sub = {At: ca / s, Bt: cb / s}
print('(a)_1 with s At = c_a:  kappa.A_perp =', sp.simplify(sp.solve(sp.Eq(ta.subs(sub).doit(), 0), k1 * a1 + k2 * a2 if False else k1)[0] * a1 + k2 * a2) if False else
      sp.simplify((ta.subs(sub).doit()) / s), ' (= 0  <=>  k1 a1 + k2 a2 = -c_a s\'/s^3)')
chk = sp.simplify(ta.subs(sub).doit() / s + (k1 * a1 + k2 * a2) + ca * sp.diff(s, th) / s**3)
print('   identity check (should be 0):', chk)
# Phi_2 for the solution in a frame adapted to e_v = n1 (k2 = 0, k1 = kappa_v, w = tau_v)
c, j1 = sp.symbols('c j1', positive=True)
v, q, K = f('v'), f('q'), sp.Symbol('K')
beta = -j1 * v / (c * s)
subs2 = {k2: 0}
A2 = (c / s, c / v, q * beta)
B2 = (0, 0, beta)
dA2 = [e.subs(subs2) for e in d(A2)]; dB2 = [e.subs(subs2) for e in d(B2)]
Phi2 = sp.simplify(dot(A2, dB2) - dot(dA2, B2))
print('Phi_2 = A.B\' - A\'.B =', sp.simplify(Phi2 - (2 * j1 * w - beta**2 * sp.diff(q, th))), ' (difference to 2 j1 tau_v - beta^2 q\')')
# Jacobian: Jac^(1) = X1.(s t x X1_z) = -s t.(A x B)
AxB_t = A2[1] * B2[2] - A2[2] * B2[1]
print('Jac^(1) = -s t.(A x B) =', sp.simplify(-s * AxB_t))
# (a)_1 for the solution: t.A' with kappa_v = k1 = -s' v / s^3
ta2 = sp.simplify(dA2[0].subs(k1, -sp.diff(s, th) * v / s**3))
print("(a)_1 for the solution: t.A' =", ta2, ", t.B' =", sp.simplify(dB2[0]))
