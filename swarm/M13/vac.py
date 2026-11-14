"""Exact vacuum fields for lead 1: B = G grad(phi) + grad(chi), chi = sum_k c_k h_k,
h_k(x) = sum_{l<NFP} [1/|x - R_l y_k| - 1/|x - R_l S y_k|], y_k on a winding surface offset outward from the DESC
boundary, R_l rotation by 2 pi l/NFP, S(x,y,z) = (x,-y,-z) (stellarator reflection; chi odd like phi).
Every member is exactly harmonic inside the winding surface.  Jets of Phi up to order 4 in unique components
(3+6+10+15 = 34) are linear in c: J = J0 + A c, used for the surface-free test nu.
"""
import itertools, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


def load(name):
    import os
    for p in (f"swarm/M13/{name}.npz", f"swarm/M5/{name}.npz", f"swarm/L1/{name}.npz"):
        if os.path.exists(p):
            break
    d = np.load(p)
    return {k: d[k] for k in d.files}


def fourier_surface(D, th, ze, d=0):
    """R, Z and first derivatives (d=1) of the DESC boundary at (theta, zeta) arrays."""
    NFP = int(D["NFP"])
    def f(mm, a, ang, der):
        c, s = np.cos(np.abs(mm)[None] * ang[:, None]), np.sin(np.abs(mm)[None] * ang[:, None])
        val = np.where(mm[None] >= 0, c, s)
        dv = np.where(mm[None] >= 0, -s, c) * np.abs(mm)[None]
        return dv if der else val
    out = []
    for key, modes in (("R_lmn", "R_modes"), ("Z_lmn", "Z_modes")):
        m, n, cf = D[modes][:, 1], D[modes][:, 2], D[key]
        vals = [(f(m, None, th, 0) * f(n * NFP, None, ze, 0)) @ cf]
        if d:
            vals += [(f(m, None, th, 1) * f(n * NFP, None, ze, 0)) @ cf, (f(m, None, th, 0) * f(n * NFP, None, ze, 1) ) @ cf]
        out.append(vals)
    return out   # [[R, R_t, R_z], [Z, Z_t, Z_z]]


def surface_xyz(D, th, ze, offset=0.0):
    """Cartesian points of the boundary (zeta = phi) offset by `offset` along the outward unit normal."""
    (R, Rt, Rz), (Z, Zt, Zz) = fourier_surface(D, th, ze, d=1)
    c, s = np.cos(ze), np.sin(ze)
    x = np.stack([R * c, R * s, Z], 1)
    xt = np.stack([Rt * c, Rt * s, Zt], 1)
    xz = np.stack([Rz * c - R * s, Rz * s + R * c, Zz], 1)
    n = np.cross(xt, xz)
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    # orient outward: compare with direction away from the axis (R0 = mean R)
    out = np.sign(np.mean(np.sum(n * (x - np.stack([np.mean(R) * c, np.mean(R) * s, 0 * Z], 1)), 1)))
    return x + offset * out * n, out * n


def sources(D, nt, nz, offset):
    """Source points on a (nt x nz) grid in theta x [0, pi/NFP] (offset half a cell: none on symmetry lines)."""
    NFP = int(D["NFP"])
    th = 2 * np.pi * (np.arange(nt) + 0.5) / nt
    ze = np.pi / NFP * (np.arange(nz) + 0.5) / nz
    TH, ZE = np.meshgrid(th, ze, indexing="ij")
    y, _ = surface_xyz(D, TH.ravel(), ZE.ravel(), offset)
    return y


def images(y, NFP):
    """[2 NFP, Ns, 3] image points and signs [2 NFP]."""
    ims, sg = [], []
    for l in range(NFP):
        a = 2 * np.pi * l / NFP
        Rm = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
        ims.append(y @ Rm.T); sg.append(1.0)
        ys = y * np.array([1, -1, -1])
        ims.append(ys @ Rm.T); sg.append(-1.0)
    return np.array(ims), np.array(sg)


# unique index tuples for orders 1..4 and the gather maps to full tensors
UIDX = [list(itertools.combinations_with_replacement(range(3), k)) for k in (1, 2, 3, 4)]
OFF = np.cumsum([0] + [len(u) for u in UIDX])          # 0, 3, 9, 19, 34


def gather_maps():
    maps = []
    for k in (1, 2, 3, 4):
        full = np.zeros((3,) * k, dtype=int)
        for idx in itertools.product(range(3), repeat=k):
            full[idx] = OFF[k - 1] + UIDX[k - 1].index(tuple(sorted(idx)))
        maps.append(full)
    return maps


GMAPS = gather_maps()


