"""Magnetic axis of an exact vacuum field B = G grad(phi) + grad(chi) (vac.py sources), M5.
Field-period map in Boozer time: a point x0 = (R, 0, Z) of the plane phi = 0 is traced for phi_B = 2 pi/NFP
(dx/dphi_B = G B/|B|^2) and rotated back by -2 pi/NFP; on the axis the image is x0 again (vacuum: phi_B - phi = chi/G
is NFP-periodic). Gauss-Newton on the 3 components for (R, Z) with the 3x3 tangent-linear map.
usage (standalone): axis.py NAME FIELD [R_guess]   -> prints R, Z of the axis at phi = 0 and the residual."""
import numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


def make_axis_finder(Y, SG, Ns, NFP, G, nstep=256):
    h = 2 * np.pi / NFP / nstep
    ca, sa = np.cos(2 * np.pi / NFP), np.sin(2 * np.pi / NFP)
    Rinv = jnp.array([[ca, sa, 0.0], [-sa, ca, 0.0], [0.0, 0.0, 1.0]])

    def Bf(x, Wc):
        d = x[None, :] - Y; ir = jax.lax.rsqrt(jnp.sum(d * d, 1)); ir3 = ir * ir * ir
        R2 = x[0] ** 2 + x[1] ** 2
        return -(Wc * ir3) @ d + G * jnp.array([-x[1], x[0], 0.0]) / R2

    def f(x, Wc):
        B = Bf(x, Wc)
        return G * B / (B @ B)

    def period(x0, Wc):
        def step(x, _):
            k1 = f(x, Wc); k2 = f(x + 0.5 * h * k1, Wc); k3 = f(x + 0.5 * h * k2, Wc); k4 = f(x + h * k3, Wc)
            return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), None
        return Rinv @ jax.lax.scan(step, x0, None, length=nstep)[0]

    @jax.jit
    def res_and_jac(p, c):                                   # p = (R, Z)
        Wc = SG * jnp.tile(c, 2 * NFP)
        g = lambda q: period(jnp.array([q[0], 0.0, q[1]]), Wc) - jnp.array([q[0], 0.0, q[1]])
        return g(p), jax.jacfwd(g)(p)

    @jax.jit
    def dres_dc(p, c):                                       # d residual / d c  [3, Ns]
        g = lambda cc: period(jnp.array([p[0], 0.0, p[1]]), SG * jnp.tile(cc, 2 * NFP))
        return jax.jacfwd(g)(c)

    def find(c, p0, tol=1e-13, maxit=30):
        p = jnp.array(p0, dtype=float)
        for _ in range(maxit):
            r, J = res_and_jac(p, c)
            dp = -jnp.linalg.lstsq(J, r)[0]
            p = p + dp
            if float(jnp.linalg.norm(dp)) < tol:
                break
        r, J = res_and_jac(p, c)
        return np.array(p), float(jnp.linalg.norm(r)), np.array(J)

    def sens(p, c, J, V):
        """d(R, Z)_axis / d a for c = c0 + V a: -(pinv J) d res/d c V   -> [2, K]"""
        Fc = np.array(dres_dc(jnp.array(p), c)) @ V
        return -np.linalg.lstsq(J, Fc, rcond=None)[0]
    return find, sens


if __name__ == "__main__":
    import sys
    from vac import load, images
    D = load(sys.argv[1]); NFP = int(D["NFP"])
    S = np.load(sys.argv[2]); ys, c, G = S["ys"], S["c"], float(S["G"])
    ims, sg = images(ys, NFP)
    find, _ = make_axis_finder(jnp.array(ims.reshape(-1, 3)), jnp.array(np.repeat(sg, ys.shape[0])), ys.shape[0], NFP, G)
    Rax = float(np.sum(D["Ra_n"][D["Ra_modes"][:, 2] >= 0]))
    from vac import fourier_surface
    (Rb,), _ = fourier_surface(D, np.zeros(1), np.zeros(1))
    p, res, J = find(jnp.array(c), [float(sys.argv[3]) if len(sys.argv) > 3 else Rax, 0.0])
    print(f"axis at phi=0: R {p[0]:.10f} Z {p[1]:.2e} | residual {res:.1e} | DESC axis R {Rax:.10f}, boundary R {Rb[0]:.6f}"
          f" | shift in units of (R_bdy - R_axis_DESC): {(p[0] - Rax) / (Rb[0] - Rax):+.4f}", flush=True)
