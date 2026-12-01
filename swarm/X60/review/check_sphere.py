"""Referee check of X60 Sections 3-4 (spherical reference curves; the lobe self-intersection).

Part 1 (exact, sympy): Darboux frame on a sphere of radius R; (1), (13), y tau exact, (14), V constant, J0, (15) algebra.
Part 2 (numerical, scipy DOP853, rtol 1e-12): an explicit spherical curve, E from the space-curve definition vs (1);
         constant-energy curves on the unit sphere: azimuth increment of a positive lobe vs (15), and the
         self-intersection of the lobe (distance of the symmetric pair), for E < 1, E = 1, E > 1.
"""
import time
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq

t0 = time.time()
# ---------------- Part 1: exact ----------------
s, R = sp.symbols('s R', positive=True)
d = sp.Function('d')(s)
x, T, e = sp.symbols('x T e')   # frame symbols, treated as a basis: x' = T, T' = -x/R^2 + d e, e' = -d T
# represent vectors as coefficient triples in (x, T, e), with x.x = R^2, T.T = e.e = 1, orthogonal
def der(v):
    a, b, c = v
    return (sp.diff(a, s) - b/R**2, sp.diff(b, s) + a - c*d, sp.diff(c, s) + b*d)
def dot(v, w):
    return v[0]*w[0]*R**2 + v[1]*w[1] + v[2]*w[2]
# orientation: e = (x/R) x T, so det(x, T, e) = R ; det(a, b, T) for normal a, b in span(x, e):
def omega(v, w):   # det(v, w, T) = (v_x w_e - v_e w_x) det(x, e, T) = (v_x w_e - v_e w_x)(-R)
    return (v[0]*w[2] - v[2]*w[0])*(-R)
Tv = (0, 1, 0)
k = der(Tv)                                           # (-1/R^2, 0, d)
nk_full = der(k)
nk = (nk_full[0], 0, nk_full[2])                      # normal part
kap2 = sp.simplify(dot(k, k))
assert sp.simplify(kap2 - (1/R**2 + d**2)) == 0
tau = sp.simplify(omega(k, nk)/kap2)
y = 1/kap2
E = sp.simplify(dot(nk, nk)/kap2 + kap2/4)
E1 = R**2*sp.diff(d, s)**2/(1 + R**2*d**2) + (1 + R**2*d**2)/(4*R**2)
assert sp.simplify(E - E1) == 0
print('(1) E = R^2 d\'^2/(1+R^2 d^2) + (1+R^2 d^2)/(4R^2): OK')
# y tau is an exact derivative of a function of d
D = sp.symbols('D')
ytau = sp.simplify(y*tau)
prim = sp.integrate(sp.simplify((ytau/sp.diff(d, s)).subs(d, D)), D)
assert sp.simplify(sp.diff(prim.subs(D, d), s) - ytau) == 0
print('y tau = d/ds of a function of d (zero mean on a closed curve): OK')
# phi-parametrisation: kappa^-1 = R cos(phi), tau = phi', d = tan(phi)/R ; v = R^2(phi + sin cos); (13)
ph = sp.symbols('phi')
yv = R**2*sp.cos(ph)**2
vv = R**2*(ph + sp.sin(ph)*sp.cos(ph))
assert sp.simplify(sp.diff(vv, ph) - 2*yv) == 0
dy_dv = sp.simplify(sp.diff(yv, ph)/sp.diff(vv, ph))
assert sp.simplify(dy_dv + sp.tan(ph)) == 0
F = vv**2 + yv**2
d2 = sp.simplify(sp.diff(sp.diff(F, ph)/sp.diff(vv, ph), ph)/sp.diff(vv, ph))
assert sp.simplify(d2 - 1/sp.cos(ph)**2) == 0
print('(13) dv/dphi = 2y, dy/dv = -tan phi, (v^2+y^2)_vv = sec^2 phi: OK')
# (14) and the constant vector V on the unit sphere
Ee = sp.symbols('E', positive=True)
dd, d1 = sp.symbols('dd d1')
a2 = 4*Ee - 1
# 4 d'^2 = (1+d^2)(a^2-d^2) <=> E constant (R = 1)
assert sp.simplify((d1**2/(1+dd**2) + (1+dd**2)/4 - Ee).subs(d1**2, (1+dd**2)*(a2-dd**2)/4)) == 0
# d'' from differentiating: d'' = (E - 1/2) d - d^3/2
dpp = sp.diff((1+dd**2)*(a2-dd**2)/4, dd)/2
assert sp.simplify(dpp - ((Ee - sp.Rational(1, 2))*dd - dd**3/2)) == 0
R1 = {R: 1}
dfun = sp.Function('d')(s)
V = (dfun, sp.diff(dfun, s), Ee + sp.Rational(1, 2) - dfun**2/2)  # coefficients on (x, T, e)
dV = [c.subs(R, 1) for c in der(V)]
rule = {sp.diff(dfun, s, 2): (Ee - sp.Rational(1, 2))*dfun - dfun**3/2}
assert all(sp.simplify(c.subs(rule)) == 0 for c in dV)
J02 = (dd**2 + d1**2 + (Ee + sp.Rational(1, 2) - dd**2/2)**2).subs({dd: 0, d1: sp.sqrt(a2)/2})
assert sp.simplify(J02 - Ee*(Ee + 2)) == 0
assert sp.expand(Ee*(Ee + 2) - a2 - (Ee - 1)**2) == 0
print('(14), V constant, J0^2 = E(E+2), J0^2 - a^2 = (E-1)^2: OK')
# (15) integrand algebra
vS, J0 = sp.symbols('v J0', positive=True)
dsq = vS**2 - 1              # d^2 = a^2 sin^2 u = v^2 - 1
J0sq = Ee*(Ee + 2)
lhs = J0*(1 + (1 - Ee**2)/(J0sq - dsq))/vS - 1 - J0*(1 - Ee)/(J0sq - dsq)
rhs = J0*(2 + vS)/(vS*(1 + Ee + vS)) - 1
assert sp.simplify(lhs - rhs) == 0
zS = sp.symbols('z', positive=True)
EE = (2*zS**2 - 1)/4
assert sp.expand(EE*(EE+2)*(zS+2)**2 - zS**2*(1+EE+zS)**2 - (zS-1)*(6*zS**2+14*zS+7)/4) == 0
print('(15) integrand and the Jensen inequality identity: OK')
print(f'part 1 done in {time.time()-t0:.1f} s')

