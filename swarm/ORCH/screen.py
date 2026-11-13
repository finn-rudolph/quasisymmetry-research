"""Surface-free quasisymmetry screen (taken from the codex search, report A07 round 2; checked here).

For any field B put F = |B|^2, G = B.grad F, H = B.grad G, K = B.grad H.  A weak quasisymmetry field u
(B x u = grad psi, div u = 0, u.grad|B| = 0, hence [u,B] = 0) annihilates F, G, H, K, so wherever u != 0

    det(grad F, grad G, grad H) = 0      and the 4 x 3 matrix of the gradients of F, G, H, K has rank <= 2.

No flux label, no force balance, no pressure is used.  Necessary, not sufficient.  Trivially satisfied when
G = 0 identically (|B| constant along field lines).

    from screen import make_screen
    out = make_screen(Bfun)(points)   # Bfun: JAX function of Cartesian x[3]; points [N,3]
    out['det'], out['nu'] (det / product of the three gradient norms), out['s3'] (third singular value of the
    row-normalised 4 x 3 gradient matrix), out['gn'] (the gradient norms)
Run as a script: controls.
"""
import jax, jax.numpy as jnp, numpy as np
jax.config.update("jax_enable_x64", True)


def scalars(Bfun):
    F = lambda x: jnp.sum(Bfun(x) ** 2)
    G = lambda x: jnp.dot(Bfun(x), jax.grad(F)(x))
    H = lambda x: jnp.dot(Bfun(x), jax.grad(G)(x))
    K = lambda x: jnp.dot(Bfun(x), jax.grad(H)(x))
    return F, G, H, K


def make_screen(Bfun, fourth=False):
    F, G, H, K = scalars(Bfun)

    def one(x):
        gF, gG, gH = jax.grad(F)(x), jax.grad(G)(x), jax.grad(H)(x)
        det = jnp.dot(gF, jnp.cross(gG, gH))
        gn = jnp.array([jnp.linalg.norm(gF), jnp.linalg.norm(gG), jnp.linalg.norm(gH)])
        out = dict(det=det, gn=gn, nu=det / (jnp.prod(gn) + 1e-300))
        if fourth:
            gK = jax.grad(K)(x)
            M = jnp.stack([gF, gG, gH, gK])
            M = M / (jnp.linalg.norm(M, axis=1, keepdims=True) + 1e-300)
            out['s3'] = jnp.linalg.svd(M, compute_uv=False)[2]
        return out
    return jax.jit(jax.vmap(one))


def glob(out):
    """Scale-free summary over the sample: rms det / rms product of gradient norms, and the median |nu|."""
    det, gn = np.array(out['det']), np.array(out['gn'])
    return float(np.sqrt(np.mean(det ** 2)) / np.sqrt(np.mean(np.prod(gn, axis=1) ** 2))), float(np.median(np.abs(out['nu'])))


def killing_defect(Bfun, pts):
    """sigma_6 / sigma_1 of the linear map (a, b) -> L_xi B at the points, xi = a + b x r.  Zero iff a
    Euclidean Killing field preserves B on the sample."""
    Bv = jax.vmap(Bfun)(pts); dB = jax.vmap(jax.jacfwd(Bfun))(pts)          # dB[p,i,j] = d_j B_i
    cols = []
    for i in range(3):
        cols.append(dB[:, :, i])                                              # translation e_i
    for i in range(3):
        e = jnp.eye(3)[i]
        xi = jnp.cross(jnp.broadcast_to(e, pts.shape), pts)                  # e_i x r
        cols.append(jnp.einsum('pij,pj->pi', dB, xi) - jnp.cross(jnp.broadcast_to(e, Bv.shape), Bv))
    A = jnp.stack([c.reshape(-1) for c in cols], axis=1)
    s = jnp.linalg.svd(A, compute_uv=False)                                   # lengths are O(1): no column scaling
    return float(s[-1] / s[0])


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    # points in a solid torus R0 = 1, minor radius 0.3
    r, th, ph = 0.3 * np.sqrt(rng.random(200)), 2 * np.pi * rng.random(200), 2 * np.pi * rng.random(200)
    pts = jnp.array(np.stack([(1 + r * np.cos(th)) * np.cos(ph), (1 + r * np.cos(th)) * np.sin(ph), r * np.sin(th)], 1))
    phi = lambda x: jnp.arctan2(x[1], x[0])
    R2 = lambda x: x[0] ** 2 + x[1] ** 2
    ctl = {
        "axisymmetric vacuum, phi + 0.4 (z^3 - 1.5 z R^2)": jax.grad(lambda x: phi(x) + 0.4 * (x[2] ** 3 - 1.5 * x[2] * R2(x))),
        "axisymmetric equilibrium (Solov'ev with toroidal field)": lambda x: jnp.array([
            x[0] * x[2] / 2 - x[1] / R2(x), x[1] * x[2] / 2 + x[0] / R2(x), 0.25 - R2(x) / 4 - x[2] ** 2 / 2]),
        "twisted elliptic pinch, alpha = sin z (weak QS, no symmetry)": lambda x: (lambda c, s: jnp.array([
            c * 2 * (-s * x[0] + c * x[1]) + s * (c * x[0] + s * x[1]), s * 2 * (-s * x[0] + c * x[1]) - c * (c * x[0] + s * x[1]), 0.0]))(jnp.cos(jnp.sin(x[2])), jnp.sin(jnp.sin(x[2]))),
        "phi + 0.2 x z (harmonic, tilted: no symmetry expected)": jax.grad(lambda x: phi(x) + 0.2 * x[0] * x[2]),
        "phi about z + 0.5 phi about a tilted, shifted axis": jax.grad(lambda x: phi(x) + 0.5 * jnp.arctan2(x[2] + 0.3 * x[1], x[0] - 2.5)),
        "ABC field A,B,C = 1, 0.75, 0.5": lambda x: jnp.array([jnp.sin(x[2]) + 0.5 * jnp.cos(x[1]), 0.75 * jnp.sin(x[0]) + jnp.cos(x[2]), 0.5 * jnp.sin(x[1]) + 0.75 * jnp.cos(x[0])]),
    }
    print("%-62s %10s %10s %10s %10s" % ("field", "glob", "med|nu|", "med s3", "Killing"))
    for name, Bf in ctl.items():
        o = make_screen(Bf, fourth=True)(pts)
        g, m = glob(o)
        print("%-62s %10.2e %10.2e %10.2e %10.2e" % (name, g, m, float(np.median(o['s3'])), killing_defect(Bf, pts)))
