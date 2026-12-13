"""Reproducible tests of closure.py (float64 part; the mpmath part is in x31_axes.py and precision.py).
Run from the repository root:
    swarm/M178/run.sh swarm/M178/test_closure.py                         (plain runner, this sandbox)
    swarm/sw run M178 -m pytest -q swarm/M178/test_closure.py             (project venv)
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closure import (circuit_motion, closure, gauss_legendre, phi_convention,  # noqa: E402
                     closure_jacobian, rotation_angle_axis, sample_curve, screw_residuals, trig_interp, _skew)

ROOT = Path(__file__).resolve().parents[2]
X31 = json.loads((ROOT / 'swarm/X31/runs/closure_mp.json').read_text())


def x31_data(ex, rel_shift_A=0.0):
    A, nu, I2 = (float(ex[key]) for key in ('A', 'nu', 'I2'))
    A *= 1 + rel_shift_A
    B = math.sqrt(A * A - 1)
    return (lambda s: np.sqrt(A + B * np.cos(2 * nu * s)),
            lambda s: I2 - nu / (A + B * np.cos(2 * nu * s)), nu)


def helix_exact(k, tau, L):
    """Constant data: M = exp(L Omega), dX = V(L) e1 with V = L I + (1 - cos wL)/w^2 Omega + (wL - sin wL)/w^3 Omega^2."""
    w = math.hypot(k, tau)
    O = _skew(np.array(k), np.array(tau))
    M = np.eye(3) + math.sin(w * L) / w * O + (1 - math.cos(w * L)) / w ** 2 * O @ O
    V = L * np.eye(3) + (1 - math.cos(w * L)) / w ** 2 * O + (w * L - math.sin(w * L)) / w ** 3 * O @ O
    return M, V[:, 0]


def planar(n_periods):
    g = lambda th: 1 - (5 / 9) * np.cos(2 * th / 3)          # ds/dtheta, theta = tangent angle
    return closure(lambda th: 1 / g(th), 0.0, 3 * math.pi * n_periods, speed=g)


# ------------------------------------------------------------------------------------------------ integrator
def test_gauss_tableau():
    for s in (2, 4, 6, 8):
        c, b, A = gauss_legendre(s)
        assert abs(b.sum() - 1) < 1e-14 and np.allclose(A.sum(1), c, atol=1e-13)
        for m in range(2 * s):                                # quadrature exact to degree 2s-1
            assert abs(b @ c ** m - 1 / (m + 1)) < 1e-13


def test_order_twelve():
    """Error ratio between N and 2N steps is about 2^12 for s = 6 (helix k = tau = 1, one turn)."""
    L = 2 * math.pi / math.sqrt(2)
    Me, Xe = helix_exact(1.0, 1.0, L)
    errs = [np.linalg.norm(circuit_motion(1.0, 1.0, L, N=N, stages=6)[1] - Xe) for N in (2, 4)]
    assert errs[0] / errs[1] > 2 ** 11, errs


# ------------------------------------------------------------------------------------------------ helices
def test_helices_exact_motion():
    """Displacement vector and rotation against the closed form, for both signs of torsion and several circuits."""
    for k, tau in ((1.0, 1.0), (1.0, -1.0), (2.0, 0.5), (0.3, -2.0), (1.5, 1e-3)):
        w = math.hypot(k, tau)
        for L in (2 * math.pi / w, 0.37 * 2 * math.pi / w, 2.5 * 2 * math.pi / w):
            r = closure(k, tau, L)
            Me, Xe = helix_exact(k, tau, L)
            assert np.linalg.norm(r.dX - Xe) / L < 1e-13, (k, tau, L)
            assert rotation_angle_axis(Me.T @ r.M)[0] < 1e-13


def test_helix_full_turn_drift_direction():
    """After a full turn the frame returns and the curve has moved by 2 pi tau/w^2 along the Darboux axis
    (tau T0 + k B0)/w: the sign of tau decides the direction."""
    for k, tau in ((1.0, 1.0), (1.0, -1.0), (0.4, 2.5), (3.0, -0.2)):
        w = math.hypot(k, tau)
        r = closure(k, tau, 2 * math.pi / w)
        assert r.verdict['frame'] == 'returns' and r.verdict['position'] == 'MISMATCH'
        pred = 2 * math.pi * tau / w ** 2 * np.array([tau, 0, k]) / w
        assert np.linalg.norm(r.dX - pred) < 1e-13 * r.L, (r.dX, pred)
        assert r.repetitions_to_close() is None


def test_helix_pitch_never_closes():
    """Generic circuit of a helix: screw angle w L mod 2 pi, pitch +-tau L/w, resolved: no repetition closes."""
    k, tau = 1.0, 0.7
    w = math.hypot(k, tau)
    for L in (1.3, 4.0, 7.7):
        r = closure(k, tau, L)
        th = (w * L) % (2 * math.pi)
        sgn = 1 if th < math.pi else -1
        assert abs(r.theta - min(th, 2 * math.pi - th)) < 1e-13
        assert np.allclose(r.axis, sgn * np.array([tau, 0, k]) / w, atol=1e-12)
        assert abs(r.screw['pitch'] - sgn * tau * L / w) < 1e-12
        assert r.repetitions_to_close() is None


def test_circle():
    r = closure(2.0, 0.0, math.pi)                            # full circle of radius 1/2
    assert r.verdict['closed']
    r = closure(2.0, 0.0, 1.5 * math.pi)                      # 3/2 turn
    assert r.verdict['frame'] == 'MISMATCH' and abs(r.theta - math.pi) < 1e-13
    assert r.verdict['position'] == 'MISMATCH' and r.repetitions_to_close() == 2


# ------------------------------------------------------------------------------------------------ planar control
def test_planar_control_half_turn():
    """tau = 0, ds/dtheta = 1 - (5/9) cos(2 theta/3), 0 <= theta <= 3 pi: int e^{i theta} ds = 0, frame turns by pi."""
    r = planar(1)
    assert abs(r.L - 3 * math.pi) < 1e-13                    # arclength of the circuit
    assert r.verdict['position'] == 'returns' and r.pos < 1e-14
    assert r.verdict['frame'] == 'MISMATCH' and abs(r.theta - math.pi) < 1e-13
    skew = np.linalg.norm(r.M - r.M.T)
    assert skew < 1e-13                                       # a skew-part-only test would wrongly pass
    assert abs(np.linalg.norm(r.M - np.eye(3)) - 2 * math.sqrt(2)) < 1e-13
    assert np.allclose(np.abs(r.axis), [0, 0, 1], atol=1e-12)   # half-turn about B0
    assert r.repetitions_to_close() == 2
    assert planar(2).verdict['closed']


def test_half_turn_detection():
    for M in (np.diag([1.0, -1, -1]), np.diag([-1.0, 1, -1]), np.diag([-1.0, -1, 1])):
        th, a = rotation_angle_axis(M)
        assert th == math.pi and abs(abs(a).max() - 1) < 1e-15
    # nearly a half-turn about a tilted axis: angle accurate to rounding
    a = np.array([1.0, 2.0, 2.0]) / 3
    for th in (math.pi, math.pi - 1e-9, 1e-9, 1.0):
        O = _skew(np.array(a[2]), np.array(a[0]))
        O[0, 2], O[2, 0] = a[1], -a[1]
        M = np.eye(3) + math.sin(th) * O + (1 - math.cos(th)) * O @ O
        t2, a2 = rotation_angle_axis(M)
        assert abs(t2 - th) < 1e-14 and (th < 1e-6 or np.allclose(a2, a, atol=1e-6 / max(th, 1e-3)))


# ------------------------------------------------------------------------------------------------ X31 axes
def test_x31_one_period_and_circuit():
    """All three certified M23 axes: one period pi/nu is a screw of angle 2 pi/3 and zero pitch (so 3 repetitions
    close); the circuit 3 pi/nu closes in position and Frenet frame."""
    for ex in X31:
        k, tau, nu = x31_data(ex)
        r1 = closure(k, tau, math.pi / nu)
        assert r1.verdict['position'] == 'MISMATCH' and r1.verdict['frame'] == 'MISMATCH'
        assert abs(r1.theta - 2 * math.pi / 3) < 1e-13
        assert abs(r1.screw['pitch']) < 1e-13 * r1.L
        assert r1.repetitions_to_close() == 3
        r3 = closure(k, tau, 3 * math.pi / nu)
        assert r3.verdict['closed'], r3.summary()
        assert r3.pos < 1e-14 and r3.theta < 1e-13
        assert abs(r3.L - float(ex['length'])) < 1e-13 * r3.L
        assert max(r3.err['position']['cross'], r3.err['frame']['cross']) < 1e-13


def test_input_precision_separates_mismatch():
    """Shift A by 1e-9 (relative): the 3-period circuit misses by ~1e-9. Declared input precision 2e-15: a resolved
    MISMATCH (stable over refinement); declared 1e-8 (covers the shift pointwise): 'returns'."""
    ex = X31[1]
    k, tau, nu = x31_data(ex, rel_shift_A=1e-9)
    r = closure(k, tau, 3 * math.pi / nu)
    assert r.verdict['position'] == 'MISMATCH' and r.verdict['frame'] == 'MISMATCH'
    assert 1e-11 < r.pos < 1e-7 and 1e-11 < r.theta < 1e-7
    last = r.levels[-2:]
    assert abs(last[0][1] - last[1][1]) < 1e-3 * r.pos     # resolved: the value itself is stable
    r2 = closure(k, tau, 3 * math.pi / nu, input_rel_err=1e-8)
    assert r2.verdict['closed']


def test_phi_convention():
    """S6 convention phi = 2 pi s/L0: the same motion as arclength; n = 3 periods closes."""
    ex = X31[2]
    k, tau, nu = x31_data(ex)
    L0 = math.pi / nu
    ra = closure(k, tau, L0)
    rp = closure(**phi_convention(lambda p: k(p * L0 / (2 * math.pi)), lambda p: tau(p * L0 / (2 * math.pi)), L0))
    assert abs(rp.L - L0) < 1e-13 and np.linalg.norm(rp.dX - ra.dX) < 1e-13
    assert rotation_angle_axis(rp.M.T @ ra.M)[0] < 1e-13
    assert closure(**phi_convention(lambda p: k(p * L0 / (2 * math.pi)), lambda p: tau(p * L0 / (2 * math.pi)),
                                    L0, n=3)).verdict['closed']


def test_sampled_input():
    """Spectral-search style input: 256 samples per period of k and tau, trigonometric interpolation."""
    ex = X31[0]
    k, tau, nu = x31_data(ex)
    L0 = math.pi / nu
    s = np.arange(256) * L0 / 256
    ki, ti = trig_interp(k(s), L0), trig_interp(tau(s), L0)
    probe = np.linspace(0, L0, 77)
    assert np.max(np.abs(ki(probe) - k(probe))) < 1e-13 and ki.tail < 1e-14
    assert closure(ki, ti, 3 * L0).verdict['closed']
    s = np.arange(24) * L0 / 24                               # under-resolved input: the aliasing shows up
    ki, ti = trig_interp(k(s), L0), trig_interp(tau(s), L0)
    r = closure(ki, ti, 3 * L0)
    assert ki.tail > 1e-6 and r.verdict['position'] == 'MISMATCH'


def test_refinement_tables():
    """Residual at precision: the value falls with N to the rounding floor. Resolved mismatch: stable digits."""
    k, tau, nu = x31_data(X31[1])
    r3 = closure(k, tau, 3 * math.pi / nu, N0=16)
    vals = [row[1] for row in r3.levels]
    assert vals[0] > 1e3 * vals[-1] and vals[-1] < 1e-14
    r1 = closure(k, tau, math.pi / nu, N0=16)
    vals = [row[1] for row in r1.levels]
    assert abs(vals[-1] - vals[-2]) < 1e-14 and vals[-1] > 0.6


# ------------------------------------------------------------------------------------------------ no reflection symmetry
def fourier_curve(planar_modes, height_modes):
    """Closed curve X(phi) = (Re z, Im z, h), z = sum c_m e^{i m phi}, h = Re sum d_m e^{i m phi}; returns a function
    giving X and its first three derivatives, and k, tau (signed Frenet torsion), g = |X'| and the Frenet frame."""
    def derivs(phi):
        phi = np.asarray(phi, dtype=float)
        out = []
        for j in range(4):
            z = sum(c * (1j * m) ** j * np.exp(1j * m * phi) for m, c in planar_modes.items())
            h = sum(d * (1j * m) ** j * np.exp(1j * m * phi) for m, d in height_modes.items())
            out.append(np.stack([z.real, z.imag, np.real(h)], axis=-1))
        return out

    def data(phi):
        X, X1, X2, X3 = derivs(phi)
        cr = np.cross(X1, X2)
        g = np.linalg.norm(X1, axis=-1)
        k = np.linalg.norm(cr, axis=-1) / g ** 3
        tau = np.einsum('...i,...i', cr, X3) / np.einsum('...i,...i', cr, cr)
        T = X1 / g[..., None]
        B = cr / np.linalg.norm(cr, axis=-1)[..., None]
        R = np.stack([T, np.cross(B, T), B], axis=-1)          # columns T, N, B
        return X, R, k, tau, g
    return data