# ---------------- Part 2: numerical ----------------
# (a) an explicit spherical curve, E from the space-curve definition, vs (1)
tt = sp.symbols('t', real=True)
Rn = sp.Rational(3, 2)
lat = sp.Rational(3, 10)*sp.sin(3*tt) + sp.Rational(1, 10)*sp.cos(2*tt)
X = sp.Matrix([Rn*sp.cos(lat)*sp.cos(tt), Rn*sp.cos(lat)*sp.sin(tt), Rn*sp.sin(lat)])
Xs = [sp.lambdify(tt, X.diff(tt, j), 'numpy') for j in range(5)]
def geo(t):
    r1, r2, r3, r4 = (np.array(Xs[j](t), float).ravel() for j in (1, 2, 3, 4))
    sp_ = np.linalg.norm(r1); Tt = r1/sp_
    # arclength derivatives by finite differences in t on exact derivatives would be messy; use formulas:
    c = np.cross(r1, r2); kap = np.linalg.norm(c)/sp_**3
    tor = np.dot(c, r3)/np.dot(c, c)
    return kap, tor, sp_
ts = np.linspace(0, 2*np.pi, 4001)[:-1]
vals = np.array([geo(t) for t in ts])
kap, tor, spd = vals.T
dsdt = spd
ytau_mean = np.sum(tor/kap**2*dsdt)/np.sum(dsdt)
print(f'(a) spherical test curve: mean of tau/kappa^2 = {ytau_mean:.2e} (should be 0)')
# E two ways: |nabla k|^2/kappa^2 = (kappa'/kappa)^2 + tau^2 ; and (1) with geodesic curvature d
dkap = np.real(np.fft.ifft(1j*np.fft.fftfreq(len(ts), 1/len(ts))*np.fft.fft(kap)))/dsdt
E_def = (dkap/kap)**2 + tor**2 + kap**2/4
dgeo = np.sqrt(np.maximum(kap**2 - 1/float(Rn)**2, 0))
# signed geodesic curvature: d = k . (x/R x T)
def dsigned(t):
    r0, r1, r2 = (np.array(Xs[j](t), float).ravel() for j in (0, 1, 2))
    sp_ = np.linalg.norm(r1); Tt = r1/sp_
    kv = (r2 - np.dot(r2, Tt)*Tt)/sp_**2
    return np.dot(kv, np.cross(r0/float(Rn), Tt))
dsg = np.array([dsigned(t) for t in ts])
ddsg = np.real(np.fft.ifft(1j*np.fft.fftfreq(len(ts), 1/len(ts))*np.fft.fft(dsg)))/dsdt
Rf = float(Rn)
E_1 = Rf**2*ddsg**2/(1 + Rf**2*dsg**2) + (1 + Rf**2*dsg**2)/(4*Rf**2)
print(f'    max |E_def - E_(1)| = {np.max(np.abs(E_def - E_1)):.2e}, max |kappa^2 - 1/R^2 - d^2| = '
      f'{np.max(np.abs(kap**2 - 1/Rf**2 - dsg**2)):.2e}')

