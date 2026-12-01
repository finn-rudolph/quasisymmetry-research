"""Exact test on helically symmetric harmonic fields (task 5).

chi = (5/4) [ z + e1 * Im( e^{-ikz} e^{i phi} u(k r) ) ],  k = 1, r0 = 3/4, e1 = r0^2 k/(1 + r0^2 k^2),
u any solution of the modified Bessel equation of order 1 (u = a I_1 + b K_1), normalised u(k r0) = 1,
rho := u'(k r0) a free parameter.  The helix r = r0, phi = k z is a field line with |B| = 1 (exactly), and the
field is helically symmetric, hence H = h(F,G), W = w(F,G) exactly.  Everything is exact in Q(i)(rho).

Checks: (a) Stage 1 of hier.py (F,G,H to degree 3, W to degree 2, P3, P4) against the exact Taylor coefficients in
the normal plane at s = 0; (b) Taylor coefficients of h, w of the exact field, relations (D); (c) level 2 (L2) and
the ring polynomials mine/{c,C3,O,w11,e03,e12}.txt: c = Kb^2 C, O = O_exact, C3 = w11 = e03 = e12 = 0,
identically in rho.
"""
import os, sys, time
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ_I

T0 = time.time()
def log(*a):
    print(f"[{time.time()-T0:6.1f}s]", *a, flush=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

I = sp.I
k = sp.Integer(1); r0 = sp.Rational(3, 4); t0 = k * r0
N = 7
P, X, Y, Z, rho = ring('X,Y,Z,rho', QQ_I)
iu = P(QQ_I(0, 1))
def deg(m): return m[0] + m[1] + m[2]
def tr(p, n): return P({m: c for m, c in p.items() if deg(m) <= n})
def cj(p): return P({m: QQ_I(c.x, -c.y) for m, c in p.items()})
def q(x): return QQ_I(sp.Rational(x).p, 0) / QQ_I(sp.Rational(x).q, 0)

# Bessel derivatives: u^(j)(t) = a_j(t) u + b_j(t) u'
tt = sp.Symbol('t')
a, b = [sp.Integer(1)], [sp.Integer(0)]
a.append(sp.Integer(0)); b.append(sp.Integer(1))
for j in range(1, N + 1):
    aj, bj = a[j], b[j]
    a.append(sp.simplify(sp.diff(aj, tt) + bj * (1 + 1 / tt**2)))
    b.append(sp.simplify(aj + sp.diff(bj, tt) - bj / tt))
U = [q(a[j].subs(tt, t0)) + q(b[j].subs(tt, t0)) * rho for j in range(N + 1)]

w = (q(2 * r0) * X + X**2 + Y**2) * q(1 / r0**2)
def binser(alpha):
    out, wp = P.zero, P.one
    for j in range(N + 1):
        out += q(sp.binomial(alpha, j)) * wp
        wp = tr(wp * w, N)
    return tr(out, N)
r = q(r0) * binser(sp.Rational(1, 2))
rinv = q(1 / r0) * binser(sp.Rational(-1, 2))
delta = r - q(r0)
uk = P.zero; dp = P.one
for j in range(N + 1):
    uk += U[j] * q(k**j / sp.factorial(j)) * dp
    dp = tr(dp * delta, N)
f = tr(tr((q(r0) + X + iu * Y) * rinv, N) * uk, N)          # e^{i phi} u(k r)
E = P.zero; zp = P.one
for j in range(N + 1):
    E += q(1 / sp.factorial(j)) * QQ_I(0, -1)**j * q(k**j) * zp
    zp = tr(zp * Z, N)
fe = tr(f * E, N)
e1 = r0**2 * k / (1 + r0**2 * k**2)
imfe = (fe - cj(fe)) * QQ_I(0, -1) / 2   # Im
chi = (Z + q(e1) * imfe) * q(sp.Rational(5, 4))
for m, c in chi.items():
    assert c.y == 0
dX = lambda p: p.diff(X); dY = lambda p: p.diff(Y); dZ = lambda p: p.diff(Z)
lap = dX(dX(chi)) + dY(dY(chi)) + dZ(dZ(chi))
assert tr(lap, N - 2) == 0
log('chi harmonic to degree', N - 2)
gc = [dX(chi), dY(chi), dZ(chi)]
def dot(u_, v_, n): return tr(u_[0] * v_[0] + u_[1] * v_[1] + u_[2] * v_[2], n)
def grad(p): return [dX(p), dY(p), dZ(p)]
F = dot(gc, gc, N - 1)
G = dot(gc, grad(F), N - 2)
H = dot(gc, grad(G), N - 3)
gF, gG = grad(F), grad(G)
def det3(A, B, C, n):
    return tr(A[0] * (B[1] * C[2] - B[2] * C[1]) - A[1] * (B[0] * C[2] - B[2] * C[0]) + A[2] * (B[0] * C[1] - B[1] * C[0]), n)
W = det3(gF, gG, gc, N - 3)
log('Cartesian F,G,H,W done')

# helix and Frenet frame at s = 0
s = sp.Symbol('s')
sp_ = sp.sqrt(1 + r0**2 * k**2)
zeta_ = s / sp_
gam = sp.Matrix([r0 * sp.cos(k * zeta_), r0 * sp.sin(k * zeta_), zeta_])
d1, d2, d3 = [gam.diff(s, j).subs(s, 0) for j in (1, 2, 3)]
Tv = sp.simplify(d1); kap = sp.simplify(d2.norm()); nv = sp.simplify(d2 / kap); mv = Tv.cross(nv)
tau = sp.simplify(d1.cross(d2).dot(d3) / kap**2)
log('T =', list(Tv), ' n =', list(nv), ' m =', list(mv), ' kappa =', kap, ' tau =', tau)
assert sp.simplify(Tv.norm() - 1) == 0
# grad chi at base point == T
def c0(p): return P({m: c for m, c in p.items() if deg(m) == 0})
assert [c0(gc[i]) for i in range(3)] == [P(q(Tv[i])) for i in range(3)]
assert c0(F) == P.one, c0(F)

# restrict to the normal plane at s=0 and pass to (zeta, zetab)
zz, zzb, Rh = sp.symbols('zz zzb rho')
y1 = (zz + zzb) / 2; y2 = (zz - zzb) / (2 * I)
XYZ = [nv[i] * y1 + mv[i] * y2 for i in range(3)]
def slice_(p, n):
    e = p.as_expr()
    e = e.subs({sp.Symbol('X'): XYZ[0], sp.Symbol('Y'): XYZ[1], sp.Symbol('Z'): XYZ[2]}, simultaneous=True)
    e = sp.expand(e)
    pz = sp.Poly(e, zz, zzb)
    return {mm: sp.expand(c) for mm, c in pz.terms() if sum(mm) <= n}
chiS = slice_(chi, 4); FS = slice_(F, 3); GS = slice_(G, 3); HS = slice_(H, 3); WS = slice_(W, 2)
def cf(d, a_, b_): return d.get((a_, b_), sp.Integer(0))
assert cf(chiS, 1, 0) == 0 and cf(chiS, 0, 1) == 0 and cf(chiS, 1, 1) == 0 and cf(chiS, 0, 0) == 0
Qv, Cv, Ov = 2 * cf(chiS, 0, 2), 2 * cf(chiS, 0, 3), 2 * cf(chiS, 0, 4)
cc = lambda e: sp.expand(e.subs(I, -I))
assert sp.expand(cf(chiS, 2, 0) - cc(Qv) / 2) == 0
log('Q =', Qv, ' C =', Cv, ' O =', Ov)

# jets at s = 0: weight-n quantities rotate as e^{i n Theta}, Theta' = tau, Theta(0) = 0
jet = {}
for j in range(12):
    w_ = (I * tau)**j
    for base, val, n_ in [('K', kap, 1), ('Q', Qv, 2), ('C', Cv, 3), ('O', Ov, 4)]:
        jet[f'{base}{j}'] = sp.expand((I * n_ * tau)**j * val)
        jet[f'{base}b{j}'] = cc(jet[f'{base}{j}'])

import hier  # stage 1 + 2 (prints its own log)
def free_eval(p, n):
    e = p.as_expr()
    sub = {sp.Symbol(nm): v for nm, v in jet.items()}
    sub[sp.Symbol('Iu')] = I
    sub[sp.Symbol('z')] = zz; sub[sp.Symbol('zb')] = zzb
    e = sp.expand(e.xreplace(sub))
    pz = sp.Poly(e, zz, zzb)
    return {mm: sp.expand(c) for mm, c in pz.terms() if sum(mm) <= n}
def same(d1_, d2_):
    keys = set(d1_) | set(d2_)
    return all(sp.expand(d1_.get(kk, 0) - d2_.get(kk, 0)) == 0 for kk in keys)
chi_free = {}
for part in [hier.chi2, hier.P3, hier.chi3h, hier.P4, hier.chi4h]:
    for kk, v in free_eval(part, 4).items():
        chi_free[kk] = sp.expand(chi_free.get(kk, 0) + v)
log('(a) chi (P3, P4 incl.) == exact:', same(chi_free, {kk: v for kk, v in chiS.items() if sum(kk) >= 2}))
log('(a) F == exact:', same(free_eval(hier.F, 3), FS))
log('(a) G == exact:', same(free_eval(hier.Gf, 3), GS))
log('(a) H == exact:', same(free_eval(hier.H, 3), HS))
log('(a) W == exact:', same(free_eval(hier.W, 2), WS))

# (b) Taylor coefficients of h and w
Xs = dict(FS); Xs[(0, 0)] = Xs.get((0, 0), 0) - 1
def todict(e, n):
    pz = sp.Poly(sp.expand(e), zz, zzb)
    return {mm: c for mm, c in pz.terms() if sum(mm) <= n}
Xe = sum(c * zz**mm[0] * zzb**mm[1] for mm, c in Xs.items())
Ge = sum(c * zz**mm[0] * zzb**mm[1] for mm, c in GS.items())
def trunc_e(e, n): return sum(c * zz**mm[0] * zzb**mm[1] for mm, c in todict(e, n).items())
hc = {(i, j): sp.Symbol(f'h{i}{j}') for i in range(4) for j in range(4) if 1 <= i + j <= 3}
wc = {(i, j): sp.Symbol(f'w{i}{j}') for i in range(3) for j in range(3) if i + j <= 2}
hser = trunc_e(sum(v * Xe**i * Ge**j for (i, j), v in hc.items()), 3)
wser = trunc_e(sum(v * Xe**i * Ge**j for (i, j), v in wc.items()), 2)
He = sum(c * zz**mm[0] * zzb**mm[1] for mm, c in HS.items())
We = sum(c * zz**mm[0] * zzb**mm[1] for mm, c in WS.items())
eqs_h = list(todict(hser - He, 3).values())
eqs_w = list(todict(wser - We, 2).values())
solh = sp.solve(eqs_h, list(hc.values()), dict=True); solw = sp.solve(eqs_w, list(wc.values()), dict=True)
assert len(solh) == 1 and len(solw) == 1
solh, solw = solh[0], solw[0]
assert all(sp.simplify(sp.expand(e.subs(solh))) == 0 for e in eqs_h)
hv = {kk: sp.factor(solh[v]) for kk, v in hc.items()}
wv = {kk: sp.factor(solw[v]) for kk, v in wc.items()}
for kk in hv: assert sp.simplify(hv[kk] - cc(hv[kk])) == 0   # real
hF = hv[(1, 0)]; hG = hv[(0, 1)]; hFF = 2 * hv[(2, 0)]; hFG = hv[(1, 1)]; hGG = 2 * hv[(0, 2)]
hFFF = 6 * hv[(3, 0)]; hFFG = 2 * hv[(2, 1)]; hFGG = 2 * hv[(1, 2)]; hGGG = 6 * hv[(0, 3)]
w0 = wv[(0, 0)]
omF = wv[(1, 0)] / w0; omG = wv[(0, 1)] / w0
lFF = 2 * wv[(2, 0)] / w0 - omF**2; lFG = wv[(1, 1)] / w0 - omF * omG; lGG = 2 * wv[(0, 2)] / w0 - omG**2
z0 = lambda e: sp.cancel(sp.together(e)) == 0
log('(b) hF =', sp.factor(hF), '  w0 =', sp.factor(w0))
log('(b) relations (D): hG=0', z0(hG), ' hFG=hF omG', z0(hFG - hF * omG), ' hGG=omF', z0(hGG - omF),
    ' hFFG', z0(hFFG - (hFF * omG + 2 * hF * lFG)), ' hFGG', z0(hFGG - (lFF + hFG * omG + hF * lGG)),
    ' hGGG', z0(hGGG - (2 * lFG + hGG * omG)))

# (c) level 2 and the ring polynomials
K0 = kap; gv = sp.expand(jet['K1'] + 2 * kap * Qv); gbv = cc(gv)
log('(c) L2: g\' = i tau g == hF K - 2 gb Q:', z0(I * tau * gv - (hF * K0 - 2 * gbv * Qv)))
log('(c) w0 == 2i(K gb - Kb g):', z0(w0 - 2 * I * (K0 * gbv - K0 * gv)))
ringval = {'K0': K0, 'Kb0': K0, 'g': gv, 'gb': gbv, 'u': 1 / K0, 'ub': 1 / K0, 'Iu': I,
           'hF': hF, 'hFF': hFF, 'hFFF': hFFF, 'omF': omF, 'omG': omG, 'lFF': lFF, 'lFG': lFG, 'lGG': lGG}
for j in range(12):
    ringval[f'Q{j}'] = jet[f'Q{j}']; ringval[f'Qb{j}'] = jet[f'Qb{j}']
def ev(name):
    with open(os.path.join(HERE, 'mine', name + '.txt')) as fh:
        e = sp.sympify(fh.read().strip(), locals={nm: sp.Symbol(nm) for nm in list(ringval) + ['Iu']})
    return e.xreplace({sp.Symbol(nm): v for nm, v in ringval.items()})
log('(c) c == Kb^2 C_exact:', z0(ev('c') - K0**2 * Cv))
log('(c) C3 == 0:', z0(ev('C3')))
log('(c) O == O_exact:', z0(ev('O') - Ov))
log('(c) w11 == 0:', z0(ev('w11')))
log('(c) e03 == 0:', z0(ev('e03')))
log('(c) e12 == 0:', z0(ev('e12')))
log('done')