def _curve_case(curve, phi1):
    k = lambda p: curve(p)[2]
    tau = lambda p: curve(p)[3]
    g = lambda p: curve(p)[4]
    return closure(k, tau, phi1, speed=g)


def test_generic_closed_curve_no_symmetry():
    """Generic phases, no reflection or rotation symmetry: closes over 2 pi; on partial circuits the displacement and
    rotation equal the true ones, R0^T (X(phi1) - X(0)) and R0^T R(phi1) (checks the torsion sign and frame order)."""
    curve = fourier_curve({1: 1.0, -2: 0.12 + 0.05j, 2: 0.04 - 0.03j, 4: 0.01 - 0.015j},
                          {1: 0.1 + 0.2j, 3: 0.2 + 0.15j, 5: 0.03j})
    ph = np.linspace(0, 2 * np.pi, 4001)
    _, _, kk, tt, _ = curve(ph)
    # stress case: k dips to 0.017 and tau spikes to -103 there; torsion changes sign
    assert 0.01 < kk.min() < 0.02 and tt.min() < -100 and tt.max() > 3
    assert _curve_case(curve, 2 * np.pi).verdict['closed']
    X0, R0 = curve(0.0)[0], curve(0.0)[1]
    ph = np.linspace(0, 2 * np.pi, 65)                          # sampled curve = true curve in the initial frame
    Xs, Rs = sample_curve(lambda p: curve(p)[2], lambda p: curve(p)[3], 2 * np.pi, lambda p: curve(p)[4], n=64, sub=64)
    Xt, Rt = curve(ph)[0], curve(ph)[1]
    assert np.max(np.abs(Xs - (Xt - X0) @ R0)) < 1e-12 and np.max(np.abs(Rs - np.einsum('ji,njk->nik', R0, Rt))) < 1e-12
    for phi1 in (0.7, 2.0, 4.5):
        r = _curve_case(curve, phi1)
        X1, R1 = curve(phi1)[0], curve(phi1)[1]
        assert np.linalg.norm(r.dX - R0.T @ (X1 - X0)) < 1e-13 * r.L
        assert rotation_angle_axis((R0.T @ R1).T @ r.M)[0] < 1e-13
        assert r.verdict['position'] == 'MISMATCH'