# (b) constant-energy curves on the unit sphere: one positive lobe
def lobe(Ev):
    a = np.sqrt(4*Ev - 1)
    def rhs(s, Y):
        xx, TT, ee, dv, dpv = Y[0:3], Y[3:6], Y[6:9], Y[9], Y[10]
        return np.concatenate([TT, -xx + dv*ee, -dv*TT, [dpv, (Ev - .5)*dv - dv**3/2]])
    def end(s, Y): return Y[9]
    end.terminal, end.direction = True, -1
    Y0 = np.concatenate([[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, a/2]])  # e = x cross T
    sol = solve_ivp(rhs, [0, 50], Y0, method='DOP853', rtol=1e-12, atol=1e-13, events=end, dense_output=True,
                    first_step=1e-6)
    Sl = sol.t_events[0][-1] if len(sol.t_events[0]) else None
    if Sl is not None and Sl < 1e-3:   # skip the start event
        Sl = sol.t_events[0][1] if len(sol.t_events[0]) > 1 else None
    return sol, Sl, a

for Ev in (0.4, 0.7, 0.95, 1.0, 1.05, 1.6, 4.0):
    sol, Sl, a = lobe(Ev)
    J0 = np.sqrt(Ev*(Ev + 2))
    Y = sol.sol(0.0); Vv = Y[9]*Y[0:3] + Y[10]*Y[3:6] + (Ev + .5 - Y[9]**2/2)*Y[6:9]
    Z = Vv/np.linalg.norm(Vv)
    # azimuth about Z, unwrapped along the lobe
    ss = np.linspace(0, Sl, 20001)
    P = sol.sol(ss)[0:3].T
    ex = np.cross(Z, [0.3, 0.5, 0.7]); ex /= np.linalg.norm(ex); ey = np.cross(Z, ex)
    th = np.unwrap(np.arctan2(P @ ey, P @ ex))
    alpha_num = th[-1] - th[0]
    # (15) closed form
    integ = lambda uu: J0*(2 + np.sqrt(1 + a*a*np.sin(uu)**2))/(np.sqrt(1 + a*a*np.sin(uu)**2)
                       *(1 + Ev + np.sqrt(1 + a*a*np.sin(uu)**2))) - 1
    rhs15 = 2*quad(integ, 0, np.pi/2, epsabs=1e-13)[0]
    alpha15 = rhs15 + (2*np.pi if Ev < 1 else 0)
    # self-intersection: symmetric pair (s, Sl - s); azimuth difference Delta(s) = theta(Sl - s) - theta(s)
    def theta_at(sv):
        q = sol.sol(sv)[0:3]
        return np.arctan2(q @ ey, q @ ex)
    def dist(sv): return np.linalg.norm(sol.sol(sv)[0:3] - sol.sol(Sl - sv)[0:3])
    if abs(Ev - 1) > 1e-9:
        target = 2*np.pi if Ev < 1 else 0.0
        Delta = th[::-1] - th                      # on the grid ss: theta(Sl - s) - theta(s)
        half = ss < Sl/2
        f = Delta[half] - target
        idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
        idx = [i for i in idx if ss[i] < 0.98*Sl/2]
        i = idx[0]
        def g(sv):   # continuous Delta near the bracket, anchored to the grid values
            dl = theta_at(Sl - sv) - theta_at(sv)
            return (dl - Delta[i] + np.pi) % (2*np.pi) - np.pi + Delta[i] - target
        sstar = brentq(g, ss[i], ss[i+1], xtol=1e-14)
    else:
        # E = 1: the lobe passes through the pole of Z at its midpoint; look for the pair away from the midpoint
        grid = np.linspace(1e-3, 0.9*Sl/2, 20001)
        dg = np.array([dist(sv) for sv in grid]); i = int(np.argmin(dg))
        from scipy.optimize import minimize_scalar
        sstar = minimize_scalar(dist, bounds=(grid[max(i-1, 0)], grid[min(i+1, len(grid)-1)]), method='bounded',
                                options={'xatol': 1e-14}).x
        pole = np.max(np.abs(sol.sol(Sl/2)[0:3] @ Z))
        print(f'    E = 1: height of the lobe midpoint along V/J0 = {pole:.12f} (pole = 1)')
    print(f'(b) E = {Ev:4.2f}: lobe length {Sl:.6f} (period of d {2*Sl:.6f}); alpha numeric {alpha_num:+.9f}, '
          f'by (15) {alpha15:+.9f}; (15) rhs {rhs15:.6f} > 0; '
          f'pair s = {sstar:.9f}, Sl - s = {Sl - sstar:.9f}: |x(s) - x(Sl - s)| = {dist(sstar):.2e}')
print(f'all done in {time.time()-t0:.1f} s')
