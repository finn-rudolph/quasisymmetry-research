"""Acceptance tests for a closed-form candidate (PROBLEM_STATEMENT.md, "Testing a candidate").

A candidate is a field B and a flux label psi in closed form, either in Cartesian coordinates (JAX functions
B(x), psi(x) of x in R^3) or through a coordinate map x = X(q) with B = dX/dq_k (or any B(q)) and psi(q).  All
derivatives are taken by automatic differentiation in float64, so the residuals of an exact solution sit at
round-off; a residual that stalls at 1e-6 .. 1e-10 is an approximate solution.

    diag = make_diag(B, psi)                    # or make_diag_map(X, psi_of_q, k=1)
    d = diag(points_on_one_flux_surface)        # dict of pointwise quantities (numpy arrays)
    force_residual(d, dpdpsi)                   # |J x B - p'(psi) grad psi|, relative
    qs_surface_metrics(d)                       # two-term, current and triple-product residuals, Bvar
    killing_defect(d_all)                       # ~0 iff a Euclidean Killing field leaves (B, psi) invariant
    evaluate(diag, [surface1, surface2, ...], dpdpsi)   # all of the above with verdicts

The conditions (PROBLEM_STATEMENT.md): force balance and quasisymmetry at round-off on several surfaces; Bvar clearly
non-zero (otherwise isodynamic); no Euclidean symmetry (Killing defect clearly non-zero); the surfaces compact
nested tori (NOT tested here).  A `FOUND` needs in addition a symbolic identity or a 40-digit check
(rules/COMMON.md): float64 cannot tell an exact zero from 1e-12.

Quasisymmetry residuals, for an equilibrium J x B = grad p(psi) (ported from src/qsdiag.py):
    two-term : (B x grad psi) . grad|B| = F(psi) B . grad|B|
    triple   : grad psi x grad|B| . grad(B . grad|B|) = 0
    current  : J . B = a(psi) + b(psi) |B|^2
JAX is imported inside the functions that differentiate (and float64 is switched on there: `jax_enable_x64` is a
process-wide JAX setting); the functions that only reduce arrays need numpy alone.  Under a memory limit
(`ulimit -v`) the first use of JAX by this module is preceded by a cap on malloc arenas (_cap_malloc_arenas; the
same as MALLOC_ARENA_MAX=2), without which JAX crashes on four or more cores.  If your script runs JAX computations
of its own before it calls qslib, set MALLOC_ARENA_MAX=2 in the environment instead.
"""
from __future__ import annotations

import os

import numpy as np

__all__ = ["make_diag", "make_diag_map", "force_residual", "qs_surface_metrics", "killing_defect", "evaluate"]


def _cap_malloc_arenas():
    """Under an address-space limit (`ulimit -v`, as `swarm/sw run` sets), JAX crashes on four or more cores unless
    glibc's malloc arenas are capped (each thread otherwise reserves 64 MB arenas of virtual memory): do what the
    environment variable MALLOC_ARENA_MAX=2 does, from inside the process.  Called once, at the first use of JAX by
    this module, and only if a limit is set and the variable is not."""
    if os.environ.get("MALLOC_ARENA_MAX"):
        return
    try:
        import resource
        if resource.getrlimit(resource.RLIMIT_AS)[0] == resource.RLIM_INFINITY:
            return
        import ctypes
        ctypes.CDLL("libc.so.6").mallopt(-8, 2)          # M_ARENA_MAX = -8
    except Exception:                                    # not Linux / glibc: nothing to do
        pass


_capped = False


def _jax():
    global _capped
    if not _capped:
        _cap_malloc_arenas()
        _capped = True
    import jax
    jax.config.update("jax_enable_x64", True)
    import jax.numpy as jnp
    return jax, jnp


def _numpy_dict(f):
    """Wrap a jitted function returning a dict of JAX arrays: float64 input, dict of numpy arrays out."""
    def diag(points):
        return {k: np.asarray(v) for k, v in f(np.asarray(points, dtype=np.float64)).items()}
    return diag


