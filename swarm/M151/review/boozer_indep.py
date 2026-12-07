"""Referee check of M151 Results A and B, independent of boozer_level3.py / boozer_gauge.py.
Representation: Boozer coordinates (psi, theta, phi), psi = r^2/2, chi = theta - N phi, functions written as
Laurent polynomials in z = e^{i chi} with powers of r (not Cartesian x, y).  Vacuum Boozer form (I = 0, beta = 0):
  B.grad = (F/G0)(d_phi|theta + iota d_theta) = F (d_phi|chi / G0 + lam d_chi),   lam = (iota0 - N)/G0,
  W = det(grad F, grad G, B) = (G0/J)(F_psi G_theta - F_theta G_psi) = F (F_psi G_theta - F_theta G_psi),  J = G0/F,
  d_psi = (1/r) d_r,  d_theta = d_chi = i z d_z.  iota2 is dropped (it first enters G at r^3).
Checks:
 (1) level 2 for general B1: (H - hF f)_1 = 0  <=>  L^2 B1 = hF B1 (L = d_phi/G0 + lam d_chi); W_0 for QS1.
 (2) QS1 + constant B20, B2c, B2s with the lane's dictionary solves level 3 (all Fourier parts); the cubic part of
     |B| (four arbitrary complex functions of phi) drops out.
 (3) the r^2 change of |B| under the relabelings psi' = psi + a r^3 cos(m(theta - iota0 phi)), m = 1, 3, with
     theta' given by the time-a Hamiltonian flow of the generator in the (psi, alpha) plane (exactly area
     preserving; Lie series to a^3, and the r^2 coefficient is exactly linear in a), solves the homogeneous
     level-3 system; m = 2 at order r^2 solves level 2.
 (4) dimension of the formal solution space of the homogeneous level-3 system (Taylor series in phi, order <= n):
     must be 4 for every n.
"""
import re
import sympy as sp

r, z, ph, a = sp.symbols('r z phi a')
G0, lam, eb = sp.symbols('G0 lam etabar', nonzero=True)
hF, hFF, omF, omG, w0 = sp.symbols('hF hFF omF omG w0')
I = sp.I
cs = lambda m: (z**m + z**-m) / 2
sn = lambda m: (z**m - z**-m) / (2 * I)


def trunc(e, n):
    e = sp.expand(e)
    return sp.expand(sum(e.coeff(r, k) * r**k for k in range(n + 1)) + e.coeff(r, 0) - e.coeff(r, 0))


def part(e, m): return sp.expand(sp.expand(e).coeff(r, m))
def dchi(e): return sp.expand(I * z * sp.diff(e, z))
def Lop(e): return sp.expand(sp.diff(e, ph) / G0 + lam * dchi(e))
def dpsi(e): return sp.expand(sp.diff(e, r) / r)


def levels(B, nF=3):
    F = trunc(B**2, nF)
    G = trunc(F * Lop(F), nF)
    H = trunc(F * Lop(G), nF)
    W = trunc(F * (dpsi(F) * dchi(G) - dchi(F) * dpsi(G)), nF - 1)
    f1, f2, g1 = part(F, 1), part(F, 2), part(G, 1)
    h1 = hF * f1
    h2 = hF * f2 + hFF * f1**2 / 2 + hF * omG * f1 * g1 + omF * g1**2 / 2
    w1 = w0 * (omF * f1 + omG * g1)
    return F, G, H, W, h1, h2, w1


def fourier(e):
    e = sp.expand(e)
    return {k: sp.simplify(e.coeff(z, k)) for k in range(-6, 7) if sp.simplify(e.coeff(z, k)) != 0}


# (1) level 2, general first order
B1c, B1s = sp.Function('B1c')(ph), sp.Function('B1s')(ph)
B1 = B1c * cs(1) + B1s * sn(1)
F, G, H, W, h1, h2, w1 = levels(1 + r * B1, 2)
lhs = part(H, 1) - h1
target = 2 * (Lop(Lop(B1)) - hF * B1)          # expected (H - hF f)_1 = 2 (L^2 B1 - hF B1)
print('(1) (H - h)_1 == 2 r (L^2 B1 - hF B1):', sp.simplify(sp.expand(lhs - target)) == 0)
F, G, H, W, h1, h2, w1 = levels(1 + r * eb * cs(1), 2)
print('    QS1 B1 = etabar cos chi: W_0 =', sp.factor(part(W, 0)), '; (H-h)_1 =', sp.factor(part(H, 1) - h1))

