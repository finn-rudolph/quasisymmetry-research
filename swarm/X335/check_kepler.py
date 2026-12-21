"""Kepler core and flat change of the tori. The field stays rotational.
MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_kepler.py
"""
import sys

import numpy as np
import sympy as sp

from qslib import acceptance


def require(test, name):
    if not test:
        print("FAIL", name)
        sys.exit(3)


def symbolic():
    rho, z = sp.symbols("rho z", positive=True)
    r = sp.sqrt(rho**2+z**2)
    v = (r-1)**2+z**2
    I = sp.sqrt(1-2*v)
    B = sp.Matrix([-v.diff(z)/(2*rho), I/rho, v.diff(rho)/(2*rho)])
    J = sp.Matrix([-B[1].diff(z), B[0].diff(z)-B[2].diff(rho),
                   (rho*B[1]).diff(rho)/rho])
    div = (rho*B[0]).diff(rho)/rho+B[2].diff(z)
    tangency = v.diff(rho)*B[0]+v.diff(z)*B[2]
    strength = B.dot(B)-(2/r-1)
    for name, expr in [("div", div), ("tangency", tangency), ("strength", strength),
                       *[(f"Beltrami component {i}", x) for i, x in enumerate(I*J+2*B)]]:
        require(sp.simplify(expr) == 0, name)
    e, t = sp.symbols("e t", positive=True)
    r = 1+e*sp.cos(t)
    h = sp.sqrt(1-2*e**2)
    X = sp.Matrix([e+sp.cos(t), h*sp.sin(t), e*sp.sin(t)])
    A = sp.Matrix([-X[1], X[0], 0])
    Y, T = X.diff(e), X.diff(t)
    F = 2/r-1
    G = F.diff(t)/r
    checks = [
        X.dot(X)-r**2, T.dot(A)-h*r, T.dot(T)-r**2*F,
        Y.dot(T.cross(A))+r*e, G-2*e*sp.sin(t)/r**3,
        F.diff(e)*G.diff(t)-F.diff(t)*G.diff(e)+4*e/r**5
    ]
    for j, check in enumerate(checks):
        require(sp.trigsimp(check) == 0, f"orbit {j}")
    print("PASS exact div, force-free curl, tangency, strength, orbit and surface rank")


def run():
    import jax.numpy as jnp

    edge = 1/16

    def vfun(q):
        s, t, a = q
        # The masked value at zero is finite even during automatic differentiation.
        h = jnp.where(s > edge, edge*jnp.exp(-edge/jnp.where(s > edge, s-edge, 1.)), 0.)
        return s+h*jnp.cos(a)

    def rotated(a, x, y, z):
        return jnp.array([x*jnp.cos(a)-y*jnp.sin(a), x*jnp.sin(a)+y*jnp.cos(a), z])

    def xyz(q):
        _, t, a = q
        v = vfun(q)
        e = jnp.sqrt(v)
        return rotated(a, e+jnp.cos(t), jnp.sqrt(1-2*v)*jnp.sin(t), e*jnp.sin(t))

    def B_on_map(q):
        _, t, a = q
        v = vfun(q)
        e = jnp.sqrt(v)
        c = jnp.cos(t)
        return rotated(a, -jnp.sin(t), jnp.sqrt(1-2*v)*c, e*c)/(1+e*c)

    def B_and_v(x):
        X, Y, Z = x
        r = jnp.linalg.norm(x)
        v = (r-1)**2+Z*Z
        u = -Z*(2-1/r)
        I = jnp.sqrt(1-2*v)
        rr = X*X+Y*Y
        return jnp.array([(u*X-I*Y)/rr, (u*Y+I*X)/rr, 1-1/r]), v

    def surface(s):
        g = np.arange(20)*np.pi/10
        angles = np.stack(np.meshgrid(g, g), axis=-1).reshape(-1, 2)
        return np.column_stack((np.full(len(angles), s), angles))

    ss = [1/64, 1/32, 1/16, 3/32, 1/8, 3/16, 1/4, 5/16]
    surfaces = [surface(s) for s in ss]
    diag = acceptance.make_diag_map(xyz, lambda q: q[0], Bfun=B_on_map)
    check = acceptance.make_diag(lambda x: B_and_v(x)[0], lambda x: B_and_v(x)[1])
    result = acceptance.evaluate(diag, surfaces, 0., tol=1e-12)
    print("s           div      force     Bgpsi   two_term   triple    current     Bvar")
    data = []
    for s, q, row in zip(ss, surfaces, result["per_surface"]):
        d = diag(q)
        data.append(d)
        cart = check(d["x"])
        for key in ("B", "dB", "J", "modB", "BgB"):
            require(np.max(np.abs(d[key]-cart[key])) < 2e-13, key)
        tangency = np.max(np.abs(d["Bgpsi"]))
        print(f"{s:.6f}  {row['div']:.2e}  {row['force']:.2e}  {tangency:.2e}  "
              f"{row['two_term']:.2e}  {row['triple']:.2e}  {row['current']:.2e}  {row['Bvar']:.3f}")
        require(min(abs(d["detJ"])) > .01 and min(d["modB"]) > .1, "regularity")
        require(row["div"] < 1e-12 and row["force"] < 1e-12 and tangency < 1e-12, "MHS")
        require((row["triple"] < 1e-12) if s <= edge else (row["triple"] > 1e-5), "QS break")
    pair = result["killing"]
    field = {key: np.concatenate([d[key] for d in data]) for key in ("x", "B", "dB", "gpsi")}
    field["gpsi"] = np.zeros_like(field["gpsi"])
    k = acceptance.killing_defect(field)
    print(f"pair Killing defect {pair['defect']:.6g}")
    print(f"field alone Killing defect {k['defect']:.3g}, second {k['second']:.6g}")
    require(k["defect"] < 1e-12 and k["second"] > .01 and pair["defect"] > 1e-4, "symmetry")
    print("PASS expected partial example. The field alone keeps its axial rotation.")


if __name__ == "__main__":
    symbolic()
    run()
