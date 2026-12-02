"""Referee's numerical construction of a closed axis of closed_axes.md (reversible family), with the referee engine.

Multiple shooting on the half cell [0, H] with M segments. Unknowns: d(0), m(0), the states at the M-1 interior
nodes, hFF, lFF, lGG and the half-period H (k(0) = 1, p = c = n = J = 0 at s = 0). Equations: continuity at the
nodes; p, c, n, J vanish at s = H (reversibility then gives a 2H-periodic orbit); the principal-normal lines at
s = 0 and s = H are coplanar (C = 0); the angle between n(0) and -n(H) is pi/N (cell rotation angle 2 pi/N).
Then: the closed curve from kappa, tau extended evenly, integrated over the whole length; closure, embedding,
min |q|, and the variation of Xi4 along the axis."""
import sys
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp
from float_engine import field

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
M = int(sys.argv[2]) if len(sys.argv) > 2 else 8
W = 1.5
BASE = dict(hF=-0.75, hFF=-111 / 16, hFFF=0.0, omF=0.0, omG=0.0, lFF=10469 / 5248, lFG=0.0, lGG=-119693 / 11808)


def rhs_factory(consts):
    def rhs(s, y):
        x = y[:7]
        f, Xi, ex = field(x, W, consts)
        k = x[0]
        tau = W / k ** 2 - 2 * x[3]
        T, n, b = y[10:13], y[13:16], y[16:19]
        return np.concatenate([f, T, k * n, -k * T + tau * b, -tau * n])
    return rhs


def segment(x, consts, length, dense=False):
    y0 = np.concatenate([x, np.zeros(3), np.eye(3).ravel()])
    sol = solve_ivp(rhs_factory(consts), (0, length), y0, rtol=1e-12, atol=1e-13, method="DOP853", dense_output=dense)
    y = sol.y[:, -1]
    R = np.column_stack([y[10:13], y[13:16], y[16:19]])
    return y[:7], R, y[7:10], sol


def unpack(u):
    d0, m0 = u[0], u[1]
    nodes = [np.array([1, 0, 0, d0, m0, 0, 0])] + [u[2 + 7 * i: 9 + 7 * i] for i in range(M - 1)]
    hFF, lFF, lGG, H = u[-4:]
    return nodes, dict(BASE, hFF=hFF, lFF=lFF, lGG=lGG), H


def residual(u, cache=None):
    nodes, consts, H = unpack(u)
    h = H / M
    res = []
    F, g = np.eye(3), np.zeros(3)
    segs = []
    for i in range(M):
        xe, R, d, _ = segment(nodes[i], consts, h)
        segs.append((xe, R, d))
        g = g + F @ d
        F = F @ R
        if i < M - 1:
            res.extend(xe - nodes[i + 1])
    xe = segs[-1][0]
    n0, nH = np.array([0, 1.0, 0]), F[:, 1]
    C = g @ np.cross(n0, nH)
    ang = np.arccos(np.clip(-n0 @ nH, -1, 1))
    res.extend([xe[1], xe[2], xe[5], xe[6], C, ang - np.pi / N])
    return np.array(res)


# initial guess from the exact linear data (check_closed_flow.txt): u = (B|_E)^{-1} B v, v the cosine mode
B = sp.Matrix([[-6, -6, 0, 0, 0], [-sp.Rational(3, 2), 1, 1, 0, 0],
               [-sp.Rational(9, 32), sp.Rational(61, 4), sp.Rational(13, 4), sp.Rational(1, 4), 0],
               [-sp.Rational(37659, 10496), -sp.Rational(1253, 32), -sp.Rational(817, 64), -sp.Rational(21, 64), -sp.Rational(3, 16)]])
v = sp.Matrix([sp.Rational(41, 13), -sp.Rational(67, 104), 1, 0, 0])
uE = [float(x) for x in B[:, 1:].solve(B * v)]
Bv = [float(x) for x in B * v]
vf = [float(x) for x in v]
sig = np.sqrt(2)
t = (2 * np.pi / N) / (np.pi / 2 * 589 / 52)
H0 = np.pi / sig
Yh = np.array([1, 0.25, -0.5])
def lin_state(s):
    # Y = Y0 + t[(u - v) + v cos(sig s)] (even k, d, m), Z = t B v sin(sig s)/sig (odd p, c, n, J)
    ust = np.array([0.0] + uE[:2]) - np.array(vf[:3])
    Y = Yh + t * (ust + np.array(vf[:3]) * np.cos(sig * s))
    Z = t * np.array(Bv) * np.sin(sig * s) / sig
    return np.array([Y[0], Z[0], Z[1], Y[1], Y[2], Z[2], Z[3]])
