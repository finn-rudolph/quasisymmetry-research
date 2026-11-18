"""Tests of qslib.acceptance on known closed-form fields (JAX, float64, small samples; about 20 s).

These are also the templates for testing a candidate: a Cartesian closed form (helical, Solov'ev, Landreman) and a
candidate given through a coordinate map with B = dX/dq_k (Landreman's family in field-aligned coordinates).
Run with MALLOC_ARENA_MAX=2 under a 3 GiB memory limit (qslib/README.md)."""
import os
import subprocess
import sys

import numpy as np
import pytest

from qslib import acceptance as A
import qs_test_fields as F

ROUND_OFF = 1e-11


def run(fam, labels, n=12):
    diag = A.make_diag(fam["B"], fam["psi"])
    return A.evaluate(diag, [fam["surface"](lab, n) for lab in labels], fam["dpdpsi"])


def test_helical_field_is_quasisymmetric_with_a_screw_symmetry():
    fam = F.helical(k=0.6)
    r = run(fam, (0.02, 0.1, 0.25))
    assert r["equilibrium"] and r["quasisymmetric"] and r["b_varies"]
    for row in r["per_surface"]:
        assert row["div"] < ROUND_OFF and row["force"] < ROUND_OFF
        assert row["two_term"] < ROUND_OFF and row["triple"] < ROUND_OFF and row["current"] < ROUND_OFF
        assert row["Bvar"] > 0.01
    k = r["killing"]
    assert k["defect"] < ROUND_OFF and k["second"] > 0.05          # exactly one symmetry
    assert not r["no_symmetry"] and not r["accepted"]              # exact and quasisymmetric, but symmetric
    assert abs(abs(k["axis"][2]) - 1) < 1e-9                       # screw motion about the z axis ...
    assert np.allclose(k["axis_point"][:2], 0, atol=1e-8)
    assert abs(k["pitch"] - 1 / 0.6) < 1e-8                        # ... advancing 1/k per radian


def test_solovev_field_has_a_rotation_symmetry():
    r = run(F.solovev(), (0.005, 0.02))
    assert r["equilibrium"] and r["quasisymmetric"] and r["b_varies"] and not r["no_symmetry"] and not r["accepted"]
    k = r["killing"]
    assert k["defect"] < ROUND_OFF and k["second"] > 0.05
    assert abs(abs(k["axis"][2]) - 1) < 1e-9 and abs(k["pitch"]) < 1e-8          # rotation about the z axis
    assert np.allclose(k["axis_point"][:2], 0, atol=1e-8)


def test_landreman_family_is_exact_but_neither_symmetric_nor_quasisymmetric():
    r = run(F.landreman1(0.1), (0.002, 0.02))
    assert r["equilibrium"] and r["b_varies"]
    for row in r["per_surface"]:
        assert row["div"] < ROUND_OFF and row["force"] < ROUND_OFF       # an exact equilibrium ...
        assert row["two_term"] > 0.05 and row["triple"] > 0.005          # ... that is not quasisymmetric
    assert not r["quasisymmetric"] and not r["accepted"]
    assert r["no_symmetry"] and r["killing"]["defect"] > 0.03            # and has no Euclidean symmetry
    # the axisymmetric member eps = 0 of the same family: symmetric and (therefore) quasisymmetric
    r0 = run(F.landreman1(0.0), (0.002, 0.02))
    assert r0["equilibrium"] and r0["quasisymmetric"] and not r0["no_symmetry"]
    assert r0["killing"]["defect"] < ROUND_OFF and abs(r0["killing"]["pitch"]) < 1e-8