def _quantities(jnp, x, B, dB, gpsi, gB, gBB):
    """The pointwise quantities from B, dB[i, j] = d_j B_i, grad psi, grad|B| and grad(B.grad|B|) (all Cartesian)."""
    J = jnp.array([dB[2, 1] - dB[1, 2], dB[0, 2] - dB[2, 0], dB[1, 0] - dB[0, 1]])
    return dict(
        x=x, B=B, dB=dB, J=J, div=jnp.trace(dB), JxB=jnp.cross(J, B), gpsi=gpsi, modB=jnp.linalg.norm(B),
        Bgpsi=jnp.dot(B, gpsi),
        JdotB=jnp.dot(J, B),
        BgB=jnp.dot(B, gB),                         # B . grad|B|
        BxpsigB=jnp.dot(jnp.cross(B, gpsi), gB),    # (B x grad psi) . grad|B|
        triple=jnp.dot(jnp.cross(gpsi, gB), gBB),
        triple_scale=jnp.linalg.norm(gpsi) * jnp.linalg.norm(gB) * jnp.linalg.norm(gBB),
        JgB=jnp.dot(J, gB),
    )


def make_diag(Bfun, psifun):
    """Diagnostics of a Cartesian candidate.  Bfun(x) -> (3,), psifun(x) -> scalar: JAX-traceable functions of a
    point x (3,).  Returns diag(points[N, 3]) -> dict of numpy arrays with leading dimension N:
    x, B, dB (dB[n, i, j] = d_j B_i), J = curl B, div, JxB, gpsi, modB, Bgpsi = B.grad psi, JdotB, BgB = B.grad|B|,
    BxpsigB = (B x grad psi).grad|B|, triple, triple_scale, JgB.  The first call compiles (seconds)."""
    jax, jnp = _jax()

    def modB(x):
        return jnp.linalg.norm(Bfun(x))

    def BdotgradB(x):
        return jnp.dot(Bfun(x), jax.grad(modB)(x))

    def one(x):
        return _quantities(jnp, x, Bfun(x), jax.jacfwd(Bfun)(x), jax.grad(psifun)(x), jax.grad(modB)(x),
                           jax.grad(BdotgradB)(x))

    return _numpy_dict(jax.jit(jax.vmap(one)))


def make_diag_map(Xfun, psifun, k: int = 1, Bfun=None):
    """Diagnostics of a candidate given through a coordinate map.  Xfun(q) -> x (3,) with q (3,) the coordinates;
    psifun(q) -> scalar; the field is B = dX/dq_k (column k of the Jacobian, default k = 1), or Bfun(q) -> Cartesian
    components if given.  Cartesian gradients are grad f = Jac^{-T} df/dq.  Returns diag(q[N, 3]) -> the dict of
    make_diag (x = X(q)) plus q, detJ (Jacobian determinant: stay away from its zeros) and psi."""
    jax, jnp = _jax()
    Jac = jax.jacfwd(Xfun)
    Bq = (lambda q: Jac(q)[:, k]) if Bfun is None else Bfun

    def cgrad(f):
        return lambda q: jnp.linalg.solve(Jac(q).T, jax.grad(f)(q))

    def modB(q):
        return jnp.linalg.norm(Bq(q))

    def BdotgradB(q):
        return jnp.dot(Bq(q), cgrad(modB)(q))

    def one(q):
        Jq = Jac(q)
        dB = jnp.linalg.solve(Jq.T, jax.jacfwd(Bq)(q).T).T                 # dB[i, j] = d_j B_i
        out = _quantities(jnp, Xfun(q), Bq(q), dB, cgrad(psifun)(q), cgrad(modB)(q), cgrad(BdotgradB)(q))
        out.update(q=q, detJ=jnp.linalg.det(Jq), psi=psifun(q))
        return out

    return _numpy_dict(jax.jit(jax.vmap(one)))


def _norms(v):
    return np.sqrt(np.sum(np.asarray(v) ** 2, axis=-1))


def force_residual(d, dpdpsi: float) -> float:
    """max |J x B - p'(psi) grad psi| over the sample, relative to max |J x B| (dpdpsi != 0), or, for a vacuum or
    force-free candidate (dpdpsi == 0, where J x B itself must vanish), relative to max |B| |grad B|."""
    r = np.asarray(d["JxB"]) - dpdpsi * np.asarray(d["gpsi"])
    if dpdpsi != 0:
        scale = np.max(_norms(d["JxB"]))
    else:
        scale = np.max(np.asarray(d["modB"]) * np.sqrt(np.sum(np.asarray(d["dB"]) ** 2, axis=(-2, -1))))
    return float(np.max(_norms(r)) / scale)