def test_z3_curve_without_reflection_symmetry():
    """Z_3-symmetric closed curve (planar modes m = 1 mod 3, heights m = 0 mod 3) with generic phases: the data have
    period 2 pi/3; one period is a screw of angle 2 pi/3 and zero pitch, three repetitions close."""
    curve = fourier_curve({1: 1.0, -2: 0.12 + 0.05j, 4: 0.01 - 0.015j}, {3: 0.2 + 0.15j, 6: 0.03j})
    r1 = _curve_case(curve, 2 * np.pi / 3)
    assert r1.verdict['frame'] == 'MISMATCH' and abs(r1.theta - 2 * np.pi / 3) < 1e-13
    assert abs(r1.screw['pitch']) < 10 * r1.pitch_error() and r1.repetitions_to_close() == 3
    # the screw axis is the curve's symmetry axis (the z axis), seen from the initial Frenet frame
    X0, R0 = curve(0.0)[0], curve(0.0)[1]
    a, p, qz = r1.axis, r1.screw['point'], R0.T @ (-X0)
    assert np.linalg.norm(np.cross(a, R0.T @ np.array([0.0, 0, 1]))) < 1e-12
    d = qz - p
    assert np.linalg.norm(d - (d @ a) * a) < 1e-12
    assert _curve_case(curve, 2 * np.pi).verdict['closed']


