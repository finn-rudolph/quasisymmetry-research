"""M140 brief writer, first test: the strategy's linear programme on X67's closed axes.

R16 STRATEGY P2 proposes as early test of failure: on X67's closed axes [4f93b5f8] (closed real orbits of M126's
level-<=4 flow X with Xi_4 nonconstant) find multipliers a_i, from a finite-dimensional space, with
    oint sum_i a_i X(Phi_i) ds < 0
on every axis; "if infeasible for a_i up to moderate degree, no identity of this shape exists".

This script checks (1) the prerequisite: the N = 20 axis of X67's referee (reversible multiple shooting, copied from
swarm/X67/review/reversible_closed.py with the same engine) is a closed orbit of X in the frame quotient, with
k = kappa and Xi_4 nonconstant; (2) that the programme is feasible already with ONE degree-1 multiplier on the Xi_4
row: oint z X(Xi_4) ds for the quotient coordinates z = (k, p, c, d, m, n, J), compared with the exact first-order
prediction from X67's accepted linear data (cosine mode v, odd amplitudes B v / sigma, Xi_4 amplitude A_Xi):
    oint z_odd dXi_4 = -t^2 (B v)_z A_Xi pi / sigma + O(t^3),
nonzero for p, c, n (and J), the same sign for every N of the family. Also oint (X Xi_4)^2 ds > 0 (the multiplier
a = -X(Xi_4) works on every closed orbit with Xi_4 nonconstant).

Usage: swarm/sw run M140 swarm/M140/brief/lp_vacuity.py [N] [M]
"""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "X67" / "review"))
from float_engine import field  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
M = int(sys.argv[2]) if len(sys.argv) > 2 else 8
W = 1.5
BASE = dict(hF=-0.75, hFF=-111 / 16, hFFF=0.0, omF=0.0, omG=0.0, lFF=10469 / 5248, lFG=0.0, lGG=-119693 / 11808)
NAMES = ["k", "p", "c", "d", "m", "n", "J"]


def rhs_factory(consts):
    def rhs(s, y):
        x = y[:7]
        f, Xi, ex = field(x, W, consts)
        k = x[0]
        tau = W / k ** 2 - 2 * x[3]
        T, n, b = y[10:13], y[13:16], y[16:19]
        return np.concatenate([f, T, k * n, -k * T + tau * b, -tau * n])
    return rhs


def segment(x, consts, length):
    y0 = np.concatenate([x, np.zeros(3), np.eye(3).ravel()])
    sol = solve_ivp(rhs_factory(consts), (0, length), y0, rtol=1e-12, atol=1e-13, method="DOP853")
    y = sol.y[:, -1]
    R = np.column_stack([y[10:13], y[13:16], y[16:19]])
    return y[:7], R, y[7:10]


def unpack(u):
    d0, m0 = u[0], u[1]
    nodes = [np.array([1, 0, 0, d0, m0, 0, 0])] + [u[2 + 7 * i: 9 + 7 * i] for i in range(M - 1)]
    hFF, lFF, lGG, H = u[-4:]
    return nodes, dict(BASE, hFF=hFF, lFF=lFF, lGG=lGG), H


def residual(u):
    nodes, consts, H = unpack(u)
    h = H / M
    res = []
    F, g = np.eye(3), np.zeros(3)
    xe = None
    for i in range(M):
        xe, R, d = segment(nodes[i], consts, h)
        g = g + F @ d
        F = F @ R
        if i < M - 1:
            res.extend(xe - nodes[i + 1])
    n0, nH = np.array([0, 1.0, 0]), F[:, 1]
    C = g @ np.cross(n0, nH)
    ang = np.arccos(np.clip(-n0 @ nH, -1, 1))
    res.extend([xe[1], xe[2], xe[5], xe[6], C, ang - np.pi / N])
    return np.array(res)


# exact linear data of X67 (closed_flow.txt): cosine mode v, odd amplitudes B v / sigma, Xi_4 amplitude
B = sp.Matrix([[-6, -6, 0, 0, 0], [-sp.Rational(3, 2), 1, 1, 0, 0],
               [-sp.Rational(9, 32), sp.Rational(61, 4), sp.Rational(13, 4), sp.Rational(1, 4), 0],
               [-sp.Rational(37659, 10496), -sp.Rational(1253, 32), -sp.Rational(817, 64), -sp.Rational(21, 64),
                -sp.Rational(3, 16)]])
v = sp.Matrix([sp.Rational(41, 13), -sp.Rational(67, 104), 1, 0, 0])
A_XI = sp.Rational(-110912365, 136448)
Bv_exact = B * v
uE = [float(x) for x in B[:, 1:].solve(B * v)]
Bv = [float(x) for x in Bv_exact]
vf = [float(x) for x in v]
sig = np.sqrt(2)
t = (2 * np.pi / N) / (np.pi / 2 * 589 / 52)
H0 = np.pi / sig
Yh = np.array([1, 0.25, -0.5])


def lin_state(s):
    ust = np.array([0.0] + uE[:2]) - np.array(vf[:3])
    Y = Yh + t * (ust + np.array(vf[:3]) * np.cos(sig * s))
    Z = t * np.array(Bv) * np.sin(sig * s) / sig
    return np.array([Y[0], Z[0], Z[1], Y[1], Y[2], Z[2], Z[3]])