def test_coordinate_map_candidate_agrees_with_the_cartesian_form():
    fam = F.landreman1(0.3)
    q = np.concatenate([fam["coordinates"](0.004, 6), fam["coordinates"](0.03, 6)])
    dm = A.make_diag_map(fam["X"], lambda q: q[0], k=2)(q)             # B = dX/dzeta, psi = q[0]
    dc = A.make_diag(fam["B"], fam["psi"])(dm["x"])
    assert np.allclose(dm["psi"], q[:, 0]) and np.all(np.abs(dm["detJ"]) > 1e-3)
    for key in ("x", "B", "dB", "J", "div", "JxB", "gpsi", "modB", "Bgpsi", "JdotB", "BgB", "BxpsigB", "triple",
                "triple_scale", "JgB"):
        assert np.allclose(dm[key], dc[key], rtol=1e-9, atol=1e-10), key
    assert A.force_residual(dm, fam["dpdpsi"]) < ROUND_OFF
    # the whole evaluation through the map
    r = A.evaluate(A.make_diag_map(fam["X"], lambda q: q[0], k=2),
                   [fam["coordinates"](0.004, 8), fam["coordinates"](0.03, 8)], fam["dpdpsi"])
    assert r["equilibrium"] and not r["quasisymmetric"] and r["no_symmetry"] and not r["accepted"]
    assert all(row["psi_spread"] < 1e-15 for row in r["per_surface"])


def test_coordinate_map_with_explicit_field():
    """B given as a function of the coordinates (here cylindrical coordinates and the Solov'ev field)."""
    import jax.numpy as jnp
    fam = F.solovev()
    X = lambda q: jnp.array([q[0] * jnp.cos(q[1]), q[0] * jnp.sin(q[1]), q[2]])
    pts = fam["surface"](0.01, 6)
    q = np.stack([np.hypot(pts[:, 0], pts[:, 1]), np.arctan2(pts[:, 1], pts[:, 0]), pts[:, 2]], axis=1)
    dm = A.make_diag_map(X, lambda q: fam["psi"](X(q)), Bfun=lambda q: fam["B"](X(q)))(q)
    dc = A.make_diag(fam["B"], fam["psi"])(pts)
    for key in ("x", "B", "dB", "J", "div", "JxB", "gpsi", "BgB", "BxpsigB", "triple"):
        assert np.allclose(dm[key], dc[key], rtol=1e-9, atol=1e-10), key
    assert np.allclose(dm["detJ"], q[:, 0])


# ------------------------------------------------------------------ numpy only: Killing defect on synthetic samples

def sample(field, n=40, seed=0, shift=(0.3, -0.2, 0.5)):
    """Random points in a box and the tuple (B, dB, grad psi) of an analytic field given by a function of x."""
    x = np.random.default_rng(seed).uniform(-1, 1, (n, 3)) + np.asarray(shift)
    B, dB, g = zip(*(field(p) for p in x))
    return dict(x=x, B=np.array(B), dB=np.array(dB), gpsi=np.array(g))


def rotation_field(p):
    """B = (w0 x x) (1 + r^2) + c w0, psi = r^2, r the distance from the axis through 0 along w0: invariant under
    the rotations about that axis and under the translations along it (two symmetries)."""
    w0 = np.array([0.0, 0.0, 1.0])
    r2 = p[0]**2 + p[1]**2
    t = np.cross(w0, p)
    B = t * (1 + r2) + 0.7 * w0
    dB = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], dtype=float) * (1 + r2) + np.outer(t, [2 * p[0], 2 * p[1], 0])
    return B, dB, np.array([2 * p[0], 2 * p[1], 0.0])


def screw_field(p, k=0.8):
    """A field invariant under the screw motion with pitch 1/k about the z axis only: components in the rotating
    frame depend on r^2 and on the helical angle through C = r^2 cos(2 (theta - k z)); psi = C."""
    X, Y, Z = p
    c, s = np.cos(2 * k * Z), np.sin(2 * k * Z)
    C = (X**2 - Y**2) * c + 2 * X * Y * s
    gC = np.array([2 * X * c + 2 * Y * s, -2 * Y * c + 2 * X * s, 2 * k * (-(X**2 - Y**2) * s + 2 * X * Y * c)])
    u = np.array([-k * Y, k * X, 1.0])                     # the Killing field itself is invariant
    du = np.array([[0, -k, 0], [k, 0, 0], [0, 0, 0]], dtype=float)
    B = (1 + C) * u
    dB = (1 + C) * du + np.outer(u, gC)
    return B, dB, gC


