"""Independent numerical check of the curvature formulas (different code path: numpy finite differences, no lp.py).
For ARBITRARY functions F(y,z), f(y,z), m(x,y,z) the metric g = dx^2/F + (m/F)(dx - f dy)^2 + dz^2/m is not flat, but
the identities
   E11 = (f^2/F) Ric(E1,E1),  E23 = (f/sqrt F) Ric(E2,E3),  E13res = (f/sqrt(F m)) Ric(E1,E3),
   E12res = (sqrt(m) f^2/F) Ric(E1,E2),  E32res = (f^2/(2F)) (Ric(E3,E3) - Ric(E2,E2))
between the hand forms of Lemma 4 and the Ricci tensor must hold.  Ricci is computed here from g by nested
high-order finite differences.  Same for the general chart (shift c): E11g, E23g, E13g, E12g, E32g.
"""
import numpy as np

def d1(fun, X, k, h=2e-2):
    e = np.zeros(3); e[k] = h
    return (-fun(X + 2*e) + 8*fun(X + e) - 8*fun(X - e) + fun(X - 2*e)) / (12*h)

def christoffel(gfun, X):
    g = gfun(X); gi = np.linalg.inv(g)
    dg = np.array([d1(gfun, X, k) for k in range(3)])            # dg[k][i][j] = d_k g_ij
    Gl = 0.5 * (np.einsum('kij->ijk', dg) + np.einsum('jik->ijk', dg) - np.einsum('ijk->ijk', dg))  # Gl[l][j][k]
    # Gl[l,j,k] = (d_j g_lk + d_k g_lj - d_l g_jk)/2
    Gl = 0.5 * (np.einsum('jlk->ljk', dg) + np.einsum('klj->ljk', dg) - np.einsum('ljk->ljk', dg))
    return np.einsum('il,ljk->ijk', gi, Gl)

def ricci(gfun, X):
    G = christoffel(gfun, X)
    dG = np.array([d1(lambda Y: christoffel(gfun, Y), X, k) for k in range(3)])   # dG[k][i][j][l] = d_k G^i_jl
    # R^i_{jkl} = d_k G^i_{jl} - d_l G^i_{jk} + G^i_{km} G^m_{jl} - G^i_{lm} G^m_{jk}
    Riem = np.einsum('kijl->ijkl', dG) - np.einsum('lijk->ijkl', dG) + np.einsum('ikm,mjl->ijkl', G, G) - np.einsum('ilm,mjk->ijkl', G, G)
    return np.einsum('ijil->jl', Riem)

# test functions (arbitrary, smooth)
pf = lambda X: 0.3*np.sin(X[1]) + 0.2*X[2] + 0.15*X[1]*X[2] + 0.1*np.cos(X[2])
sf = lambda X: 0.2*np.cos(X[1])*X[2] + 0.1*X[1] + 0.05*X[2]**2
rf = lambda X: 0.3*np.sin(X[0])*np.cos(X[1]) + 0.1*X[2]*np.cos(X[0]) + 0.2*X[1]*X[2] + 0.1
cf = lambda X: 0.2*np.sin(X[0] + X[1]) + 0.1*X[2]*np.cos(X[0]) + 0.3*X[1]

def dd(fun, X, *ks, h=1e-2):
    if not ks: return fun(X)
    k = ks[0]
    return d1(lambda Y: dd(fun, Y, *ks[1:], h=h), X, k, h)

X0 = np.array([0.37, -0.52, 0.81])

# ---------------- zero-shift chart (Lemma 4) ----------------
def gB(X):
    F = np.exp(2*pf(X)); f = np.exp(sf(X)); m = np.exp(2*rf(X))
    th = np.array([1.0, -f, 0.0])
    g = np.outer([1, 0, 0], [1, 0, 0]) / F + (m/F) * np.outer(th, th) + np.outer([0, 0, 1], [0, 0, 1]) / m
    return g
Ric = ricci(gB, X0)
F = np.exp(2*pf(X0)); f = np.exp(sf(X0)); m = np.exp(2*rf(X0)); P = np.sqrt(F); R = np.sqrt(m)
E = np.array([[P, P/f, 0], [0, -P/(R*f), 0], [0, 0, R]])
RF = E @ Ric @ E.T
py, pz, pyy, pyz, pzz = dd(pf, X0, 1), dd(pf, X0, 2), dd(pf, X0, 1, 1), dd(pf, X0, 1, 2), dd(pf, X0, 2, 2)
sy, sz, syz, szz = dd(sf, X0, 1), dd(sf, X0, 2), dd(sf, X0, 1, 2), dd(sf, X0, 2, 2)
rx, ry, rz = dd(rf, X0, 0), dd(rf, X0, 1), dd(rf, X0, 2)
Dr = lambda Y: dd(rf, Y, 1) + np.exp(sf(Y)) * dd(rf, Y, 0)
v, w, k, q, a = Dr(X0), ry, rz, f*f/F, pyy - py*sy
Dk = dd(rf, X0, 2, 1) + f * dd(rf, X0, 2, 0)         # D(r_z)
vy = d1(Dr, X0, 1)
Dv = d1(Dr, X0, 1) + f * d1(Dr, X0, 0)
E11 = (a - 2*py*w)/m + 2*py*v - 2*v*v + a + m*q*(2*pz*k + pz*sz - 2*pz*pz + pzz) - 0.5*m*m*q*sz*sz
E23 = m*((py - 2*v)*sz - 0.5*syz) + py*k - pz*w + py*sz - pyz
E13 = -Dk + (py - 2*v)*k + (pz - 2*sz)*v + sz*w + pyz - 0.5*syz
E12 = -vy + (2*w + sy - py)*v - py*w + m*m*q*(-pz*sz + 2*k*sz + sz*sz + 0.5*szz)
E32 = Dv - (sy*v + 0.5*(1 + 1/m)*a - 0.5*m*q*(pzz - pz*sz) + 0.5*m*m*q*sz*sz)
errs = [E11 - (f*f/F)*RF[0, 0], E23 - (f/P)*RF[1, 2], E13 - (f/(P*R))*RF[0, 2], E12 - (R*f*f/F)*RF[0, 1], E32 - (f*f/(2*F))*(RF[2, 2] - RF[1, 1])]
print("zero-shift chart: sizes", [float("%.3g" % t) for t in (E11, E23, E13, E12, E32)])
print("zero-shift chart: |hand form - numerical Ricci| =", ["%.1e" % abs(t) for t in errs])
assert max(abs(t) for t in errs) < 1e-5