def charge_jets(x, y, order=4):
    """Unique-component derivatives (orders 1-4) of 1/|x-y| for x [P,3], y [S,3] -> [P, S, 34] (numpy, analytic)."""
    d = x[:, None, :] - y[None, :, :]
    r2 = np.sum(d * d, -1)
    ir = 1 / np.sqrt(r2)
    ir3, ir5, ir7, ir9 = ir ** 3, ir ** 5, ir ** 7, ir ** 9
    out = np.empty(d.shape[:2] + ((34,) if order == 4 else (3,)))
    dl = lambda i, j: 1.0 if i == j else 0.0
    col = 0
    for (i,) in UIDX[0]:
        out[..., col] = -d[..., i] * ir3; col += 1
    if order == 1:
        return out
    for i, j in UIDX[1]:
        out[..., col] = 3 * d[..., i] * d[..., j] * ir5 - dl(i, j) * ir3; col += 1
    for i, j, k in UIDX[2]:
        out[..., col] = (-15 * d[..., i] * d[..., j] * d[..., k] * ir7
                         + 3 * (dl(i, j) * d[..., k] + dl(i, k) * d[..., j] + dl(j, k) * d[..., i]) * ir5); col += 1
    for i, j, k, l in UIDX[3]:
        D = d
        t1 = 105 * D[..., i] * D[..., j] * D[..., k] * D[..., l] * ir9
        t2 = -15 * (dl(i, j) * D[..., k] * D[..., l] + dl(i, k) * D[..., j] * D[..., l] + dl(i, l) * D[..., j] * D[..., k]
                    + dl(j, k) * D[..., i] * D[..., l] + dl(j, l) * D[..., i] * D[..., k] + dl(k, l) * D[..., i] * D[..., j]) * ir7
        t3 = 3 * (dl(i, j) * dl(k, l) + dl(i, k) * dl(j, l) + dl(i, l) * dl(j, k)) * ir5
        out[..., col] = t1 + t2 + t3; col += 1
    return out


def basis_jets(x, ys, NFP, chunk=50, order=4):
    """A [P, 34, Ns] (order 4) or [P, 3, Ns] (order 1): jets of the symmetrised basis functions."""
    ims, sg = images(ys, NFP)
    nc = 34 if order == 4 else 3
    A = np.zeros((x.shape[0], nc, ys.shape[0]))
    for s0 in range(0, ys.shape[0], chunk):
        for im, g in zip(ims, sg):
            J = charge_jets(x, im[s0:s0 + chunk], order)
            A[:, :, s0:s0 + chunk] += g * np.transpose(J[..., :nc], (0, 2, 1))
    return A


def phi_jets(x):
    """Unique-component jets (orders 1-4) of phi = atan2(y, x) at x [P,3] (JAX autodiff)."""
    f = lambda p: jnp.arctan2(p[1], p[0])
    ds = [jax.jacfwd(f)]
    for _ in range(3):
        ds.append(jax.jacfwd(ds[-1]))
    out = np.zeros((x.shape[0], 34))
    for k in range(4):
        T = np.array(jax.vmap(ds[k])(jnp.array(x)))
        for c, idx in enumerate(UIDX[k]):
            out[:, OFF[k] + c] = T[(slice(None),) + idx]
    return out


def full_tensors(J):
    """unique jets J [34] -> (T1 [3], T2 [3,3], T3 [3,3,3], T4 [3,3,3,3]) (JAX)."""
    return tuple(J[GMAPS[k]] for k in range(4))


def make_nu():
    def nu_from_jet(J):
        T1, T2, T3, T4 = full_tensors(J)
        Bf = lambda s: T1 + T2 @ s + 0.5 * jnp.einsum('ijk,j,k->i', T3, s, s) + jnp.einsum('ijkl,j,k,l->i', T4, s, s, s) / 6
        F = lambda s: jnp.sum(Bf(s) ** 2)
        G = lambda s: jnp.dot(Bf(s), jax.grad(F)(s))
        H = lambda s: jnp.dot(Bf(s), jax.grad(G)(s))
        z = jnp.zeros(3)
        gF, gG, gH = jax.grad(F)(z), jax.grad(G)(z), jax.grad(H)(z)
        return jnp.dot(gF, jnp.cross(gG, gH)) / (jnp.linalg.norm(gF) * jnp.linalg.norm(gG) * jnp.linalg.norm(gH))
    nu = jax.jit(jax.vmap(nu_from_jet))
    dnu = jax.jit(jax.vmap(jax.grad(nu_from_jet)))
    return nu, dnu


def killing_defect_jets(x, J):
    """sigma_6/sigma_1 of the map (a, b) -> L_xi B at points x [P,3] (xi = a + b x r), from unique jets J [P,34].
    Zero iff one Euclidean Killing field preserves B on the sample (as screen.py / pjets)."""
    Bv = J[:, :3]
    dB = np.array(J[:, GMAPS[1]])                              # dB[p, i, j] = d_j B_i (symmetric)
    cols = [dB[:, :, i] for i in range(3)]
    for i in range(3):
        e = np.eye(3)[i]
        cols.append(np.einsum('pij,pj->pi', dB, np.cross(np.broadcast_to(e, x.shape), x)) - np.cross(np.broadcast_to(e, Bv.shape), Bv))
    A = np.stack([c.reshape(-1) for c in cols], axis=1)
    s = np.linalg.svd(A, compute_uv=False)
    return float(s[-1] / s[0])


def mode_basis(D, ys, K, pts=None):
    """Orthonormal field modes: V [Ns, K] with c = V a; mode j has rms |b_j|/|B_desc| = 1 over the DESC points
    (all shells), ordered by singular value of the charge -> field map. Returns V, S (all singular values)."""
    X = D["X"] if pts is None else pts
    w = 1 / np.linalg.norm(D["B"], axis=1)
    A1 = basis_jets(X, ys, int(D["NFP"]), order=1) * w[:, None, None]
    U, S, Vt = np.linalg.svd(A1.reshape(-1, ys.shape[0]), full_matrices=False)
    return Vt[:K].T / S[:K] * np.sqrt(X.shape[0]), S, A1
