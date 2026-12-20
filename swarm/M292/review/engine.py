"""Referee engine for M292 (independent of the lane's lib.py / p3.py / edge.py).

Frenet side: the brief's curve family itself, in arclength l,
    k(l) = sqrt(A + sqrt(A^2-1) cos(2 w l)),  tau(l) = alpha - w/K(l),  extremum at l = 0.
Frenet-Serret for F = [T N L] (columns) and position g:  F' = F Om,  g' = T.
One cell l in [0, pi/w]:  F(l + P) = R F(l),  g(l + P) = R g(l) + t,  R = F(P), t = g(P)  (F(0) = I, g(0) = 0).
R is the rotation of the cell's screw motion (= product of the two half-turns), angle phiR = 2*theta mod 2pi,
theta = angle between the two principal normal lines.  pitch = |t . e| (length units).

Painleve side (my own code, from the stated vector field only):
    p = cosh(rho/2)/w, q = sinh(rho/2)/w, r = alpha/w;  P = log p, Q = log q;
    P_s = 1 - r,  Q_s = 1 + r,  r_s = p^2 - q^2;  Jacobi field  J_ss = -2 (p^2 + q^2) J  (e^{2s} cosh U = 2(p^2+q^2)).
"""
import numpy as np
from scipy.integrate import solve_ivp


def frenet_cell(A, w, alpha, ncell=1, rtol=1e-13, atol=1e-15):
    B = np.sqrt(A*A - 1)

    def rhs(l, y):
        F = y[:9].reshape(3, 3)
        K = A + B*np.cos(2*w*l)
        k = np.sqrt(K); tau = alpha - w/K
        Om = np.array([[0, -k, 0], [k, 0, -tau], [0, tau, 0]])
        return np.concatenate([(F @ Om).ravel(), F[:, 0]])
    y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3)])
    sol = solve_ivp(rhs, (0, ncell*np.pi/w), y0, method='DOP853', rtol=rtol, atol=atol)
    y = sol.y[:, -1]
    return y[:9].reshape(3, 3), y[9:]


def screw(R, t):
    """angle phiR in [0, pi], unit axis e, signed pitch t.e for that e."""
    c = (np.trace(R) - 1)/2
    phiR = np.arccos(np.clip(c, -1, 1))
    v = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    if np.linalg.norm(v) > 1e-6:
        e = v/np.linalg.norm(v)
    else:   # near a half turn: axis = eigenvector of eigenvalue 1
        wv, V = np.linalg.eig(R)
        e = np.real(V[:, np.argmin(abs(wv - 1))]); e /= np.linalg.norm(e)
    return phiR, e, float(t @ e)


def theta_fold_frenet(A, w, alpha, **kw):
    """folded meeting angle in [0, pi/2] and |pitch| (length units), from the Frenet engine."""
    R, t = frenet_cell(A, w, alpha, **kw)
    phiR, e, z = screw(R, t)
    # |cos Theta| = sqrt((tr R + 1)/4)
    ct = np.sqrt(max(0.0, (np.trace(R) + 1)/4))
    return float(np.arccos(min(1.0, ct))), abs(z), R, t


def pqr(A, w, alpha):
    rho = np.arccosh(A)
    return np.cosh(rho/2)/w, np.sinh(rho/2)/w, alpha/w


def to_Awalpha(p, q, r):
    """inverse of pqr for p > q > 0."""
    w = 1/np.sqrt(p*p - q*q)
    rho = 2*np.arctanh(q/p)
    return np.cosh(rho), w, r*w


def _flow(s, y):
    P, Q, r = y[0], y[1], y[2]
    return [1 - r, 1 + r, np.exp(2*P) - np.exp(2*Q)]


def exponent(p, q, r, eps=1e-34, rtol=1e-13):
    """backward limit r0 of r along the orbit (Theorem 3), with the leading tail correction."""
    P0, Q0 = np.log(p), np.log(q)
    s0 = np.log(2*np.sqrt(p*q))
    ev = lambda s, y: max(y[0], y[1]) - 0.5*np.log(eps)
    ev.terminal = True
    sol = solve_ivp(_flow, (s0, s0 - 5000), [P0, Q0, r], method='DOP853', rtol=rtol, atol=1e-14, events=ev)
    P, Q, rr = sol.y[:, -1]
    tail = np.exp(2*P)/(2*(1 - rr)) - np.exp(2*Q)/(2*(1 + rr))
    return rr - tail, sol.t[-1], sol.y[:, -1]


def jacobi(p, q, r, s_end=None, dense=False, rtol=1e-13):
    """J along the orbit through (p,q,r): start at the backward end with J=1, J_s=0, integrate forward to
    s_end (default: the point itself).  Returns J, J_s at s_end, the forward-reintegrated (P,Q,r) there."""
    r0, s_low, ylow = exponent(p, q, r)
    s0 = np.log(2*np.sqrt(p*q))
    if s_end is None:
        s_end = s0

    def rhs(s, y):
        P, Q, rr, J, Js = y
        p2, q2 = np.exp(2*P), np.exp(2*Q)
        return [1 - rr, 1 + rr, p2 - q2, Js, -2*(p2 + q2)*J]
    sol = solve_ivp(rhs, (s_low, s_end), list(ylow) + [1.0, 0.0], method='DOP853', rtol=rtol, atol=1e-14,
                    dense_output=dense)
    return sol, r0


def orbit_from_data(r0, c0, s_start=-60.0):
    """initial state on the orbit with exponent r0 and constant c0 (U = c0 - 2 r0 s + o(1)) at s_start."""
    U = c0 - 2*r0*s_start
    x = np.exp(s_start)
    P = np.log(x/2) + U/2
    Q = np.log(x/2) - U/2
    rr = r0 + np.exp(2*P)/(2*(1 - r0)) - np.exp(2*Q)/(2*(1 + r0))
    return [P, Q, rr]


def exponent_edge(p, q, r, eps=1e-40, rtol=1e-13, smax=1e6):
    """r0 with the exact tail of M292 Lemma 3'' (my implementation): integrate backward until one of p^2, q^2 is
    below eps; then the orbit is a kink of the face q = 0 (or p = 0) and 1 - r0 = kappa_p = sqrt((1-r)^2 + p^2)
    (or 1 + r0 = kappa_q = sqrt((1+r)^2 + q^2)), with error at most int q^2 (or int p^2) beyond that point."""
    s0 = np.log(2*np.sqrt(p*q))
    ev = lambda s, y: min(y[0], y[1]) - 0.5*np.log(eps)
    ev.terminal = True
    sol = solve_ivp(_flow, (s0, s0 - smax), [np.log(p), np.log(q), r], method='DOP853', rtol=rtol, atol=1e-14,
                    events=ev)
    P, Q, rr = sol.y[:, -1]
    if Q < P:      # q negligible: face q = 0
        kap = np.sqrt((1 - rr)**2 + np.exp(2*P)); r0 = 1 - kap
    else:
        kap = np.sqrt((1 + rr)**2 + np.exp(2*Q)); r0 = kap - 1
    return r0, kap, sol.t[-1], sol.status