u = [0.25 + t * uE[0], -0.5 + t * uE[1]]
for i in range(1, M):
    u.extend(lin_state(i * H0 / M))
u.extend([BASE["hFF"] + t * uE[2], BASE["lFF"] + t * uE[3], BASE["lGG"], H0])
u = np.array(u)
print("N =", N, " M =", M, " first-order amplitude t =", t, flush=True)
for it in range(30):
    r = residual(u)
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
    print(f"it {it}: |res| {np.linalg.norm(r):.3e} -> {np.linalg.norm(r2):.3e} (step {lam})  cond(J) {np.linalg.cond(Jm):.2e}", flush=True)
    if np.linalg.norm(r2) < 1e-11:
        break

nodes, consts, H = unpack(u)
print("final residual norm", np.linalg.norm(residual(u)))
print("constants: hFF %.12f lFF %.12f lGG %.12f (helix: %.12f %.12f %.12f); half period H %.12f (helix %.12f)" % (
    consts["hFF"], consts["lFF"], consts["lGG"], BASE["hFF"], BASE["lFF"], BASE["lGG"], H, H0))
ss_all, Y_all = [], []
for i in range(M):
    _, _, _, sol = segment(nodes[i], consts, H / M, dense=True)
    ss = np.linspace(0, H / M, 251)
    ss_all.append(ss + i * H / M); Y_all.append(sol.sol(ss)[:7])
ss = np.concatenate(ss_all); Y = np.concatenate(Y_all, axis=1)
kap = Y[0]; tau = W / Y[0] ** 2 - 2 * Y[3]
q = np.hypot(Y[2], Y[3])
Xi = np.array([field(Y[:, i], W, consts)[1] for i in range(Y.shape[1])])
print("kappa in [%.6f, %.6f], tau in [%.6f, %.6f], min |q| = %.6f" % (kap.min(), kap.max(), tau.min(), tau.max(), q.min()))
print("Xi4 on the cell: min %.10f max %.10f, variation %.3e (t^1 scale %.3e)" % (Xi.min(), Xi.max(), Xi.max() - Xi.min(), t))
print("h_F = %.4f (elliptic), W0 = %.2f" % (consts["hF"], 4 * W))
order = np.argsort(ss); ss, kap, tau = ss[order], kap[order], tau[order]
_, keep = np.unique(ss, return_index=True); ss, kap, tau = ss[keep], kap[keep], tau[keep]
from scipy.interpolate import CubicSpline
kf = CubicSpline(ss, kap); tf = CubicSpline(ss, tau)
def ext(f, s):
    s = np.mod(s, 2 * H)
    return f(s) if s <= H else f(2 * H - s)
def frenet(s, y):
    T, n, b = y[3:6], y[6:9], y[9:12]
    k, tt = ext(kf, s), ext(tf, s)
    return np.concatenate([T, k * n, -k * T + tt * b, -tt * n])
L = 2 * N * H
y0 = np.concatenate([np.zeros(3), np.eye(3).ravel()])
full = solve_ivp(frenet, (0, L), y0, rtol=1e-12, atol=1e-13, method="DOP853", dense_output=True, max_step=H / 50)
yL = full.y[:, -1]
print("closure over N cells: |gamma(L) - gamma(0)| = %.3e, |frame(L) - frame(0)| = %.3e, length L = %.6f" % (
    np.linalg.norm(yL[:3]), np.linalg.norm(yL[3:].reshape(3, 3) - np.eye(3)), L))
sgrid = np.linspace(0, L, 60 * N, endpoint=False)
pts = full.sol(sgrid)[:3].T
from scipy.spatial.distance import cdist
Dm = cdist(pts, pts)
sep = np.abs(sgrid[:, None] - sgrid[None, :]); sep = np.minimum(sep, L - sep)
print("embedding: min distance between points >= 1.0 apart in arclength: %.4f; mean radius %.4f" % (
    Dm[sep >= 1.0].min(), np.linalg.norm(pts - pts.mean(0), axis=1).mean()))
