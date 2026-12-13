"""Spatial closure test for a curve with prescribed curvature k>0 and signed Frenet torsion tau_f (lane M178).

Conventions
-----------
* Parameter t in [t0, t0+T] with speed g(t) = ds/dt > 0 (default g = 1: t is arclength s and T = L). The circuit's
  arclength is L = int g dt and is always reported. The S6 convention phi = 2 pi s/L0 for one data period L0 is
  g = L0/(2 pi); a circuit of n periods is T = 2 pi n (`phi_convention`). Curvature and torsion are functions of t.
* Frame R = [T N B_f] (columns, world coordinates), B_f = T x N, R(t0) = I, X(t0) = 0:
      X' = g T,  T' = g k N,  N' = g(-k T + tau B_f),  B_f' = -g tau N,
  i.e. R' = g R Omega with Omega = [omega]_x, omega = (tau, 0, k) the Darboux vector in the body frame.
  World coordinates are the components along T(t0), N(t0), B_f(t0).
* Circuit motion g = (M, dX) = (R(t0+T), X(t0+T)). The curve continues as x -> M x + dX: X(t+T) = M X(t) + dX and
  R(t+T) = M R(t) when the data are T-periodic. Returns: dX = 0 (position) and M = I (frame).
* Repetitions. For T-periodic data the n-fold circuit has motion g^n. With rotation angle theta of M in [0, pi], unit
  axis a and pitch h = a.dX: g^n = id iff n theta in 2 pi Z and h = 0 (theta != 0), or dX = 0 (theta = 0). theta and h
  are conjugacy invariants (independent of t0). A closed curve whose data have least period T has length n L.

Integrator. The rigid motion G = [[R, X], [0, 1]] obeys the linear ODE G' = G Xi, Xi = g [[Omega, e1], [0, 0]].
Each of N steps is solved from the identity by s-stage Gauss-Legendre collocation (order 2s; the stage equations are
linear and solved exactly; R R^T = I is a quadratic invariant and is preserved up to rounding). The N step motions
are composed by pairwise tree reduction (measured on helices, runs/projection_probe.txt: true errors ~ u sqrt(N),
orthogonality defect of the product ~ N u; projecting steps onto SO(3) does not help). The number of steps is doubled
until two successive results agree; the table of levels is returned. An independent adaptive DOP853 integration of
the 12-dimensional Frenet system is the cross-check. `closure_mp` repeats the Gauss integration in mpmath at any
precision (inputs must then accept mpf arguments).

Errors (each return separately, both dimensionless):
  position  |dX|/L,       frame  theta = rotation angle of M (radians; ||M - I||_F = 2 sqrt 2 sin(theta/2)).
  err_int   difference of the two finest levels (an overestimate of the finer level's error: order 2s), at least
            the rounding floor 8 u sqrt(N) and the orthogonality defect ||M M^T - I||_F;
  err_cross difference from DOP853 (rtol 1e-13);
  err_input rigorous bound for pointwise input errors |dk|,|dtau| <= rel |.| + abs, |dg| <= rel g:
            frame  <= 2 rel Theta + sqrt2 abs L,   position/L <= rel + that,   Theta = int sqrt(k^2+tau^2) ds
            (bi-invariance of the angle metric on SO(3): d(R1, R2)(L) <= int |omega1 - omega2| ds; |dT| <= d).
            Set input_rel_err to the data's true pointwise accuracy (default 2e-15: a few ulps). The circuit length
            is an input too: an error dT adds up to g|omega| dT (frame) and g dT (position) at the end point.
  budget = err_int + err_cross + err_input. Verdict per return: 'returns' if value <= 10 budget, 'MISMATCH' if
  value >= 100 budget, else 'undecided' (refine the input or use closure_mp); 'unfinished' for both if step doubling
  reached Nmax before two levels agreed (raise Nmax). 'returns' means "closed to within 10
  budget", never exact closure: runs/gray_zone.txt shows a true miss of 8e-14 (X31 with A shifted by 1e-13) reported
  'returns' in float64 and resolved as MISMATCH by closure_mp at 40 digits. In float64 the budget is conservative
  (X31, 3 periods: budget ~1.5e-13, while the float64 values differ from closure_mp's 40-digit ones by ~2e-15): a near
  miss below ~1e-12 needs closure_mp to be resolved.

API
---
  closure(k, tau, T, speed=1, input_rel_err=..)  ClosureReport: dX, M, theta, axis, errors, verdicts, screw, levels,
                                                 summary(), repetitions_to_close(), pitch_error()
  closure_mp(k, tau, T, speed, dps, N, stages)   the same motion in mpmath at two step counts (precision tracking)
  screw_residuals(k, tau, T, p, q)               (pitch/L, theta - 2 pi p/q): two conditions on ONE period for a q-fold
                                                 closed curve (q >= 2); they imply the six conditions on q periods
  closure_jacobian(k, tau, T, basis_k, basis_tau) exact first variation (dphi, dX) of the circuit motion
  sample_curve(k, tau, T, speed, n)              positions and frames on a grid (embedding checks, plots)
  phi_convention(kphi, tauphi, L0, n), trig_interp(samples, period)   input helpers

Usage
-----
    from closure import closure
    rep = closure(lambda s: 1.0 + 0*s, lambda s: 1.0 + 0*s, 2*np.pi/np.sqrt(2))   # one turn of a helix
    print(rep.summary())       # position MISMATCH (|dX| = pi along the Darboux axis), frame returns
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

U = np.finfo(float).eps / 2          # unit roundoff of float64


# ----------------------------------------------------------------------------------------------- Gauss tableaux
def gauss_legendre(s: int):
    """Nodes c, weights b and collocation matrix A of the s-stage Gauss-Legendre method on [0, 1] (float64)."""
    x, w = np.polynomial.legendre.leggauss(s)
    c, b = (x + 1) / 2, w / 2
    V = np.vander(c, s, increasing=True)                     # V[i, m] = c_i^m
    Lag = np.linalg.inv(V)                                   # Lagrange basis coefficients: l_j(u) = sum_m Lag[m, j] u^m
    m = np.arange(s)
    Pint = c[:, None] ** (m + 1) / (m + 1)                   # int_0^{c_i} u^m du
    return c, b, Pint @ Lag


def gauss_legendre_mp(s: int, mp):
    """The same tableau in mpmath at the current precision."""
    xs, ws = [], []
    for x0 in np.polynomial.legendre.leggauss(s)[0]:
        x = mp.findroot(lambda z: mp.legendre(s, z), mp.mpf(float(x0)))
        dP = s * (x * mp.legendre(s, x) - mp.legendre(s - 1, x)) / (x * x - 1)
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dP * dP))
    c = [(x + 1) / 2 for x in xs]
    b = [w / 2 for w in ws]
    V = mp.matrix(s, s)
    for i in range(s):
        for j in range(s):
            V[i, j] = c[i] ** j
    Lag = mp.inverse(V)
    A = [[mp.fsum(c[i] ** (m + 1) / (m + 1) * Lag[m, j] for m in range(s)) for j in range(s)] for i in range(s)]
    return c, b, A


# ----------------------------------------------------------------------------------------------- helpers
def _eval(fun, t):
    """Evaluate a vectorised callable, a scalar callable or a constant on the array t."""
    if not callable(fun):
        return np.full(t.shape, float(fun))
    try:
        v = np.asarray(fun(t), dtype=float)
        return np.broadcast_to(v, t.shape).astype(float)
    except Exception:
        return np.vectorize(lambda z: float(fun(z)), otypes=[float])(t)


def _skew(k, tau):
    """Omega = [omega]_x for omega = (tau, 0, k), batched."""
    O = np.zeros(k.shape + (3, 3))
    O[..., 0, 1], O[..., 1, 0] = -k, k
    O[..., 1, 2], O[..., 2, 1] = -tau, tau
    return O


def phi_convention(kphi, tauphi, L0, n=1):
    """Arguments for `closure` when k, tau are given as functions of phi = 2 pi s/L0 (one data period L0) and the
    circuit is n periods: returns dict(k=..., tau=..., T=2 pi n, speed=L0/(2 pi)). The arclength is n L0."""
    return dict(k=kphi, tau=tauphi, T=2 * math.pi * n, speed=L0 / (2 * math.pi))


def trig_interp(samples, period):
    """Vectorised trigonometric interpolant of real samples f(j period/n), j = 0..n-1 (spectral search output).
    The aliasing error is the caller's input error; the returned function has attribute `tail` = largest modulus
    among the top 10% of Fourier modes relative to the largest mode."""
    f = np.asarray(samples, dtype=float)
    n = len(f)
    F = np.fft.rfft(f) / n
    if n % 2 == 0:
        F[-1] /= 2                                            # Nyquist mode split symmetrically
    modes = np.arange(len(F))

    def fun(t):
        t = np.asarray(t, dtype=float)
        ph = 2 * np.pi * np.multiply.outer(t, modes[1:]) / period
        return F[0].real + 2 * (np.cos(ph) @ F.real[1:] - np.sin(ph) @ F.imag[1:])
    top = max(1, len(F) // 10)
    fun.tail = float(np.max(np.abs(F[-top:])) / max(np.max(np.abs(F)), 1e-300))
    return fun


# ----------------------------------------------------------------------------------------------- rotation analysis
def rotation_angle_axis(M):
    """Angle theta in [0, pi] and unit axis a of a rotation matrix (a = None if theta < 1e-12). Accurate for every
    theta including a half-turn (where the skew part vanishes)."""
    M = np.asarray(M, dtype=float)
    v = 0.5 * np.array([M[2, 1] - M[1, 2], M[0, 2] - M[2, 0], M[1, 0] - M[0, 1]])   # sin(theta) a
    c = 0.5 * (np.trace(M) - 1)
    sn = np.linalg.norm(v)
    theta = math.atan2(sn, c)
    if theta < 1e-12:
        return theta, None
    if theta < math.pi / 2:
        return theta, v / sn
    S = 0.5 * (M + M.T) - c * np.eye(3)                      # (1 - cos theta) a a^T
    j = int(np.argmax(np.diag(S)))
    a = S[:, j] / math.sqrt(S[j, j] * (1 - c))
    a /= np.linalg.norm(a)
    if a @ v < 0:
        a = -a
    return theta, a


def screw(M, dX):
    """Screw invariants of the rigid motion x -> M x + dX: angle, axis, pitch h = a.dX (translation along the axis per
    application), perpendicular displacement and a point of the screw axis."""
    theta, a = rotation_angle_axis(M)
    if a is None:
        return dict(theta=theta, axis=None, pitch=float(np.linalg.norm(dX)), perp=0.0, point=None)
    h = float(a @ dX)
    dperp = dX - h * a
    p = np.linalg.lstsq(np.eye(3) - M, dperp, rcond=None)[0]
    p -= (p @ a) * a
    return dict(theta=theta, axis=a, pitch=h, perp=float(np.linalg.norm(dperp)), point=p)


# ----------------------------------------------------------------------------------------------- float64 Gauss
def step_motions(k, tau, speed, t0, T, N, s):
    """Rigid motions (P_n, q_n) of the N steps of [t0, t0+T], each from the identity, in the body frame of the step's
    start; also returns Theta = int g |omega| dt and L = int g dt by the same Gauss quadrature."""
    c, b, A = gauss_legendre(s)
    h = T / N
    tt = t0 + h * (np.arange(N)[:, None] + c[None, :])     # (N, s)
    K, Tau, G = _eval(k, tt), _eval(tau, tt), _eval(speed, tt)
    W = G[..., None, None] * _skew(K, Tau)                   # (N, s, 3, 3): g Omega at the nodes
    # Stage values P_i (3x3): P_i - h sum_j A_ij P_j W_j = I. Row form: [P_1..P_s] Mb = [I..I],
    # Mb[block j, block i] = delta_ij I - h A_ij W_j.
    Mb = np.zeros((N, 3 * s, 3 * s))
    for i in range(s):
        for j in range(s):
            blk = -h * A[i, j] * W[:, j]
            if i == j:
                blk = blk + np.eye(3)
            Mb[:, 3 * j:3 * j + 3, 3 * i:3 * i + 3] = blk
    E = np.tile(np.eye(3), (1, s))                           # (3, 3s)
    YT = np.linalg.solve(np.swapaxes(Mb, 1, 2), np.broadcast_to(E.T, (N, 3 * s, 3)))
    Pst = np.swapaxes(YT, 1, 2).reshape(N, 3, s, 3).transpose(0, 2, 1, 3)   # (N, s, 3, 3)
    P = np.eye(3) + h * np.einsum('i,nijk,nikl->njl', b, Pst, W)
    q = h * np.einsum('i,ni,nij->nj', b, G, Pst[..., :, 0])
    Theta = h * float(np.sum(b * G * np.hypot(K, Tau)))
    L = h * float(np.sum(b * G))
    return P, q, Theta, L


def compose(P, q):
    """g_0 g_1 ... g_{N-1} with (R, X)(P, q) = (R P, X + R q), by pairwise tree reduction."""
    P, q = np.array(P), np.array(q)
    while len(P) > 1:
        if len(P) % 2:
            P = np.concatenate([P, np.eye(3)[None]])
            q = np.concatenate([q, np.zeros((1, 3))])
        Pa, Pb, qa, qb = P[0::2], P[1::2], q[0::2], q[1::2]
        q = qa + np.einsum('nij,nj->ni', Pa, qb)
        P = Pa @ Pb
    return P[0], q[0]


def circuit_motion(k, tau, T, speed=1.0, t0=0.0, N=256, stages=6):
    """(M, dX, Theta, L) by N Gauss steps."""
    P, q, Theta, L = step_motions(k, tau, speed, t0, T, N, stages)
    M, dX = compose(P, q)
    return M, dX, Theta, L


def _gauss_motion(k, tau, speed, starts, lengths, s):
    """One Gauss step of length lengths[n] from starts[n], from the identity, for each n (vectorised): (P, q)."""
    c, b, A = gauss_legendre(s)
    starts, h = np.asarray(starts, float), np.asarray(lengths, float)
    tt = starts[:, None] + h[:, None] * c[None, :]
    K, Tau, G = _eval(k, tt), _eval(tau, tt), _eval(speed, tt)
    W = G[..., None, None] * _skew(K, Tau)
    N = len(starts)
    Mb = np.zeros((N, 3 * s, 3 * s))
    for i in range(s):
        for j in range(s):
            blk = -h[:, None, None] * A[i, j] * W[:, j]
            if i == j:
                blk = blk + np.eye(3)
            Mb[:, 3 * j:3 * j + 3, 3 * i:3 * i + 3] = blk
    E = np.tile(np.eye(3), (1, s))
    YT = np.linalg.solve(np.swapaxes(Mb, 1, 2), np.broadcast_to(E.T, (N, 3 * s, 3)))
    Pst = np.swapaxes(YT, 1, 2).reshape(N, 3, s, 3).transpose(0, 2, 1, 3)
    P = np.eye(3) + h[:, None, None] * np.einsum('i,nijk,nikl->njl', b, Pst, W)
    q = h[:, None] * np.einsum('i,ni,nij->nj', b, G, Pst[..., :, 0])
    return P, q


def closure_jacobian(k, tau, T, basis_k=(), basis_tau=(), speed=1.0, t0=0.0, N=512, stages=6):
    """Exact first variation of the circuit motion under k -> k + sum_j c_j f_j, tau -> tau + sum_j d_j h_j
    (f_j in basis_k, h_j in basis_tau: vectorised callables of t). With omega = (tau, 0, k) in the body frame:
        M -> (I + [dphi]_x) M,  dphi = int g R domega dt = int (dtau T + dk B) ds,
        dX = int (dtau T + dk B) x (X(L) - X(s)) ds
    (a curvature change at s turns the rest of the curve about the binormal line through X(s), a torsion change about
    the tangent line). Returns J of shape (6, len(basis_k) + len(basis_tau)): rows dphi (3, world frame) then dX (3).
    Quadrature: s Gauss nodes in each of N cells, frames at the nodes from the cell start by one Gauss step."""
    c, b, _ = gauss_legendre(stages)
    h = T / N
    P, q = _gauss_motion(k, tau, speed, t0 + h * np.arange(N), np.full(N, h), stages)
    Rs, Xs = np.empty((N + 1, 3, 3)), np.empty((N + 1, 3))
    Rs[0], Xs[0] = np.eye(3), 0.0
    for n in range(N):                                        # sequential composition: frames at cell starts
        Xs[n + 1] = Xs[n] + Rs[n] @ q[n]
        Rs[n + 1] = Rs[n] @ P[n]
    starts = np.repeat(t0 + h * np.arange(N), stages)
    Pn, qn = _gauss_motion(k, tau, speed, starts, np.tile(h * c, N), stages)
    Rn = np.einsum('nij,njk->nik', np.repeat(Rs[:-1], stages, axis=0), Pn)          # frames at the nodes
    Xn = np.repeat(Xs[:-1], stages, axis=0) + np.einsum('nij,nj->ni', np.repeat(Rs[:-1], stages, axis=0), qn)
    tn = starts + np.tile(h * c, N)
    w = np.tile(h * b, N) * _eval(speed, tn)                  # ds weights
    arm = Xs[-1][None, :] - Xn
    cols = []
    for f in basis_k:
        v = _eval(f, tn)[:, None] * Rn[:, :, 2]               # dk B
        cols.append(np.concatenate([w @ v, w @ np.cross(v, arm)]))
    for f in basis_tau:
        v = _eval(f, tn)[:, None] * Rn[:, :, 0]               # dtau T
        cols.append(np.concatenate([w @ v, w @ np.cross(v, arm)]))
    return np.array(cols).T


def sample_curve(k, tau, T, speed=1.0, t0=0.0, n=512, sub=4, stages=6):
    """Positions X and frames R = [T N B] at t0 + j T/n, j = 0..n (sequential composition of n*sub Gauss steps), in the
    module's coordinates. For embedding checks and plots; closure itself is decided by closure()."""
    P, q, _, _ = step_motions(k, tau, speed, t0, T, n * sub, stages)
    R, X = np.eye(3), np.zeros(3)
    Rs, Xs = [R], [X]
    for j in range(n * sub):
        X = X + R @ q[j]
        R = R @ P[j]
        if (j + 1) % sub == 0:
            Rs.append(R)
            Xs.append(X)
    return np.array(Xs), np.array(Rs)


