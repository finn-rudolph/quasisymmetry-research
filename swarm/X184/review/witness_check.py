"""Referee's independent symbolic check of the examples behind the witnesses of 36-38 (X184 review).

Exact symbolic identities in sympy, written from the definitions in QS/Defs/FillingExamples.lean and
QS/Defs/RankExamples.lean. It checks the differential identities and the axis data only. It does not check that the
domains are solid tori, that the leaves are tori, or that Boozer charts exist.
Run: SW_CORES=2-3 swarm/sw run X184 swarm/X184/review/witness_check.py
"""
import sympy as sp

x0, x1, x2, p0, C, ph = sp.symbols("x0 x1 x2 p0 C phi", real=True)
X = sp.Matrix([x0, x1, x2])
north = sp.Matrix([0, 0, 1])
fails = []


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def curl(F):
    return sp.Matrix([sp.diff(F[2], x1) - sp.diff(F[1], x2),
                      sp.diff(F[0], x2) - sp.diff(F[2], x0),
                      sp.diff(F[1], x0) - sp.diff(F[0], x1)])


def div(F):
    return sum(sp.diff(F[i], X[i]) for i in range(3))


def zero(name, expr, assume_pos=True):
    e = sp.Matrix([expr]) if not isinstance(expr, sp.MatrixBase) else expr
    e = e.applyfunc(lambda t: sp.simplify(sp.together(t)))
    ok = all(t == 0 for t in e)
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)
        print("     ", list(e))


q = x0**2 + x1**2
s = (q - 1)**2 + q * x2**2
K = north.cross(X)                      # cross north x
axis = {x0: sp.cos(ph), x1: sp.sin(ph), x2: 0}
eR = sp.Matrix([sp.cos(ph), sp.sin(ph), 0])


def on_axis(e):
    return sp.Matrix(e).subs(axis).applyfunc(sp.simplify) if isinstance(e, sp.MatrixBase) else sp.simplify(e.subs(axis))


def common(tag, B, p, Psi):
    """Identities shared by all three examples, with generator K and primitive Psi."""
    F = B.dot(B)
    zero(tag + ": div B = 0", div(B))
    zero(tag + ": curl B x B = grad p", curl(B).cross(B) - grad(p))
    zero(tag + ": B.K = 1", B.dot(K) - 1)
    zero(tag + ": grad Psi = B x K", grad(Psi) - B.cross(K))
    zero(tag + ": div K = 0", div(K))
    zero(tag + ": [K, B] = 0", B.jacobian(X) * K - K.jacobian(X) * B)
    zero(tag + ": K.grad |B|^2 = 0", grad(F).dot(K))
    lam = curl(B).dot(B) / F
    zero(tag + ": K.grad (curl B . B / |B|^2) = 0, so the defect vanishes", grad(lam).dot(K))
    zero(tag + ": |B|^2 = 1 on the axis", on_axis(F) - 1)
    zero(tag + ": K = B on the axis", on_axis(K - B))
    zero(tag + ": dPsi = 0 on the axis", on_axis(grad(Psi)))
    T = B / sp.sqrt(F)
    kappa = on_axis(T.jacobian(X) * T)
    zero(tag + ": field curvature on the axis = -e_R (norm 1)", kappa + eR)
    zero(tag + ": grad |B|^2 = 2 F0 curvature on the axis", on_axis(grad(F)) - 2 * kappa)
    zero(tag + ": dp = 0 on the axis", on_axis(grad(p)))
    return on_axis(sp.hessian(Psi, X))


# 36 and the rank-two half of 37: the varying-pressure example
varying = sp.Matrix([-2 * x0 * x2 - x1 / q, -2 * x1 * x2 + x0 / q, 4 * (q - 1) + 2 * x2**2])
H = common("varying", varying, p0 - 10 * s, -s - C)
zero("varying: Hess(-s) on the axis = -8 e_R e_R^T - 2 e_z e_z^T", H + 8 * eR * eR.T + 2 * north * north.T)
zero("varying: e_z . Hess(-s) e_z = -2", (north.T * H * north)[0] + 2)
print("     rank of Hess(-s) on the axis:", H.subs(ph, sp.Rational(1, 3)).rank())
zero("varying: s = 0 on the axis", on_axis(s))
t = sp.symbols("t", positive=True)
a = -1 / (2 * sp.sqrt(t))               # speed in the label s^2 of the 36 witness
zero("36: d/dt(-sqrt t - C) = a(t)", sp.diff(-sp.sqrt(t) - C, t) - a)
sig = sp.symbols("sigma", positive=True)  # a value of s off the axis
zero("36: a(s^2) d(s^2)/ds = -1, i.e. grad Psi = a(s^2) grad s^2", a.subs(t, sig**2) * 2 * sig + 1)

# the two rank-one examples (38, and the rank-one half of 37)
tt, z = q, x2
vertical = (tt - 1)**4 + (tt / 2 - 24 * tt * (tt - 1)**2) * z**2 + (48 * tt**2 - 32 * tt) * z**4 - 64 * tt * z**6 / 5
radial = ((tt - 1)**2 / 8 + sp.Rational(3, 2) * ((tt**2 / 2 + tt) * sp.log(tt) - 5 * tt**2 / 4 + tt + sp.Rational(1, 4))
          - 3 * (tt * sp.log(tt) - tt + 1) * z**2 + z**4)
for tag, Psi, proj in (("vertical", vertical, north * north.T), ("radial", radial, eR * eR.T)):
    B = (K.cross(grad(Psi)) + K) / q       # rankOneField
    H = common(tag, B, p0 - Psi, Psi)
    zero(tag + ": Psi = 0 on the axis", on_axis(Psi))
    zero(tag + ": Hess Psi on the axis is the projection", H - proj)
    zero(tag + ": e_z . Hess Psi e_z = %s" % ("1" if tag == "vertical" else "0"),
         (north.T * H * north)[0] - (1 if tag == "vertical" else 0))
    zero(tag + ": Hess Psi e_z = %s" % ("e_z" if tag == "vertical" else "0"),
         H * north - (north if tag == "vertical" else sp.zeros(3, 1)))
    print("     rank of Hess Psi on the axis:", H.subs(ph, sp.Rational(1, 3)).rank())
zero("radial: Psi = z^4 on the unit cylinder", sp.simplify(radial.subs({x0: sp.cos(ph), x1: sp.sin(ph)})) - x2**4)

print("\n%d failed" % len(fails) if fails else "\nall identities hold")
raise SystemExit(1 if fails else 0)
