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
                     rotation_angle_axis, trig_interp, _skew)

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