def circuit_motion_dop853(k, tau, T, speed=1.0, t0=0.0, rtol=1e-13, atol=1e-15):
    """Independent check: adaptive DOP853 on X' = g R e1, R' = g R Omega (scalar evaluations)."""
    from scipy.integrate import solve_ivp

    def f(fun, t):
        return float(fun(t)) if callable(fun) else float(fun)

    def rhs(t, y):
        R = y[3:].reshape(3, 3)
        g = f(speed, t)
        W = g * _skew(np.array(f(k, t)), np.array(f(tau, t)))
        return np.concatenate((g * R[:, 0], (R @ W).ravel()))

    y0 = np.concatenate((np.zeros(3), np.eye(3).ravel()))
    sol = solve_ivp(rhs, (t0, t0 + T), y0, method='DOP853', rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError('DOP853 failed: ' + sol.message)
    y = sol.y[:, -1]
    return y[3:].reshape(3, 3), y[:3]


# ----------------------------------------------------------------------------------------------- report
def _verdict(value, budget):
    if value <= 10 * budget:
        return 'returns'
    if value >= 100 * budget:
        return 'MISMATCH'
    return 'undecided'


@dataclass
class ClosureReport:
    T: float
    L: float
    Theta: float                     # int sqrt(k^2 + tau^2) ds (total Darboux turning)
    M: np.ndarray                    # relative rotation R(t0)^T R(t0+T) = R(t0+T)
    dX: np.ndarray                   # displacement in the initial Frenet frame (T0, N0, B0)
    theta: float                     # rotation angle of M in [0, pi]
    axis: np.ndarray | None
    pos: float                       # |dX| / L
    err: dict                        # {'position': {...}, 'frame': {...}}
    verdict: dict                    # {'position': ..., 'frame': ..., 'closed': bool}
    screw: dict
    levels: list = field(default_factory=list)   # refinement table: (N, |dX|/L, theta, diff_pos, diff_rot)
    orthogonality: float = 0.0       # ||M M^T - I||_F
    kmin: float = float('nan')       # min of k and of the speed on 4096 sample points: the Frenet frame needs k > 0
    gmin: float = float('nan')
    converged: bool = True           # False: step doubling hit Nmax before two levels agreed (unfinished; see err_int)
    method: str = ''

    def pitch_error(self):
        """Error of the pitch a.dX: displacement error plus the axis error (~ e_theta/sin theta) tilting dX."""
        etheta = self.err['frame']['budget']
        th = self.screw['theta']
        if self.screw['axis'] is None:                       # pure translation: the pitch is |dX|
            return self.err['position']['budget'] * self.L
        da = etheta / max(math.sin(th), 1 - math.cos(th), 1e-300)
        return self.err['position']['budget'] * self.L + da * float(np.linalg.norm(self.dX))

    def repetitions_to_close(self, nmax=64):
        """Smallest n <= nmax with g^n = id within the error budget, or None. Valid when the data are T-periodic."""
        sc, e = self.screw, self.err
        etheta = e['frame']['budget']
        epos = e['position']['budget'] * self.L
        if sc['axis'] is None:
            return 1 if np.linalg.norm(self.dX) <= 10 * epos else None
        if abs(sc['pitch']) > 10 * self.pitch_error():
            return None                                       # resolved drift along the screw axis: never closes
        for n in range(1, nmax + 1):
            r = (n * sc['theta'] / (2 * math.pi))
            if abs(r - round(r)) * 2 * math.pi <= 10 * n * etheta:
                return n
        return None

    def summary(self):
        e, v = self.err, self.verdict
        lines = [
            f'circuit: T = {self.T:.15g} (parameter), L = {self.L:.15g} (arclength), Theta = {self.Theta:.6g}, '
            f'{self.method}',
            f'position: dX = [{self.dX[0]: .15e}, {self.dX[1]: .15e}, {self.dX[2]: .15e}] (along T0, N0, B0)',
            f'          |dX|/L = {self.pos:.6e}   err_int {e["position"]["int"]:.1e}  err_cross '
            f'{e["position"]["cross"]:.1e}  err_input {e["position"]["input"]:.1e}  -> {v["position"]}',
            f'frame:    theta = {self.theta:.15f} rad = {self.theta / math.pi:.15f} pi, ||M-I||_F = '
            f'{np.linalg.norm(self.M - np.eye(3)):.6e}',
            f'          axis = {None if self.axis is None else np.array2string(self.axis, precision=12)}',
            f'          err_int {e["frame"]["int"]:.1e}  err_cross {e["frame"]["cross"]:.1e}  err_input '
            f'{e["frame"]["input"]:.1e}  -> {v["frame"]}',
            f'screw:    pitch = {self.screw["pitch"]:.6e} +- {self.pitch_error():.1e}, perpendicular '
            f'{self.screw["perp"]:.6e}; '
            f'repetitions to close (if T-periodic): {self.repetitions_to_close()}',
            f'closed: {v["closed"]}   (orthogonality defect {self.orthogonality:.1e}; min k {self.kmin:.3g}, '
            f'min speed {self.gmin:.3g})' + ('   WARNING: k <= 0 or speed <= 0 somewhere: not Frenet data'
                                              if not (self.kmin > 0 and self.gmin > 0) else '')
            + ('' if self.converged else '   WARNING: not converged at Nmax (unfinished; raise Nmax)'),
            'refinement (N, |dX|/L, theta, change pos, change theta):',
        ]
        for row in self.levels:
            lines.append('   %7d  %.16e  %.16e  %.1e  %.1e' % tuple(row))
        return '\n'.join(lines)


def closure(k, tau, T, speed=1.0, *, t0=0.0, stages=6, N0=None, tol=1e-14, Nmax=2 ** 15, input_rel_err=2e-15,
            input_abs_err=0.0, crosscheck=True):
    """Closure test of one circuit t in [t0, t0+T]. k, tau, speed: vectorised callables of t, scalar callables or
    constants. Returns a ClosureReport (see the module docstring for conventions and error definitions)."""
    ts = t0 + T * (np.arange(4096) + 0.5) / 4096
    Ks, Ts, Gs = _eval(k, ts), _eval(tau, ts), _eval(speed, ts)
    if N0 is None:
        rate = float(np.max(Gs * np.hypot(Ks, Ts)))
        wiggles = max(int(np.sum(np.diff(np.sign(np.diff(f))) != 0)) for f in (Ks, Ts, Gs))   # local extrema
        N0 = max(8, int(math.ceil(T * rate / 0.5)), wiggles)
    levels, prev, N, converged = [], None, N0, False
    while True:
        M, dX, Theta, L = circuit_motion(k, tau, T, speed, t0, N, stages)
        pos, (theta, _) = np.linalg.norm(dX) / L, rotation_angle_axis(M)
        if prev is None:
            dpos = drot = float('nan')
        else:
            dpos = np.linalg.norm(dX - prev[1]) / L
            drot = rotation_angle_axis(prev[0].T @ M)[0]
        levels.append([N, pos, theta, dpos, drot])
        floor = 8 * U * math.sqrt(N)
        if prev is not None:
            small = max(dpos, drot) <= max(tol, floor)
            stalled = len(levels) >= 3 and max(dpos, drot) > 0.25 * max(levels[-2][3], levels[-2][4]) \
                and max(dpos, drot) < 1e-9
            converged = small or stalled
            if converged or 2 * N > Nmax:
                break
        prev = (M, dX)
        N *= 2
    orth = float(np.linalg.norm(M @ M.T - np.eye(3)))        # accumulated rounding, seen directly
    e_int_pos, e_int_rot = max(dpos, floor, orth), max(drot, floor, orth)
    if crosscheck:
        Md, dXd = circuit_motion_dop853(k, tau, T, speed, t0)
        e_cr_pos = np.linalg.norm(dXd - dX) / L
        e_cr_rot = rotation_angle_axis(Md.T @ M)[0]
    else:
        e_cr_pos = e_cr_rot = 0.0
    e_in_rot = 2 * input_rel_err * Theta + math.sqrt(2) * input_abs_err * L
    e_in_pos = input_rel_err + e_in_rot
    err = {'position': dict(int=e_int_pos, cross=e_cr_pos, input=e_in_pos),
           'frame': dict(int=e_int_rot, cross=e_cr_rot, input=e_in_rot)}
    for d in err.values():
        d['budget'] = d['int'] + d['cross'] + d['input']
    theta, axis = rotation_angle_axis(M)
    vp, vf = _verdict(pos, err['position']['budget']), _verdict(theta, err['frame']['budget'])
    if not converged:                                         # stopped by Nmax: unfinished, not a result
        vp = vf = 'unfinished'
    verdict = dict(position=vp, frame=vf, closed=(vp == 'returns' and vf == 'returns'))
    kmin, gmin = float(np.min(Ks)), float(np.min(Gs))
    return ClosureReport(T=T, L=L, Theta=Theta, M=M, dX=dX, theta=theta, axis=axis, pos=pos, err=err, kmin=kmin,
                         gmin=gmin, converged=converged,
                         verdict=verdict, screw=screw(M, dX), levels=levels,
                         orthogonality=orth,
                         method=f'Gauss-Legendre s={stages} (order {2 * stages}), tree composition'
                                + (', DOP853 cross-check' if crosscheck else ''))


def screw_residuals(k, tau, T, p, q, speed=1.0, *, t0=0.0, N=256, stages=6):
    """Two smooth residuals for searches over T-periodic data aiming at a closed curve of q repetitions (q >= 2):
    (pitch/L, theta - theta_pq), theta_pq = 2 pi p/q folded into [0, pi]. Both vanish iff g^q = id with g of order
    exactly q/gcd(p,q) (for theta_pq != 0). Codimension 2 instead of the 6 conditions R(qT) = I, X(qT) = 0, which they
    imply. For q = 1 use closure() (all six conditions). No refinement here: check a hit with closure()."""
    if q < 2:
        raise ValueError('q >= 2; for one period use closure()')
    M, dX, _, L = circuit_motion(k, tau, T, speed, t0, N, stages)
    sc = screw(M, dX)
    tpq = 2 * math.pi * ((p / q) % 1.0)
    tpq = min(tpq, 2 * math.pi - tpq)
    return sc['pitch'] / L, sc['theta'] - tpq


# ----------------------------------------------------------------------------------------------- mpmath backend
def circuit_motion_mp(k, tau, T, speed=1, t0=0, N=64, stages=12, mp=None):
    """(M, dX, L) as mpmath matrices by N Gauss steps at the current mp precision. k, tau, speed take mpf."""
    if mp is None:
        import mpmath as mp
    c, b, A = gauss_legendre_mp(stages, mp)
    s = stages
    for name, v in (('T', T), ('t0', t0), ('speed', speed)):
        if isinstance(v, float) and v != int(v):
            import warnings
            warnings.warn(f'closure_mp: {name} is a float; its 53-bit rounding caps the accuracy of the result. '
                          'Pass a string, an int or an mpf computed at the working precision.', stacklevel=3)
    T, t0 = mp.mpf(T), mp.mpf(t0)
    h = T / N
    I3 = mp.eye(3)
    R, X, L = mp.eye(3), mp.matrix(3, 1), mp.mpf(0)

    def val(fun, t):
        return mp.mpf(fun(t)) if callable(fun) else mp.mpf(fun)

    for n in range(N):
        Ws, Gs = [], []
        for i in range(s):
            t = t0 + h * (n + c[i])
            g, kk, tt = val(speed, t), val(k, t), val(tau, t)
            W = mp.matrix([[0, -kk, 0], [kk, 0, -tt], [0, tt, 0]]) * g
            Ws.append(W)
            Gs.append(g)
        Mb = mp.matrix(3 * s, 3 * s)
        for i in range(s):
            for j in range(s):
                for r in range(3):
                    for cc in range(3):
                        Mb[3 * j + r, 3 * i + cc] = (1 if (i == j and r == cc) else 0) - h * A[i][j] * Ws[j][r, cc]
        MbT = Mb.T
        Pst = [mp.matrix(3, 3) for _ in range(s)]
        for row in range(3):
            rhs = mp.matrix(3 * s, 1)
            for i in range(s):
                rhs[3 * i + row] = 1
            y = mp.lu_solve(MbT, rhs)                        # row `row` of every stage value
            for i in range(s):
                for cc in range(3):
                    Pst[i][row, cc] = y[3 * i + cc]
        P = I3 + h * sum((b[i] * (Pst[i] * Ws[i]) for i in range(s)), mp.matrix(3, 3))
        q = h * sum((b[i] * Gs[i] * Pst[i][:, 0] for i in range(s)), mp.matrix(3, 1))
        X = X + R * q
        R = R * P
        L += h * mp.fsum(b[i] * Gs[i] for i in range(s))
    return R, X, L


def closure_mp(k, tau, T, speed=1, *, t0=0, dps=40, N=64, stages=12):
    """Precision-tracking check: the circuit motion at N and 2N steps in mpmath at dps digits. Returns a dict with
    |dX|/L, theta, their changes between the two levels, and the orthogonality defect (all as mpf).
    PITFALL: T and every constant inside k, tau, speed must carry the working precision. An expression such as
    3*mpmath.pi/nu evaluated at the caller's default 15 digits makes the circuit length wrong by ~1e-16 and the
    residual stalls there although the integration converges (seen in M178's first X31 run)."""
    import mpmath
    out = {}
    with mpmath.workdps(dps):
        mp = mpmath.mp
        res = [circuit_motion_mp(k, tau, T, speed, t0, n, stages, mp) for n in (N, 2 * N)]
        (M1, X1, _), (M2, X2, L) = res

        def angle(Mx):
            v = [(Mx[2, 1] - Mx[1, 2]) / 2, (Mx[0, 2] - Mx[2, 0]) / 2, (Mx[1, 0] - Mx[0, 1]) / 2]
            return mp.atan2(mp.sqrt(mp.fsum(z * z for z in v)), (Mx[0, 0] + Mx[1, 1] + Mx[2, 2] - 1) / 2)

        out = dict(dps=dps, N=2 * N, stages=stages, L=L, dX=[X2[i] for i in range(3)], pos=mp.norm(X2) / L,
                   theta=angle(M2), change_pos=mp.norm(X2 - X1) / L, change_theta=angle(M1.T * M2),
                   orthogonality=mp.mnorm(M2 * M2.T - mp.eye(3), 'F'), M=M2)
        # budget: level change (overestimates the finer level's error) + rounding at the working precision
        floor = mp.mpf(10) ** (-dps + 3)
        for key, ch in (('position', 'change_pos'), ('frame', 'change_theta')):
            val, bud = out['pos' if key == 'position' else 'theta'], out[ch] + floor + out['orthogonality']
            out['verdict_' + key] = _verdict(val, bud)
    return out