# ---------------- general chart (shift c, gauge f = F) ----------------
def gA(X):
    F = np.exp(2*pf(X)); m = np.exp(2*rf(X)); c = cf(X)
    th = np.array([1.0, -F, F*c])
    return np.outer([1, 0, 0], [1, 0, 0]) / F + (m/F) * np.outer(th, th) + np.outer([0, 0, 1], [0, 0, 1]) / m
Ric = ricci(gA, X0)
c = cf(X0)
E = np.array([[P, 1/P, 0], [0, -1/(P*R), 0], [0, R*c, R]])
RF = E @ Ric @ E.T
Fy = lambda Y: np.exp(2*pf(Y))
Dop = lambda fun: (lambda Y: d1(fun, Y, 1) + Fy(Y) * d1(fun, Y, 0))
Nop = lambda fun: (lambda Y: d1(fun, Y, 2) + cf(Y) * d1(fun, Y, 1))
vF, wF, kF = Dop(rf), (lambda Y: d1(rf, Y, 1)), Nop(rf)
P1F = Nop(pf)
s1F = lambda Y: Dop(cf)(Y) + 2*P1F(Y)
s2F = lambda Y: d1(cf, Y, 1) + 2*P1F(Y)
v, w, k, P1, s1, s2 = vF(X0), wF(X0), kF(X0), P1F(X0), s1F(X0), s2F(X0)
a = pyy - 2*py*py; cy = d1(cf, X0, 1)
E11g = (a - 2*py*w)/m + a + 2*py*v - 2*v*v + F*m*(Nop(P1F)(X0) + (cy + 2*k)*P1) - 0.5*F*m*m*s1*s1
E23g = -0.5*m*Dop(s1F)(X0) + m*(py - 2*v)*s1 + py*(k + s1) - P1*w - Dop(P1F)(X0)
E13g = Dop(kF)(X0) - ((py - 2*v)*k + (P1 - 2*s2)*v + s1*w - 0.5*Dop(s2F)(X0) + d1(P1F, X0, 1))
E12g = -d1(vF, X0, 1) + (2*w + py)*v - py*w + m*m*F*(-P1*s1 + 2*k*s1 + s1*s2 + 0.5*Nop(s1F)(X0))
E32g = 2*Dop(vF)(X0) - 4*py*v - (1 + 1/m)*a + m*F*(Nop(P1F)(X0) - s2*P1) - m*m*F*s1*s1
errs = [E11g - F*RF[0, 0], E23g - P*RF[1, 2], E13g + (P/R)*RF[0, 2], E12g - R*F*RF[0, 1], E32g - F*(RF[2, 2] - RF[1, 1])]
print("general chart:    sizes", [float("%.3g" % t) for t in (E11g, E23g, E13g, E12g, E32g)])
print("general chart:    |hand form - numerical Ricci| =", ["%.1e" % abs(t) for t in errs])
assert max(abs(t) for t in errs) < 1e-5
print("numerical check passed")

# ---------------- case sigma = 0 (f = 1): the two equations linear in n = 1/m ----------------
nf = lambda X: np.exp(-2*rf(X))
def g0(X):
    F = np.exp(2*pf(X)); n = nf(X)
    th = np.array([1.0, -1.0, 0.0])
    return np.outer([1, 0, 0], [1, 0, 0]) / F + (1/(n*F)) * np.outer(th, th) + n * np.outer([0, 0, 1], [0, 0, 1])
Ric = ricci(g0, X0)
n = nf(X0); m = 1/n; R = np.sqrt(m)
E = np.array([[P, P, 0], [0, -P/R, 0], [0, 0, R]])
RF = E @ Ric @ E.T
Dn = lambda Y: d1(nf, Y, 1) + d1(nf, Y, 0)
lin23 = py*d1(nf, X0, 2) - pz*d1(nf, X0, 1) + 2*n*pyz           # = -2 n (1/sqrt F) Ric(E2,E3)
lin12 = d1(Dn, X0, 1) + py*(Dn(X0) + d1(nf, X0, 1))             # = +2 n (sqrt m / F) Ric(E1,E2)
errs = [lin23 + 2*n*RF[1, 2]/P, lin12 - 2*n*R*RF[0, 1]/F]
print("sigma=0 chart:    sizes", [float("%.3g" % t) for t in (lin23, lin12)])
print("sigma=0 chart:    |linear forms - numerical Ricci| =", ["%.1e" % abs(t) for t in errs])
assert max(abs(t) for t in errs) < 1e-5
print("numerical check of the linear forms passed")