# (2) level 3, QS1 + B2 + generic cubic
B20, B2c, B2s = [sp.Function(n)(ph) for n in ('B20', 'B2c', 'B2s')]
cub = sum(sp.Function('c3_%d' % (k + 3))(ph) * z**k for k in (-3, -1, 1, 3))
def level3(b20, b2c, b2s, with_cubic=True):
    B = 1 + r * eb * cs(1) + r**2 * (b20 + b2c * cs(2) + b2s * sn(2)) + (r**3 * cub if with_cubic else 0)
    F, G, H, W, h1, h2, w1 = levels(B, 3)
    sub = {w0: -4 * eb**2 * lam, hF: -lam**2}
    E = [sp.expand((part(W, 1) - w1).subs(sub)), sp.expand((part(H, 2) - h2).subs(sub))]
    return E
c20, c2c, c2s = sp.symbols('c20 c2c c2s')
dic = {omF: 3 + (c20 + 3 * c2c) / eb**2, omG: -3 * c2s / (eb**2 * lam), hFF: -lam**2 * (sp.Rational(9, 2) + (3 * c2c - c20) / eb**2)}
E = level3(c20, c2c, c2s)
print('(2) constant B2 with the dictionary solves level 3:', all(sp.simplify(e.subs(dic)) == 0 for e in E))
Eg = level3(B20, B2c, B2s)
print('    cubic part absent from level 3:', not any(e.has(sp.Function('c3_%d' % (k + 3))(ph)) for k in (-3, -1, 1, 3) for e in Eg))
print('    Fourier content: (W-w)_1 harmonics', sorted(fourier(Eg[0]).keys()), ' (H-h)_2 harmonics', sorted(fourier(Eg[1]).keys()))

# (3) relabelings: area-preserving maps of the (psi, alpha) plane, alpha = theta - iota0 phi = chi - beta.
beta = sp.Symbol('beta')   # beta = G0 lam phi + const
# Simpler exact route for (3): canonical maps via a generating function of type F2(psi_new? no) -- use the
# Lie-series of the Hamiltonian flow of a f(psi, alpha) on the (psi, alpha) plane: it is exactly area preserving,
# and psi changes by a f + O(a^2 r^(2n-2)).  At order r^(n-1) of |B| only the O(a) term matters, because the
# O(a^2) terms of the flow are of order r^(2n-2) or higher in psi.
def lie_flow_change(m, n, order_r):
    al = sp.Symbol('al')
    P = sp.Symbol('P', positive=True)    # psi
    f = (2 * P)**sp.Rational(n, 2) * sp.cos(m * al)
    # Hamiltonian vector field of f on (psi, alpha) with d psi ^ d alpha:  psi_dot = -f_alpha? choose psi' = psi + a f_?:
    # we want delta psi = a * g with g = r^n cos(m alpha):  take generator Phi with  d psi/da = -d_alpha Phi = g
    Phi = sp.integrate(-f, al)            # = -(2P)^(n/2) sin(m al)/m
    def X(e):                             # Poisson bracket {e, Phi}: (de/dP)(-dPhi/dal) ... with psi_dot = -Phi_al, al_dot = Phi_P
        return sp.diff(e, P) * (-sp.diff(Phi, al)) + sp.diff(e, al) * sp.diff(Phi, P)
    # pull back |B|: B_new(P, al) = exp(-a X) B_old  (inverse map), series in a to order 3 (exact at the r-order used)
    rr, chi = sp.sqrt(2 * P), al + beta
    Bold = 1 + rr * eb * sp.cos(chi) + rr**2 * (c20 + c2c * sp.cos(2 * chi) + c2s * sp.sin(2 * chi))
    term, out = Bold, Bold
    for k in range(1, 4):
        term = sp.simplify(-a * X(term) / k)
        out = out + term
    out = sp.expand(sp.expand_trig(out.subs(P, sp.Symbol('rq', positive=True)**2 / 2)))
    rq = sp.Symbol('rq', positive=True)
    ser = sp.series(out, rq, 0, order_r + 1).removeO()
    return sp.simplify(sp.expand(ser.coeff(rq, order_r) - Bold.subs(P, rq**2 / 2).expand().series(rq, 0, order_r + 1).removeO().coeff(rq, order_r)))