def generic_field(p):
    X, Y, Z = p
    B = np.array([1 + X * Y + Z**3, Y**2 - X * Z + 0.3 * X**3, 0.5 + X - Y * Z + X * Y * Z])
    dB = np.array([[Y, X, 3 * Z**2], [-Z + 0.9 * X**2, 2 * Y, -X], [1 + Y * Z, -Z + X * Z, -Y + X * Y]])
    return B, dB, np.array([2 * X + Y, X + 3 * Y**2, 2 * Z + 0.1])


def test_killing_defect_finds_rotation_and_translation():
    k = A.killing_defect(sample(rotation_field))
    assert k["defect"] < 1e-13 and k["second"] < 1e-13             # two symmetries: rotation and translation
    assert k["singular_values"][-3] / k["singular_values"][0] > 1e-3
    # every null vector is  k = alpha e_z + beta e_z x x:  w parallel to e_z, and k(0) = a - w x x0 parallel to e_z
    ez = np.array([0.0, 0.0, 1.0])
    assert np.allclose(np.cross(k["w"], ez), 0, atol=1e-9)
    assert np.allclose(np.cross(k["a"] - np.cross(k["w"], k["x0"]), ez), 0, atol=1e-9)


def test_killing_defect_finds_a_screw_axis_after_a_rigid_motion():
    d = sample(screw_field)
    k = A.killing_defect(d)
    assert k["defect"] < 1e-13 and k["second"] > 1e-2
    assert abs(abs(k["axis"][2]) - 1) < 1e-9 and abs(k["pitch"] - 1 / 0.8) < 1e-9
    assert np.allclose(k["axis_point"][:2], 0, atol=1e-8)
    # move the whole configuration by a rotation Q and a translation t: x -> Q x + t, B -> Q B
    rng = np.random.default_rng(5)
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    Q *= np.sign(np.linalg.det(Q))
    t = np.array([2.0, -1.0, 0.5])
    moved = dict(x=d["x"] @ Q.T + t, B=d["B"] @ Q.T, dB=np.einsum("ia,nab,jb->nij", Q, d["dB"], Q),
                 gpsi=d["gpsi"] @ Q.T)
    km = A.killing_defect(moved)
    assert km["defect"] < 1e-13 and abs(km["pitch"] - 1 / 0.8) < 1e-9
    assert abs(abs(np.dot(km["axis"], Q[:, 2])) - 1) < 1e-9                       # the axis is Q e_z ...
    off = km["axis_point"] - t
    assert np.allclose(off - np.dot(off, Q[:, 2]) * Q[:, 2], 0, atol=1e-7)        # ... through the point t
    # another centre x0: the same verdict and the same Killing field
    k2 = A.killing_defect(moved, x0=[10.0, 0.0, -3.0])
    assert k2["defect"] < 1e-12 and abs(k2["pitch"] - 1 / 0.8) < 1e-8
    off2 = k2["axis_point"] - t
    assert np.allclose(off2 - np.dot(off2, Q[:, 2]) * Q[:, 2], 0, atol=1e-6)


def test_killing_defect_of_a_generic_field_is_not_small():
    k = A.killing_defect(sample(generic_field))
    assert k["defect"] > 0.05
    # psi alone can break a symmetry of B: the rotation field with a non-invariant label
    d = sample(rotation_field)
    assert A.killing_defect(d)["defect"] < 1e-13
    d["gpsi"] = d["gpsi"] + np.array([1.0, 0.3, 0.5]) * d["x"][:, [2]]
    assert A.killing_defect(d)["defect"] > 1e-3


