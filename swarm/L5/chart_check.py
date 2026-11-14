"""Checks of the chart system (swarm/L5/chart_system.md), float64 with JAX autodiff.

(a) Random polynomial embedding X(q), random beta(p,b), C(p), D(p): the chart formulas agree with Cartesian
    vector calculus (B x u = grad p, u.B = C, R3 = (curl B + u + D B).(X_i x X_j), div u = 0,
    div B formula, R3be = [u,B]-equation identity, closure identity of R3).
(b) A Solov'ev equilibrium written in coordinates (p, b, phi): R1 = R3 = 0 (R2 is not expected to vanish,
    the third coordinate is phi, not e).
"""
import numpy as np
import jax
import jax.numpy as jnp

jax.config.update("jax_enable_x64", True)


def chart_fields(X, beta, C, D):
    """Return functions of q giving (B, u, A, mu, nu, Delta, Xq) and the residual R(q)."""
    def basic(q):
        Xq = jax.jacfwd(X)(q)                      # Xq[:, i] = d_i X
        Xp, Xb, Xe = Xq[:, 0], Xq[:, 1], Xq[:, 2]
        Delta = jnp.dot(Xp, jnp.cross(Xb, Xe))
        G = Xq.T @ Xq
        be = beta(q[0], q[1])
        mu = 1.0 / (be * Delta)
        nu = be * (C(q[0]) * Delta - G[1, 2]) / G[2, 2]
        B = be * Xb + nu * Xe
        u = mu * Xe
        A = Xq.T @ B
        return dict(Xq=Xq, Delta=Delta, G=G, beta=be, mu=mu, nu=nu, B=B, u=u, A=A)

    def Afun(q):
        return basic(q)["A"]

    def resid(q):
        d = basic(q)
        dA = jax.jacfwd(Afun)(q)                   # dA[j, i] = d_i A_j
        F = lambda i, j: dA[j, i] - dA[i, j]       # (dB^flat)_{ij} = d_i A_j - d_j A_i
        Xb, Xe = d["Xq"][:, 1], d["Xq"][:, 2]
        R1 = jnp.dot(d["B"], d["B"]) - q[1]
        R2 = jnp.dot(jnp.cross(Xb, Xe), jnp.cross(Xb, Xe)) - q[2] * d["Delta"] ** 2
        Dp = D(q[0])
        R3pb = F(0, 1) + 1.0 / d["beta"] + d["Delta"] * Dp * d["nu"]
        R3pe = F(0, 2) - d["Delta"] * Dp * d["beta"]
        R3be = F(1, 2)
        return jnp.array([R1, R2, R3pb, R3pe, R3be])

    return basic, resid


def cart_derivs(basic, q, key):
    """Cartesian gradient of the Cartesian vector field basic(q)[key] at X(q)."""
    dVq = jax.jacfwd(lambda qq: basic(qq)[key])(q)          # dV/dq
    Xq = basic(q)["Xq"]
    return dVq @ jnp.linalg.inv(Xq)                          # dV/dx[a, k] = dV_a/dx_k


def curl_of(M):
    return jnp.array([M[2, 1] - M[1, 2], M[0, 2] - M[2, 0], M[1, 0] - M[0, 1]])


def check_a(seed=0):
    rng = np.random.default_rng(seed)
    cX = rng.normal(size=(3, 10)) * 0.3
    cX[:, 1:4] += np.eye(3)
    def X(q):
        p, b, e = q
        mons = jnp.array([1.0, p, b, e, p * p, p * b, p * e, b * b, b * e, e * e])
        return jnp.array(cX) @ mons + jnp.array([0.1 * p * b * e, 0.2 * e ** 3, -0.1 * p ** 2 * b])
    cb = rng.normal(size=4) * 0.3
    beta = lambda p, b: 1.0 + cb[0] * p + cb[1] * b + cb[2] * p * b + cb[3] * b * b
    C = lambda p: 0.7 + 0.3 * p - 0.2 * p ** 2
    D = lambda p: -0.4 + 0.5 * p
    basic, resid = chart_fields(X, beta, C, D)
    out = []
    for q in rng.normal(size=(4, 3)) * 0.2:
        q = jnp.array(q)
        d = basic(q)
        Xq = d["Xq"]
        gradp = jnp.linalg.inv(Xq).T[:, 0]                   # row 0 of dq/dx
        e1 = jnp.max(jnp.abs(jnp.cross(d["B"], d["u"]) - gradp))
        e2 = jnp.abs(jnp.dot(d["u"], d["B"]) - C(q[0]))
        MB = cart_derivs(basic, q, "B")
        Mu = cart_derivs(basic, q, "u")
        curlB = curl_of(MB)
        divB, divu = jnp.trace(MB), jnp.trace(Mu)
        R = resid(q)
        # R3_{ij} must equal (curl B + u + D B) . (X_i x X_j)
        Jres = curlB + d["u"] + D(q[0]) * d["B"]
        cr = lambda i, j: jnp.dot(Jres, jnp.cross(Xq[:, i], Xq[:, j]))
        e3 = jnp.max(jnp.abs(jnp.array([R[2] - cr(0, 1), R[3] - cr(0, 2), R[4] - cr(1, 2)])))
        # R1, R2 against Cartesian definitions
        e4 = jnp.abs(R[0] - (jnp.dot(d["B"], d["B"]) - q[1]))
        e5 = jnp.abs(R[1] / d["Delta"] ** 2 - (jnp.dot(gradp, gradp) - q[2]))
        # div B formula: -(beta mu_b + nu mu_e - mu nu_e)/(beta mu^2 Delta)
        gmu = jax.grad(lambda qq: basic(qq)["mu"])(q)
        gnu = jax.grad(lambda qq: basic(qq)["nu"])(q)
        com = d["beta"] * gmu[1] + d["nu"] * gmu[2] - d["mu"] * gnu[2]
        e6 = jnp.abs(divB + com / (d["beta"] * d["mu"] ** 2 * d["Delta"]))
        # R3be = (C/(beta mu^2)) (mu nu_e - nu mu_e - beta mu_b) - d_e(|B|^2)/beta  (no R1 assumed)
        gb2 = jax.grad(lambda qq: jnp.dot(basic(qq)["B"], basic(qq)["B"]))(q)
        e7 = jnp.abs(R[4] - (-C(q[0]) * com / (d["beta"] * d["mu"] ** 2) - gb2[2] / d["beta"]))
        # closure identity: d_e R3pb - d_b R3pe + d_p R3be = Delta * D * divB  (sign checked here)
        gR = jax.jacfwd(resid)(q)
        lhs = gR[2, 2] - gR[3, 1] + gR[4, 0]
        e8 = jnp.abs(lhs - d["Delta"] * D(q[0]) * divB)
        e8m = jnp.abs(lhs + d["Delta"] * D(q[0]) * divB)
        out.append([float(v) for v in (e1, e2, divu, e3, e4, e5, e6, e7, min(e8, e8m))] + [int(e8 < e8m)])
    return np.array(out)