def as_B2(d2):
    """write an r^2 change d2(al) (al = chi - beta) as (dB20, dB2c, dB2s) functions of beta (chi = al + beta)"""
    al, chi = sp.Symbol('al'), sp.Symbol('chi')
    e = sp.expand(sp.expand_trig(d2.subs(al, chi - beta)))
    d20 = sp.simplify(sp.integrate(e, (chi, 0, 2 * sp.pi)) / (2 * sp.pi))
    d2c = sp.simplify(sp.integrate(e * sp.cos(2 * chi), (chi, 0, 2 * sp.pi)) / sp.pi)
    d2s = sp.simplify(sp.integrate(e * sp.sin(2 * chi), (chi, 0, 2 * sp.pi)) / sp.pi)
    return d20, d2c, d2s

for m in (1, 3):
    d2 = lie_flow_change(m, 3, 2)
    d20, d2c, d2s = as_B2(d2)
    bsub = {beta: G0 * lam * ph}
    Eh = level3(B20, B2c, B2s, with_cubic=False)
    hom = [sp.expand(e - e.subs({B20: 0, B2c: 0, B2s: 0}).doit()) for e in Eh]
    vals = [sp.simplify(sp.expand(h.subs({B20: d20.subs(bsub), B2c: d2c.subs(bsub), B2s: d2s.subs(bsub)}).doit())) for h in hom]
    print('(3) m = %d relabeling: r^2 change of |B| (B20, B2c, B2s) =' % m, (d20, d2c, d2s),
          '; solves the homogeneous level-3 system:', all(v == 0 for v in vals), '; nonzero:', any(x != 0 for x in (d20, d2c, d2s)))
d1 = lie_flow_change(2, 2, 1)
al = sp.Symbol('al')
print('    m = 2 at order r^2: first-order (in a) change of |B| at order r =', sp.simplify(sp.diff(d1, a).subs(a, 0)),
      '(al = chi - beta; i.e. -etabar cos(chi - 2 beta), the second level-2 mode)')

# (4) formal solution space of the homogeneous level-3 system, Taylor series in phi
Eh = level3(B20, B2c, B2s, with_cubic=False)
hom = [sp.expand(e - e.subs({B20: 0, B2c: 0, B2s: 0}).doit()) for e in Eh]
comps = []
for e in hom:
    for k, v in fourier(e).items():
        comps.append(sp.expand(v))
for nmax in (8, 12, 16):
    cf = {nm: sp.symbols('%s0:%d' % (nm, nmax + 1)) for nm in ('p', 'q', 's')}
    ser = {B20: sum(cf['p'][j] * ph**j for j in range(nmax + 1)), B2c: sum(cf['q'][j] * ph**j for j in range(nmax + 1)),
           B2s: sum(cf['s'][j] * ph**j for j in range(nmax + 1))}
    eqs = []
    for c in comps:
        v = sp.expand(c.subs(ser).doit())
        for j in range(nmax - 1):          # orders where every derivative up to 2 is still exact
            eqs.append(v.coeff(ph, j))
    unknowns = list(cf['p']) + list(cf['q']) + list(cf['s'])
    Mx = sp.Matrix([[sp.expand(e).coeff(u) for u in unknowns] for e in eqs])
    Mx = Mx.subs({G0: sp.Rational(7, 5), lam: sp.Rational(-3, 4), eb: sp.Rational(5, 3)})
    ns = Mx.nullspace()
    low = [i for i, u in enumerate(unknowns) if int(re.sub(r'^[pqs]', '', str(u))) <= 3]
    proj = sp.Matrix([[v[i] for i in low] for v in ns]) if ns else sp.zeros(0, len(low))
    print('(4) Taylor order %d: unknowns %d, rank %d, nullity %d; rank of the solutions projected to the 4-jets: %d'
          % (nmax, len(unknowns), Mx.rank(), len(ns), proj.rank()))