def test_killing_defect_rejects_bad_samples():
    d = sample(generic_field, n=5)
    with pytest.raises(ValueError):
        A.killing_defect(dict(d, dB=d["dB"][:, :, :2]))
    with pytest.raises(ValueError):
        A.killing_defect(dict(d, B=d["B"] * np.nan))
    with pytest.raises(ValueError):
        A.killing_defect({k: v[:1] for k, v in d.items()})


def test_force_residual_and_metrics_on_synthetic_arrays():
    n = 50
    rng = np.random.default_rng(1)
    g = rng.normal(size=(n, 3))
    d = dict(JxB=-2.0 * g, gpsi=g, modB=np.ones(n), dB=rng.normal(size=(n, 3, 3)))
    assert A.force_residual(d, -2.0) < 1e-15 and abs(A.force_residual(d, 2.0) - 2.0) < 1e-12
    # vacuum / force-free: J x B = 0 exactly is measured against |B| |grad B|, not against itself
    d0 = dict(d, JxB=np.zeros((n, 3)))
    assert A.force_residual(d0, 0.0) == 0.0
    assert 0.01 < A.force_residual(dict(d, JxB=0.1 * g), 0.0) < 10
    # two-term and current relations hold exactly for these arrays
    x = rng.normal(size=n)
    modB = 1 + 0.3 * rng.random(n)
    m = A.qs_surface_metrics(dict(BxpsigB=1.7 * x, BgB=x, modB=modB, JdotB=0.4 - 1.1 * modB**2,
                                  triple=np.zeros(n), triple_scale=np.ones(n)))
    assert abs(m["F"] - 1.7) < 1e-12 and m["two_term"] < 1e-12 and m["current"] < 1e-12 and m["triple"] == 0
    assert abs(m["Bvar"] - np.ptp(modB) / modB.mean()) < 1e-15
    m2 = A.qs_surface_metrics(dict(BxpsigB=rng.normal(size=n), BgB=x, modB=modB, JdotB=rng.normal(size=n),
                                   triple=np.ones(n), triple_scale=np.ones(n)))
    assert m2["two_term"] > 0.5 and m2["current"] > 0.5 and abs(m2["triple"] - 1) < 1e-15


def test_evaluate_needs_two_surfaces():
    with pytest.raises(ValueError):
        A.evaluate(lambda pts: {}, [np.zeros((4, 3))], 1.0)


def test_jax_runs_under_a_memory_limit_without_MALLOC_ARENA_MAX():
    """qslib.acceptance caps the malloc arenas itself: without that (and without MALLOC_ARENA_MAX=2 in the
    environment) JAX aborts under a 3 GiB address-space limit on four or more cores."""
    code = ("import resource, sys\n"
            "soft, hard = resource.getrlimit(resource.RLIMIT_AS)\n"
            "cap = 3 * 2**30 if hard == resource.RLIM_INFINITY else min(hard, 3 * 2**30)\n"
            "resource.setrlimit(resource.RLIMIT_AS, (cap, hard))\n"
            "sys.path[:0] = %r\n"
            "import qs_test_fields as F\n"
            "from qslib import acceptance as A\n"
            "fam = F.solovev()\n"
            "d = A.make_diag(fam['B'], fam['psi'])(fam['surface'](0.01, 4))\n"
            "print('force %%.1e' %% A.force_residual(d, fam['dpdpsi']))\n"
            % [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(A.__file__)))])
    env = {k: v for k, v in os.environ.items() if k != "MALLOC_ARENA_MAX"}
    r = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0 and r.stdout.startswith("force "), (r.returncode, r.stderr[-300:])
    assert float(r.stdout.split()[1]) < ROUND_OFF


def test_evaluate_needs_one_dpdpsi_per_surface():
    with pytest.raises(ValueError):
        A.evaluate(lambda pts: {}, [np.zeros((4, 3))] * 3, [1.0, 2.0])
