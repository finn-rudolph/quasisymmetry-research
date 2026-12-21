"""Referee checks: E1b Steps 3-5 and 11 of proofs/B4.5_E1b.md (exact, sympy) and the
substitution D3.2 of proofs/B4.5_shear.md (numerical, mpmath).

E1b: M_1 from R.2 on (y,d,u,e,s,h); the 4x4 block F of the rows L_f M_f^i; its determinant
-B0 q(r) q(r N2); q(r) = beta((1+eta) r_d^2 + rho^-2 r_u^2) with J = (1+eta) beta, B0 = -rho^-2;
the kernel vector of Step 11.
"""
import sympy as sp
from mpmath import mp, mpf, quad, sqrt, cos, pi

beta, eta, rho, A, chi, H, s, rd, ru = sp.symbols("beta eta rho A chi H s r_d r_u", real=True)
B0 = -1 / rho**2
J = (1 + eta) * beta
Delta = beta * J - A**2 * chi**2 * B0
# M_1 acting on column vectors (y, d, u, e, s, h)
M1 = sp.Matrix([
    [0, beta, A * chi, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [B0, 0, 0, 0, 0, 0],
    [0, A * chi * B0, J, 0, A * H, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0]])
Mf = M1[:4, :4]
r = sp.Matrix([[0, rd, ru, 0]])
rows = [r * Mf**i for i in range(1, 5)]
F = sp.Matrix.vstack(*rows)
N2 = sp.Matrix([[A * chi * B0, J], [B0 * beta, A * chi * B0]])
rr = sp.Matrix([[rd, ru]])
q = lambda w: sp.Matrix.vstack(w, w * N2).det()
assert sp.simplify((r * Mf**2)[0, 1:3] - rr * N2) == sp.zeros(1, 2)
assert sp.simplify(q(rr) - beta * ((1 + eta) * rd**2 + ru**2 / rho**2)) == 0
assert sp.simplify(N2.det() + B0 * Delta) == 0
detF = sp.factor(F.det())
target = -B0 * q(rr) * q(rr * N2)
print("det F =", detF)
assert sp.simplify(detF - target) == 0 or sp.simplify(detF + target) == 0
print("ok: det F = +-(-B0) q(r) q(r N2), q(r) = beta((1+eta) r_d^2 + r_u^2/rho^2), det N2 = -B0 Delta")
# Step 11: the kernel vector
U = sp.Matrix([0, A**2 * chi * H * s / Delta, -A * beta * H * s / Delta, 0, s, sp.Symbol("hflat")])
assert sp.simplify(M1 * U) == sp.zeros(6, 1)
print("ok: U_flat is in ker M_1 for every s and h")

# D3.2: sqrt(v(1-e^2)) int_0^pi dt/(u sqrt(u+v)) = int_0^pi (1 + u_th/v)^(-1/2) dth
mp.dps = 25
worst = mpf(0)
for e in [mpf(1) / 10, mpf(1) / 2, mpf(9) / 10]:
    for v in [mpf(1) / 100, mpf(1) / 3, mpf(2)]:
        lhs = sqrt(v * (1 - e * e)) * quad(lambda t: 1 / ((1 + e * cos(t)) * sqrt(1 + e * cos(t) + v)), [0, pi])
        rhs = quad(lambda th: (1 + (1 - e * e) / (1 - e * cos(th)) / v) ** mpf(-0.5), [0, pi])
        worst = max(worst, abs(lhs - rhs))
print(f"D3.2 substitution: largest difference {float(worst):.1e}")
assert worst < mpf(10) ** -18
print("ALL OK")
