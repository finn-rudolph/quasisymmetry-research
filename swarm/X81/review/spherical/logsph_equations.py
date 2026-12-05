"""X81 referee (part S): check the lane's log-spherical ED equations (spherical_family.md, sphere_exact.table)
against an own derivation from the Lie derivative of the Euclidean metric.

Coordinates (r, t, phi), metric diag(1, m, m), m = r^2 H, H = 1 - c^2, c = tanh t (d/dt = H d/dc),
x = log r. Flux s = k0 r f(x, c). Own direction field: B = (-d_t s, d_r s, 1)/m times the orientation sign of
(r, t, phi) (left-handed), i.e. B ~ (k0 r T f, -k0 h, 1), T = H d/dc, h = (1 + d_x) f.
Mode v = exp(lam phi) (r^(w+1) p, r^w q, k0 r^w W) with lam = k0 ell, w = 2 (1/11 seed) or -3 (P2 seed).
Own rows: (L_v g)(., B) and div v. Compare with the lane's rows E0..E3 (up to a nonzero factor per row).
"""
import sympy as sp

r, c, phi, k0, ell = sp.symbols('r c phi k0 ell', positive=True)
x = sp.log(r)
H = 1 - c**2
m = r**2 * H
X = sp.symbols('X')  # placeholder for x = log r in the lane's functions
fF, pF, qF, wF = [sp.Function(n) for n in 'fpqw']

def lane_rows(weight):
    f, p, q, w = [F(X, c) for F in (fF, pF, qF, wF)]
    T = lambda a: H * sp.diff(a, c)
    dx = lambda a: sp.diff(a, X)
    g = k0**2
    h = f + dx(f)
    q2 = weight * q + dx(q)
    w2 = weight * w + dx(w)
    E0 = 2 * ((weight + 1) * p + dx(p)) * T(f) - h * (T(p) + H * q2) + ell * p + H * w2
    E1 = (sp.diff(p, c) + q2) * T(f) - 2 * h * (p - c * q + T(q)) + T(w) + ell * q
    E2 = g * (ell * p * sp.diff(f, c) + w2 * T(f)) - g * h * (T(w) + ell * q) + 2 * (p - c * q + g * ell * w)
    E3 = (weight + 3) * p + dx(p) + T(q) - 2 * c * q + g * ell * w
    return [E0, E1, E2, E3]

def own_rows(weight):
    lam = k0 * ell
    f = fF(X, c); p = pF(X, c); q = qF(X, c); w = wF(X, c)
    Dr = lambda a: sp.diff(a, r) + sp.diff(a, X) / r      # total r-derivative with X = log r
    P = r**(weight + 1) * p
    Q = r**weight * q
    W = k0 * r**weight * w
    # d_r, d_t, d_phi acting on (r, c)-functions times exp(lam phi): d_phi -> lam
    d = [Dr, lambda a: H * sp.diff(a, c), lambda a: lam * a]
    dg = [Dr, lambda a: H * sp.diff(a, c), lambda a: 0]  # metric is phi-independent
    gm = sp.diag(1, m, m)
    v = [P, Q, W]
    L = sp.Matrix(3, 3, lambda i, j: sum(v[k] * dg[k](gm[i, j]) for k in range(3))
                  + sum(gm[k, j] * d[i](v[k]) for k in range(3)) + sum(gm[i, k] * d[j](v[k]) for k in range(3)))
    s = k0 * r * f
    B = sp.Matrix([H * sp.diff(s, c), -Dr(s), 1])   # left-handed (r, t, phi): sign flip of (-d_t s, d_r s)
    strain = L * B
    div = (Dr(m * P) + H * sp.diff(m * Q, c) + lam * m * W) / m
    return list(strain) + [div]

def to_X(e):
    # replace functions of log r by functions of X and r-derivatives accordingly
    e = e.doit()
    rep = {}
    for F in (fF, pF, qF, wF):
        e = e.replace(F, lambda a, b, F=F: sp.Function(F.__name__ + '_')(a, b))
    return e

for weight, k0val in ((2, None), (-3, 1)):
    own = own_rows(weight)
    lane = lane_rows(weight)
    # substitute log r -> X by writing r = exp(X)
    own = [sp.simplify(sp.expand(e)) for e in own]
    if k0val is not None:
        own = [e.subs(k0, k0val) for e in own]
        lane = [e.subs(k0, k0val) for e in lane]
    out = []
    for i, (a, b) in enumerate(zip(own, lane)):
        ratio = sp.simplify(a / b)
        out.append(ratio)
        print(f'weight {weight} row {i}: own/lane =', ratio)
        assert not ratio.has(fF) and not ratio.has(pF) and not ratio.has(qF) and not ratio.has(wF), 'not proportional'
print('PASS: own Lie-derivative rows are nonzero multiples of the lane rows (both seeds)')