def test_screw_residuals():
    """Two conditions on one period: zero on the three X31 axes (p/q = 1/3) and on the Z_3 curve; of the size of
    the perturbation when A is shifted by 1e-6."""
    for ex in X31:
        k, tau, nu = x31_data(ex)
        assert max(map(abs, screw_residuals(k, tau, math.pi / nu, 1, 3))) < 1e-13
        k, tau, nu = x31_data(ex, rel_shift_A=1e-6)
        res = screw_residuals(k, tau, math.pi / nu, 1, 3)
        assert 1e-9 < max(map(abs, res)) < 1e-4, res
    curve = fourier_curve({1: 1.0, -2: 0.12 + 0.05j, 4: 0.01 - 0.015j}, {3: 0.2 + 0.15j, 6: 0.03j})
    res = screw_residuals(lambda p: curve(p)[2], lambda p: curve(p)[3], 2 * np.pi / 3, 1, 3,
                          speed=lambda p: curve(p)[4], N=1024)
    assert max(map(abs, res)) < 1e-12


def test_jacobian_and_rank_two():
    """closure_jacobian agrees with central differences; at the closed X31 circuit, period-L0 perturbations move the
    six closure conditions only in a 2-dimensional space (rank 2), period-3L0 perturbations in all six."""
    k, tau, nu = x31_data(X31[1])
    L0 = math.pi / nu
    f = lambda s: np.cos(2 * np.pi * 2 * s / (3 * L0) + 0.3)
    J = closure_jacobian(k, tau, L0, [f], [f])
    eps, cols = 1e-6, []
    for which in ('k', 'tau'):
        r = []
        for sg in (1, -1):
            kk = (lambda s: k(s) + sg * eps * f(s)) if which == 'k' else k
            tt = (lambda s: tau(s) + sg * eps * f(s)) if which == 'tau' else tau
            r.append(circuit_motion(kk, tt, L0, N=512)[:2])
        D = (r[0][0] - r[1][0]) / (2 * eps) @ circuit_motion(k, tau, L0, N=512)[0].T
        cols.append(np.concatenate([0.5 * np.array([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]]),
                                    (r[0][1] - r[1][1]) / (2 * eps)]))
    assert np.linalg.norm(J - np.array(cols).T) < 1e-8 * np.linalg.norm(J)
    basis = lambda P: [lambda s: np.ones_like(s)] + [g(m) for m in range(1, 5) for g in (
        lambda m: (lambda s: np.cos(2 * np.pi * m * s / P)), lambda m: (lambda s: np.sin(2 * np.pi * m * s / P)))]
    sv = np.linalg.svd(closure_jacobian(k, tau, 3 * L0, basis(L0), basis(L0)), compute_uv=False)
    assert sv[1] > 1 and sv[2] < 1e-12 * sv[0]
    sv = np.linalg.svd(closure_jacobian(k, tau, 3 * L0, basis(3 * L0), basis(3 * L0)), compute_uv=False)
    assert sv[5] > 1e-2 * sv[0]