def main():
    print("exact: (B v) on the odd coordinates (p, c, n, J) =", list(Bv_exact), " A_Xi =", A_XI)
    print("exact first-order coefficient of t^2 in oint z dXi_4, z odd: -(Bv)_z A_Xi pi/sigma =",
          [float(-b * A_XI) * np.pi / sig for b in Bv_exact])
    u = [0.25 + t * uE[0], -0.5 + t * uE[1]]
    for i in range(1, M):
        u.extend(lin_state(i * H0 / M))
    u.extend([BASE["hFF"] + t * uE[2], BASE["lFF"] + t * uE[3], BASE["lGG"], H0])
    u = np.array(u)
    print("N =", N, " M =", M, " first-order amplitude t =", t, flush=True)
    r = residual(u)
    for it in range(12):
        nu = len(u)
        Jm = np.zeros((len(r), nu))
        for j in range(nu):
            hh = 1e-7 * max(1, abs(u[j]))
            up = u.copy(); up[j] += hh
            um = u.copy(); um[j] -= hh
            Jm[:, j] = (residual(up) - residual(um)) / (2 * hh)
        du = np.linalg.solve(Jm, -r)
        lam = 1.0
        while True:
            r2 = residual(u + lam * du)
            if np.linalg.norm(r2) < np.linalg.norm(r) or lam < 0.05:
                break
            lam /= 2
        u = u + lam * du
        print(f"it {it}: |res| {np.linalg.norm(r):.3e} -> {np.linalg.norm(r2):.3e}", flush=True)
        r = r2
        if np.linalg.norm(r2) < 1e-11:
            break
    nodes, consts, H = unpack(u)
    print("final residual", np.linalg.norm(residual(u)), " half period H =", H, " constants", consts, flush=True)

    # The flow is unstable (shooting condition number ~5e4), so integrate each half-cell segment from its node and
    # extend by reversibility: even coordinates (k, d, m) and Xi_4 are even about s = 0 and s = H, odd ones (p, c, n,
    # J) are odd. Then for odd z: oint z dXi_4 = -oint Xi_4 z' ds = -2 int_0^H Xi_4 z' ds; for even z it vanishes.
    h = H / M
    per = 64
    S, X, F, Xi = [], [], [], []
    for i in range(M):
        def rhs(s, x):
            return field(x, W, consts)[0]
        sol = solve_ivp(rhs, (0, h), nodes[i], rtol=1e-12, atol=1e-13, method="DOP853", dense_output=True)
        if i < M - 1:
            print("segment %d: end mismatch %.2e" % (i, np.linalg.norm(sol.y[:, -1] - nodes[i + 1])), flush=True)
        else:
            print("last segment: odd coordinates at s = H:", sol.y[[1, 2, 5, 6], -1], flush=True)
        ss = np.linspace(0, h, per, endpoint=False)
        for s_ in ss:
            x = sol.sol(s_)
            f, xi, _ = field(x, W, consts)
            S.append(i * h + s_); X.append(x); F.append(f); Xi.append(xi)
    xH = sol.sol(h)
    S.append(H); X.append(xH); f, xi, _ = field(xH, W, consts); F.append(f); Xi.append(xi)
    S, X, F, Xi = np.array(S), np.array(X).T, np.array(F).T, np.array(Xi)
    n = len(S) - 1                      # uniform grid on [0, H], n intervals
    ds = H / n
    wts = np.full(n + 1, ds); wts[0] = wts[-1] = ds / 2   # trapezoid (spectrally accurate for these even/odd data)
    print("k on the orbit: [%.6f, %.6f]; Xi_4: [%.6f, %.6f]" % (X[0].min(), X[0].max(), Xi.min(), Xi.max()))
    # periodic even extension of Xi_4 to [0, 2H) for X(Xi_4) by spectral differentiation
    Xi_per = np.concatenate([Xi[:-1], Xi[::-1][:-1]])
    om = 2 * np.pi * np.fft.fftfreq(2 * n, d=ds)
    DXi_per = np.real(np.fft.ifft(1j * om * np.fft.fft(Xi_per)))
    DXi = DXi_per[: n + 1]
    Dk = F[0]
    print("oint (X Xi_4)^2 ds = %.6e   oint (X k)^2 ds = %.6e" % (2 * np.sum(wts * DXi ** 2), 2 * np.sum(wts * Dk ** 2)))
    print("degree-1 multipliers a = z on the Xi_4 row: oint z X(Xi_4) ds (odd z; zero for even z by symmetry)")
    for idx in [1, 2, 5, 6]:
        I1 = 2 * np.sum(wts * X[idx] * DXi)
        I2 = -2 * np.sum(wts * Xi * F[idx])
        print("  z = %s: %.6e  (by parts %.6e)" % (NAMES[idx], I1, I2))
    print("first-order prediction t^2 * coefficient, odd z (p, c, n, J):",
          [t ** 2 * float(-b * A_XI) * np.pi / sig for b in Bv_exact])
    print("Hence a = p (or -p) on the Xi_4 row alone makes oint sum a_i X(Phi_i) < 0: the programme is feasible at"
          " degree 1 for the whole small-amplitude family; and a = -X(Xi_4) works on every orbit with Xi_4 nonconstant.")


if __name__ == "__main__":
    main()