def qs_surface_metrics(d) -> dict:
    """Quasisymmetry residuals on ONE flux surface (all sample points must share psi).  0 means exact quasisymmetry.

    two_term : residual of the best constant F in (B x grad psi).grad|B| = F B.grad|B|, relative to the left side
    current  : residual of the best (a, b) in J.B = a + b |B|^2, relative to J.B
    triple   : rms of the triple product divided by |grad psi| |grad|B|| |grad(B.grad|B|)|
    Bvar     : (max - min) / mean of |B| on the sample: must be clearly non-zero (else isodynamic, and the residuals
               above vanish trivially)
    F, JdotB_var: the fitted F and the rms variation of J.B over the surface."""
    y, x = np.asarray(d["BxpsigB"]), np.asarray(d["BgB"])
    modB, JdotB = np.asarray(d["modB"]), np.asarray(d["JdotB"])
    F = np.dot(x, y) / np.dot(x, x)
    two = np.linalg.norm(y - F * x) / (np.linalg.norm(y) + 1e-300)
    A = np.stack([np.ones_like(modB), modB**2], axis=1)
    coef, *_ = np.linalg.lstsq(A, JdotB, rcond=None)
    res = JdotB - A @ coef
    var = JdotB - np.mean(JdotB)
    cur = np.linalg.norm(res) / (np.linalg.norm(JdotB) + 1e-300)
    tri = np.sqrt(np.mean((np.asarray(d["triple"]) / np.asarray(d["triple_scale"])) ** 2))
    Bvar = (np.max(modB) - np.min(modB)) / np.mean(modB)
    return dict(F=float(F), two_term=float(two), current=float(cur), triple=float(tri),
                JdotB_var=float(np.linalg.norm(var) / np.sqrt(var.size)), Bvar=float(Bvar))


def killing_defect(d, x0=None) -> dict:
    """Test for a continuous Euclidean symmetry, pointwise on the closed form.

    A Killing field of R^3 is k(x) = a + w x (x - x0) (translation a, rotation w).  The pair (B, psi) is invariant
    under its flow iff the Lie derivatives vanish:  (k.grad) B - w x B = 0  and  k.grad psi = 0.  Both are linear in
    (a, w); evaluated at the N sample points they give a (4N) x 6 matrix, made dimensionless with the size R of the
    sample, the rms of |B| and the rms of |grad psi|.  Its smallest singular value, divided by the largest, is the
    defect: at round-off iff some Killing field leaves the field invariant at all sample points (screw, rotation or
    translation symmetry); clearly non-zero (typically 1e-3 .. 1) for a field without Euclidean symmetry.

    d : dict with x[N, 3], B[N, 3], dB[N, 3, 3] (d_j B_i), gpsi[N, 3]: the output of make_diag / make_diag_map, or
        several of them concatenated (use points from SEVERAL flux surfaces: a volume, not one surface).
    x0: centre of the rotation part (default: centroid of the sample).  Whether the defect vanishes does not
        depend on it; its size does, mildly.
    Returns: defect; singular_values (6, decreasing, of the normalised matrix); a, w, x0: the Killing field of the
    smallest singular value, k(x) = a + w x (x - x0) (meaningful when the defect is small); for |w| > 0 also axis
    (unit vector), axis_point (a point of the rotation axis) and pitch (advance along the axis per radian: 0 for a
    rotation); second = singular_values[-2] / singular_values[0] (also small: a two-parameter symmetry group).
    The closed form is not truncated, so the trap of truncated jets (K26 of the old knowledge base, commit 1c3e235) does not arise."""
    x, B = np.asarray(d["x"], dtype=float), np.asarray(d["B"], dtype=float)
    dB, g = np.asarray(d["dB"], dtype=float), np.asarray(d["gpsi"], dtype=float)
    n = len(x)
    if n < 2 or x.shape != (n, 3) or B.shape != (n, 3) or dB.shape != (n, 3, 3) or g.shape != (n, 3):
        raise ValueError("need x[N,3], B[N,3], dB[N,3,3], gpsi[N,3] with N >= 2")
    if not (np.all(np.isfinite(B)) and np.all(np.isfinite(dB)) and np.all(np.isfinite(g))):
        raise ValueError("non-finite field values in the sample")
    x0 = x.mean(axis=0) if x0 is None else np.asarray(x0, dtype=float)
    R = np.sqrt(np.mean(np.sum((x - x.mean(axis=0)) ** 2, axis=1)))
    xi = (x - x0) / R
    Bs = np.sqrt(np.mean(np.sum(B**2, axis=1)))
    gs = np.sqrt(np.mean(np.sum(g**2, axis=1)))
    if not (R > 0 and Bs > 0):
        raise ValueError("degenerate sample (one point, or B = 0)")
    gs = gs if gs > 0 else 1.0
    M = np.zeros((n, 4, 6))
    eye = np.eye(3)
    for j in range(3):
        M[:, :3, j] = R * dB[:, :, j] / Bs                          # k = R e_j
        M[:, 3, j] = g[:, j] / gs
        kx = np.cross(eye[j], xi)                                   # k = R e_j x xi
        M[:, :3, 3 + j] = (R * np.einsum("nij,nj->ni", dB, kx) - np.cross(eye[j], B)) / Bs
        M[:, 3, 3 + j] = np.einsum("nj,nj->n", kx, g) / gs
    s, vt = np.linalg.svd(M.reshape(4 * n, 6) / np.sqrt(n), full_matrices=False)[1:]
    v = vt[-1]
    a, w = R * v[:3], v[3:]                                         # |a|^2 / R^2 + |w|^2 = 1
    out = dict(defect=float(s[-1] / s[0]), second=float(s[-2] / s[0]), singular_values=s, a=a, w=w, x0=x0)
    w2 = float(np.dot(w, w))
    if w2 > 1e-24:
        out.update(axis=w / np.sqrt(w2), pitch=float(np.dot(a, w) / w2), axis_point=x0 + np.cross(w, a) / w2)
    return out