def test_non_frenet_input_flagged():
    """k changing sign is not Frenet data (the frame would be a signed-curvature frame): the report says so."""
    r = closure(lambda s: np.cos(s), 0.3, 2 * np.pi)
    assert r.kmin < 0 and 'WARNING' in r.summary()


def test_unconverged_and_oscillating_input():
    """A step cap below what the data need is reported as unconverged, never as a pass; rapidly oscillating data of
    small amplitude raise the starting step count (local extrema) and are resolved."""
    k, tau, nu = x31_data(X31[1])
    r = closure(k, tau, 3 * math.pi / nu, N0=4, Nmax=8)
    assert not r.converged and 'not converged' in r.summary() and not r.verdict['closed']
    assert r.verdict['position'] == r.verdict['frame'] == 'unfinished'
    kf = lambda s: 0.05 + 0.01 * np.cos(400 * s)
    r = closure(kf, 0.02, 2 * np.pi)
    assert r.converged and r.levels[0][0] >= 700
    assert r.err['position']['cross'] < 1e-12 and r.err['frame']['cross'] < 1e-12


if __name__ == '__main__':
    import time
    fails = 0
    for name, f in list(globals().items()):
        if name.startswith('test_') and callable(f):
            t0 = time.time()
            try:
                f()
                print('PASS', name, '%.2fs' % (time.time() - t0), flush=True)
            except Exception as e:                            # noqa: BLE001
                fails += 1
                print('FAIL', name, repr(e)[:2000], flush=True)
    print('FAILED %d' % fails if fails else 'ALL PASSED')
    sys.exit(1 if fails else 0)
