"""Referee check of X59's geometric expressions (6), the magnetic form (7), S' = R b' and the drift identity (8).

Own route: Christoffel symbols of g = (dm^2 + du^2)/u^2 in coordinates (m, u), the curve mu(s) = (m(s), u(s)) as
undetermined functions, p := i mu'/(2u). Nothing from the lane's frame computation is used.
"""
import time

import sympy as sp

t0 = time.time()
s = sp.symbols("s", real=True)
mf, uf = sp.Function("m", real=True)(s), sp.Function("u", positive=True)(s)


def g(a, b):
    return (a[0] * b[0] + a[1] * b[1]) / uf**2


v = (mf.diff(s), uf.diff(s))
Gam = {("m", "m", "u"): -1 / uf, ("m", "u", "m"): -1 / uf, ("u", "m", "m"): 1 / uf, ("u", "u", "u"): -1 / uf}
idx = {"m": 0, "u": 1}


def cov(vec):
    """Covariant derivative along mu of a vector field vec(s) = (V^m, V^u)."""
    out = []
    for k in ("m", "u"):
        val = vec[idx[k]].diff(s)
        for i in ("m", "u"):
            for j in ("m", "u"):
                val += Gam.get((k, i, j), 0) * v[idx[i]] * vec[idx[j]]
        out.append(val)
    return tuple(out)


def Jrot(a):  # rotation by +pi/2 for the orientation (d_m, d_u)
    return (-a[1], a[0])


nv = cov(v)
w = 1 / uf
gradw = (0, -1)  # g^{-1} dw = u^2 * (0, -1/u^2)
K = (1, 0)
D = (mf, uf)

# p = i mu'/(2u): x = -u'/(2u), y = m'/(2u)
x = -uf.diff(s) / (2 * uf)
y = mf.diff(s) / (2 * uf)
R = x**2 + y**2
E = R + w / 4
Z = x * y.diff(s) - y * x.diff(s)
S_lane = Z + (E + R) * y


def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


# consistency with the statement: kappa^2 = 1/u, tau = m'/(2u), Re p = kappa'/kappa
kap = 1 / sp.sqrt(uf)
assert zero(x - kap.diff(s) / kap)
# hyperbolic speed |v|_g = 2|p|
assert zero(g(v, v) - 4 * R)
# (6): E and S
assert zero(E - (g(v, v) + w) / 4)
S_geo = g(Jrot(v), nv) / 4 + g(K, v) / 8
assert zero(S_lane - S_geo)
print("(6) E = (|v|^2 + w)/4 and S = g(Jv, nabla v)/4 + g(K, v)/8: OK")

# gradient of w and the Killing fields
assert zero(g(gradw, v) - w.diff(s))  # dw(v) = w', so grad w = -d_u
for Kf in (K, D):
    # Killing: d/ds g(K, v) = g(K, nabla_s v)
    assert zero(g(Kf, v).diff(s) - g(Kf, nv)), Kf
assert zero(g(K, Jrot(v)) - w.diff(s))  # g(K, Jv) = w'
assert zero(g(D, Jrot(v)) - (mf / uf).diff(s))  # g(D, Jv) = (m/u)'
assert zero(g(D, gradw) + w)  # D w = -w
assert zero(g(K, gradw))  # K w = 0
print("Killing property of K = d_m and D = m d_m + u d_u; Kw = 0, Dw = -w, g(K,Jv) = w', g(D,Jv) = (m/u)': OK")

# general decomposition nabla v + grad w / 2 = b J v + a v, with b, a defined by projection
b = g((nv[0] + gradw[0] / 2, nv[1] + gradw[1] / 2), Jrot(v)) / g(v, v)
a = g((nv[0] + gradw[0] / 2, nv[1] + gradw[1] / 2), v) / g(v, v)
assert zero(a - E.diff(s) / (2 * R))  # a = E'/(2R): vanishes iff E is constant
assert zero(S_lane - R * b - g(K, v) / 4)
assert zero(S_lane.diff(s) - R * b.diff(s) - a * (2 * b * R + g(K, v) / 4))
print("S = R b + g(K,v)/4 and S' = R b' + (E'/(2R)) (2 b R + g(K,v)/4): OK, so S' = R b' when E is constant")

# drift identity: d/ds (g(D, v) - b m/u) = w/2 + a g(D, v) - b' m/u
drift = (g(D, v) - b * mf / uf).diff(s) - (w / 2 + a * g(D, v) - b.diff(s) * mf / uf)
assert zero(drift)
print("(8): (g(D,v) - b m/u)' = w/2 + a g(D,v) - b' m/u (a = 0 for E constant, b' = 0 for S constant): OK")

# vector form over all Killing fields: the third generator C = (m^2 - u^2) d_m + 2 m u d_u
Cf = (mf**2 - uf**2, 2 * mf * uf)
assert zero(g(Cf, v).diff(s) - g(Cf, nv))
HC = (mf**2 + uf**2) / uf  # moment of C
assert zero(g(Cf, Jrot(v)) - HC.diff(s))
assert zero(g(Cf, gradw) + 2 * mf / uf)
print("third Killing field C: g(C,Jv) = ((m^2+u^2)/u)', C w = -2m/u: OK")
print(f"done in {time.time() - t0:.1f} s")

# negative controls: the checks above must be able to fail
assert not zero(S_lane - S_geo + y)
assert not zero(g(D, Jrot(v)) - (uf / mf).diff(s))
print("negative controls fail as they should")