def evaluate(diag, surfaces, dpdpsi: float, tol: float = 1e-10, min_bvar: float = 1e-3,
             min_defect: float = 1e-6) -> dict:
    """Run the acceptance tests on a candidate.

    diag     : the function from make_diag / make_diag_map
    surfaces : list of point arrays, each on ONE flux surface (at least two surfaces, well spread points)
    dpdpsi   : p'(psi) (a number, or one number per surface); 0 for a vacuum or force-free candidate
    Returns a dict: per_surface (list of dicts: div, force, psi_spread if psi is known, and qs_surface_metrics),
    killing (killing_defect over all points), and the verdicts
        equilibrium   : div and force below tol on every surface
        quasisymmetric: two_term and triple below tol on every surface
        b_varies      : Bvar above min_bvar on every surface
        no_symmetry   : Killing defect above min_defect
        accepted      : all four.  Even then the candidate still needs compact nested toroidal surfaces and an
                        exact (symbolic or 40-digit) check before a FOUND (rules/COMMON.md).
    The thresholds are deliberately crude; read the numbers."""
    surfaces = list(surfaces)
    if len(surfaces) < 2:
        raise ValueError("at least two flux surfaces are needed")
    dp = list(dpdpsi) if np.ndim(dpdpsi) else [dpdpsi] * len(surfaces)
    if len(dp) != len(surfaces):
        raise ValueError("dpdpsi: one value per surface needed (%d values, %d surfaces)" % (len(dp), len(surfaces)))
    per, ds = [], []
    for pts, dpi in zip(surfaces, dp):
        d = diag(pts)
        ds.append(d)
        Bscale = np.max(np.sqrt(np.sum(d["dB"] ** 2, axis=(-2, -1))))
        row = dict(div=float(np.max(np.abs(d["div"])) / Bscale), force=force_residual(d, dpi))
        if "psi" in d:
            row["psi_spread"] = float(np.ptp(d["psi"]))
        row.update(qs_surface_metrics(d))
        per.append(row)
    allpts = {k: np.concatenate([d[k] for d in ds]) for k in ("x", "B", "dB", "gpsi")}
    kill = killing_defect(allpts)
    res = dict(per_surface=per, killing=kill)
    res["equilibrium"] = all(r["div"] < tol and r["force"] < tol for r in per)
    res["quasisymmetric"] = all(r["two_term"] < tol and r["triple"] < tol for r in per)
    res["b_varies"] = all(r["Bvar"] > min_bvar for r in per)
    res["no_symmetry"] = kill["defect"] > min_defect
    res["accepted"] = res["equilibrium"] and res["quasisymmetric"] and res["b_varies"] and res["no_symmetry"]
    return res