def check_b():
    """Solov'ev: Psi = c1/8 R^4 + c2/2 Z^2 + c3 R^2 + c4 (R^4 - 4 R^2 Z^2), B = grad phi x grad Psi + I grad phi,
    I^2 = I0^2 - 2 c2 Psi, p = -c1 Psi.  u = -c1 R^2 grad phi, C = -c1 I, D = dC/dp."""
    c1, c2, c3, c4, I0 = 1.3, 0.4, -0.7, 0.15, 1.1
    Psi = lambda R, Z: c1 / 8 * R ** 4 + c2 / 2 * Z ** 2 + c3 * R ** 2 + c4 * (R ** 4 - 4 * R ** 2 * Z ** 2)
    I = lambda ps: jnp.sqrt(I0 ** 2 - 2 * c2 * ps)
    def pb(RZ):
        R, Z = RZ
        g = jax.grad(Psi, argnums=(0, 1))(R, Z)
        bb = (g[0] ** 2 + g[1] ** 2) / R ** 2 + I(Psi(R, Z)) ** 2 / R ** 2
        return jnp.array([-c1 * Psi(R, Z), bb])
    RZ0 = jnp.array([1.2, 0.35])
    def inv_pb(pbv):
        RZ = RZ0
        for _ in range(40):
            RZ = RZ - jnp.linalg.solve(jax.jacfwd(pb)(RZ), pb(RZ) - pbv)
        return RZ
    def X(q):
        RZ = inv_pb(q[:2])
        return jnp.array([RZ[0] * jnp.cos(q[2]), RZ[0] * jnp.sin(q[2]), RZ[1]])
    def beta(p, b):  # B.grad b as a function of (p, b): compute from the Cartesian field
        RZ = inv_pb(jnp.array([p, b]))
        R, Z = RZ
        g = jax.grad(Psi, argnums=(0, 1))(R, Z)
        BR, BZ = -g[1] / R, g[0] / R           # grad phi x grad Psi = (1/R) e_phi x (Psi_R e_R + Psi_Z e_Z)
        gb = jax.grad(lambda RR, ZZ: pb(jnp.array([RR, ZZ]))[1], argnums=(0, 1))(R, Z)
        return BR * gb[0] + BZ * gb[1]
    C = lambda p: -c1 * I(-p / c1)
    D = jax.grad(C)
    basic, resid = chart_fields(X, beta, C, D)
    q0 = jnp.concatenate([pb(RZ0), jnp.array([0.3])])
    out = []
    for dq in [jnp.zeros(3), jnp.array([4e-3, -5e-3, 0.5]), jnp.array([-3e-2, 1e-2, 1.7])]:
        q = q0 + dq
        R = resid(q)
        d = basic(q)
        # Cartesian check of B against the Solov'ev field at X(q)
        x = X(q)
        Rc, Zc = jnp.sqrt(x[0] ** 2 + x[1] ** 2), x[2]
        g = jax.grad(Psi, argnums=(0, 1))(Rc, Zc)
        ephi = jnp.array([-x[1], x[0], 0.0]) / Rc
        eR = jnp.array([x[0], x[1], 0.0]) / Rc
        eZ = jnp.array([0.0, 0.0, 1.0])
        Bc = (-g[1] / Rc) * eR + (g[0] / Rc) * eZ + I(Psi(Rc, Zc)) / Rc * ephi
        Bc2 = Bc - 2 * I(Psi(Rc, Zc)) / Rc * ephi   # toroidal field reversed (I -> -I is also a solution)
        out.append(dict(R=np.asarray(R), Berr=float(min(jnp.max(jnp.abs(d["B"] - Bc)), jnp.max(jnp.abs(d["B"] - Bc2)))), mu=float(d["mu"])))
    return out


if __name__ == "__main__":
    a = check_a()
    names = "BxU-gradp u.B-C divu R3vsCart R1 R2/Delta^2 divBformula R3be_formula closure (sign+:1)".split()
    print("(a) random embedding, max over 4 points:")
    for n, v in zip(names, a.max(axis=0)):
        print(f"   {n:14s} {v:.2e}")
    print("   closure sign (1 means +Delta D divB):", a[:, -1])
    print("(b) Solov'ev in (p, b, phi):  R = [R1, R2, R3pb, R3pe, R3be]; |B - B_Solovev|; mu (expect -c1 = -1.3)")
    for r in check_b():
        print("   R =", np.array2string(r["R"], precision=2), " Berr = %.1e" % r["Berr"], " mu = %.12f" % r["mu"])
