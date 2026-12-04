"""Referee of M139: independent re-derivation of Lemma 4, Lemma 5 and the Newton-polygon data of Theorem B.

Engine: sympy (the lane used its own Laurent-polynomial code lp.py). Route: the Ricci tensor in coordinates from the
Christoffel symbols of the metric of Lemma 3, contracted with the vector fields B, X = B - F u, N (no orthonormal
frame, no hand forms); the two relations come from 4x4 determinants of the linear system for the second-order jets
(D v, D w, D k), not from solving for w, k first.

Metric (Lemma 3): g = dx^2/F + (m/F)(dx - f dy)^2 + dz^2/m,  F = e^{2p(y,z)}, f = e^{s(y,z)}, m = e^{2r(x,y,z)}.
Run:  swarm/sw run M139 swarm/M139/review/indep_B.py [pz0]   (under 1 min; pz0: the branch N(F) = 0 of Theorem B')
"""
import sympy as sp
import itertools, pickle, sys, time

t0 = time.time()
x, y, z = sp.symbols('x y z')
X = (x, y, z)
pf = sp.Function('p')(y, z)
sf = sp.Function('s')(y, z)
rf = sp.Function('r')(x, y, z)
F = sp.exp(2 * pf); f = sp.exp(sf); m = sp.exp(2 * rf)
g = sp.Matrix([[(1 + m) / F, -m * f / F, 0], [-m * f / F, m * f**2 / F, 0], [0, 0, 1 / m]])
gi = sp.simplify(g.inv())
# Christoffel symbols Gamma^k_ij
Gam = [[[sp.simplify(sum(gi[k, l] * (sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l]))
                         for l in range(3)) / 2) for j in range(3)] for i in range(3)] for k in range(3)]
def ric(i, j):
    e = 0
    for k in range(3):
        e += sp.diff(Gam[k][i][j], X[k]) - sp.diff(Gam[k][i][k], X[j])
        for l in range(3):
            e += Gam[k][k][l] * Gam[l][i][j] - Gam[k][j][l] * Gam[l][i][k]
    return e
Ric = [[ric(i, j) for j in range(3)] for i in range(3)]
print('Ricci done', round(time.time() - t0, 1), 's'); sys.stdout.flush()

# vector fields
Bv = [F, F / f, 0]; Xv = [0, F / f, 0]; Nv = [0, 0, 1]
def R2(a, b): return sum(a[i] * b[j] * Ric[i][j] for i in range(3) for j in range(3))
comps = {'BB': R2(Bv, Bv), 'XN': R2(Xv, Nv), 'BN': R2(Bv, Nv), 'BX': R2(Bv, Xv), 'NN': R2(Nv, Nv), 'XX': R2(Xv, Xv)}

# jet symbols
P = {}; S = {}
for i in range(5):
    for j in range(5 - i):
        P[(i, j)] = sp.Symbol('p%d%d' % (i, j)); S[(i, j)] = sp.Symbol('s%d%d' % (i, j))
rx, ry, rz = sp.symbols('rx ry rz')
rxx, rxy, rxz, ryy, ryz, rzz = sp.symbols('rxx rxy rxz ryy ryz rzz')
EE, ff, mm = sp.symbols('E f m', positive=True)   # E = e^p, f = e^s, m = e^{2r}
rsub = {(1, 0, 0): rx, (0, 1, 0): ry, (0, 0, 1): rz, (2, 0, 0): rxx, (1, 1, 0): rxy, (1, 0, 1): rxz,
        (0, 2, 0): ryy, (0, 1, 1): ryz, (0, 0, 2): rzz}
def tosym(e):
    reps = {}
    for d in e.atoms(sp.Derivative):
        fn = d.expr; cnt = [0, 0, 0]
        for v_, n_ in d.variable_count:
            cnt[X.index(v_)] += n_
        if fn == rf: reps[d] = rsub[tuple(cnt)]
        elif fn == pf: reps[d] = P[(cnt[1], cnt[2])]
        elif fn == sf: reps[d] = S[(cnt[1], cnt[2])]
        else: raise ValueError(d)
    e = e.xreplace(reps)
    e = e.subs({rf: sp.log(mm) / 2, pf: sp.log(EE), sf: sp.log(ff)})
    return sp.cancel(sp.expand(e))
C = {k_: tosym(v_) for k_, v_ in comps.items()}
PZ0 = len(sys.argv) > 1 and sys.argv[1] == 'pz0'   # Theorem B', branch N(F) = 0: all z-derivatives of p vanish
if PZ0:
    zp = {P[(i, j)]: 0 for (i, j) in P if j >= 1}
    C = {k_: sp.cancel(v_.subs(zp)) for k_, v_ in C.items()}
print('components converted', round(time.time() - t0, 1), 's'); sys.stdout.flush()
second = [rxx, rxy, rxz, ryy, ryz, rzz]
for k_ in C:
    print(k_, 'second-order jets present:', [str(s_) for s_ in second if C[k_].has(s_)])

# ---- Lemma 4: hand forms of the lane, in the lane's variables
v, w, k = sp.symbols('v w k')
py, pz, pyy, pyz, pzz = P[(1, 0)], P[(0, 1)], P[(2, 0)], P[(1, 1)], P[(0, 2)]
sy, sz, syy, syz, szz = S[(1, 0)], S[(0, 1)], S[(2, 0)], S[(1, 1)], S[(0, 2)]
q = ff**2 / EE**2
a = pyy - py * sy
half = sp.Rational(1, 2)
# second-order quantities in partial jets: D = d_y + f d_x
vJ = ry + ff * rx
Dk_J = ryz + ff * rxz
vy_J = ryy + ff * sy * rx + ff * rxy
Dv_J = ryy + 2 * ff * rxy + ff**2 * rxx + ff * sy * rx
hsub = {v: vJ, w: ry, k: rz}
H = {}
H['E11'] = ((a - 2 * py * w) / mm + 2 * py * v - 2 * v**2 + a + mm * q * (2 * pz * k + pz * sz - 2 * pz**2 + pzz)
            - half * mm**2 * q * sz**2).subs(hsub)
H['E23'] = (mm * ((py - 2 * v) * sz - half * syz) + py * k - pz * w + py * sz - pyz).subs(hsub)
H['E13'] = Dk_J - ((py - 2 * v) * k + (pz - 2 * sz) * v + sz * w + pyz - half * syz).subs(hsub)
H['E12'] = vy_J - ((2 * w + sy - py) * v - py * w + mm**2 * q * (-pz * sz + 2 * k * sz + sz**2 + half * szz)).subs(hsub)
H['E32'] = Dv_J - (sy * v + half * (1 + 1 / mm) * a - half * mm * q * (pzz - pz * sz) + half * mm**2 * q * sz**2).subs(hsub)
# |X|^2 = F m, |N|^2 = 1/m: E32 is Ric(e3,e3) - Ric(e2,e2) = m Ric(N,N) - Ric(X,X)/(F m)
target = {'E11': C['BB'], 'E23': C['XN'], 'E13': C['BN'], 'E12': C['BX'],
          'E32': sp.cancel(mm * C['NN'] - C['XX'] / (EE**2 * mm))}
jetvars = [rx, ry, rz] + second
for nm in H:
    if PZ0: break
    ratio = sp.cancel(sp.expand(H[nm]) / target[nm])
    free = not any(ratio.has(s_) for s_ in jetvars)
    print('Lemma 4', nm, ': hand form / Ricci component =', ratio, '| free of r-jets:', free)
    assert free and ratio != 0
print('Lemma 4 verified', round(time.time() - t0, 1), 's'); sys.stdout.flush()

# ---- second-order jets in the basis A1 = D v, A2 = D w, A3 = D k, A4 = r_yy, A5 = r_yz, A6 = r_zz
A1, A2, A3, A4, A5, A6 = sp.symbols('A1:7')
fy = ff * sy
r_xy = (A2 - A4) / ff
r_xz = (A3 - A5) / ff
r_xx = (A1 - A2 - fy * rx - (A2 - A4)) / ff**2
Asub = {rxx: r_xx, rxy: r_xy, rxz: r_xz, ryy: A4, ryz: A5, rzz: A6}
assert sp.simplify(Dv_J.subs(Asub) - A1) == 0 and sp.simplify(Dk_J.subs(Asub) - A3) == 0
# total derivative D = d_y + f d_x on jets (first-order jets of r; jets of p, s; E, f, m)
def Dtot(e):
    res = 0
    res += sp.diff(e, rx) * (r_xy + ff * r_xx)     # D r_x
    res += sp.diff(e, ry) * A2                      # D r_y
    res += sp.diff(e, rz) * A3                      # D r_z
    res += sp.diff(e, mm) * 2 * mm * (ry + ff * rx)  # D m = 2 m D r
    res += sp.diff(e, EE) * EE * py                  # D E = E p_y
    res += sp.diff(e, ff) * ff * sy                  # D f = f s_y
    for (i, j), sym in P.items():
        if i + j < 4 and not (PZ0 and j >= 1): res += sp.diff(e, sym) * P[(i + 1, j)]
    for (i, j), sym in S.items():
        if i + j < 4: res += sp.diff(e, sym) * S[(i + 1, j)]
    return res
Q1 = sp.numer(sp.together(C['BB'])); Q2 = sp.numer(sp.together(C['XN']))
eqs = {'DQ1': Dtot(Q1), 'DQ2': Dtot(Q2),
       'E32': sp.numer(sp.together(target['E32'])).subs(Asub),
       'E13': sp.numer(sp.together(C['BN'])).subs(Asub),
       'E12': sp.numer(sp.together(C['BX'])).subs(Asub)}
rows = {}
for nm, e in eqs.items():
    e = sp.expand(e)
    for A_ in (A4, A5, A6):
        cA = sp.simplify(sp.diff(e, A_))
        assert cA == 0, (nm, A_, cA)
    coeffs = [sp.expand(sp.diff(e, A_)) for A_ in (A1, A2, A3)]
    rest = sp.expand(e.subs({A1: 0, A2: 0, A3: 0}))
    rows[nm] = coeffs + [rest]
print('linear system in (Dv, Dw, Dk) built', round(time.time() - t0, 1), 's'); sys.stdout.flush()
Ma = sp.Matrix([rows[n] for n in ('E32', 'DQ1', 'DQ2', 'E13')])
Mb = sp.Matrix([rows[n] for n in ('E32', 'DQ1', 'DQ2', 'E12')])
Za_J = Ma.det(method='berkowitz')
Zb_J = Mb.det(method='berkowitz')
print('determinants done', round(time.time() - t0, 1), 's'); sys.stdout.flush()

# ---- solve the two first-order relations for (w, k) at given (v, m): r_y = w, r_z = k, r_x = (v - w)/f
fo = {rx: (v - w) / ff, ry: w, rz: k}
Q1v = sp.expand(sp.numer(sp.together(Q1.subs(fo))))
Q2v = sp.expand(sp.numer(sp.together(Q2.subs(fo))))
for Qv in (Q1v, Q2v):
    pw = sp.Poly(Qv, w, k)
    assert all(sum(mon) <= 1 for mon in pw.monoms()), 'not linear in (w,k)'
sol = sp.solve([Q1v, Q2v], [w, k], dict=True)[0]
Wsol = sp.factor(sol[w]); Ksol = sp.factor(sol[k])
den = sp.factor(sp.denom(sp.together(Wsol)))
print('w = W/Delta with Delta (up to factor) =', den)
def final(e):
    e = e.subs(fo).subs({w: Wsol, k: Ksol})
    return sp.expand(sp.numer(sp.together(e)))
Za = final(Za_J); Zb = final(Zb_J)
print('Za, Zb formed', round(time.time() - t0, 1), 's'); sys.stdout.flush()
pickle.dump({'Za': Za, 'Zb': Zb, 'W': Wsol, 'K': Ksol}, open('/tmp/claude-1000/s/095860134357/scratchpad/indepB%s.pkl' % ('_pz0' if PZ0 else ''), 'wb'))

def newton(Z, name):
    Pz = sp.Poly(Z, v)
    print(name, ': degree in v =', Pz.degree())
    out = []
    for (i,), c in sorted(Pz.terms(), reverse=True):
        pc = sp.Poly(c, mm)
        dmax = pc.degree(); dmin = min(mon[0] for mon in pc.monoms())
        lead = sp.factor(pc.coeff_monomial(mm**dmax))
        out.append((i, dmax, dmin, lead))
        print('   v^%d: m-degrees %d..%d, top coefficient %s' % (i, dmax, dmin, lead))
    return out
na = newton(Za, 'Z_a'); nb = newton(Zb, 'Z_b')
pickle.dump({'na': na, 'nb': nb}, open('/tmp/claude-1000/s/095860134357/scratchpad/indepB_newton%s.pkl' % ('_pz0' if PZ0 else ''), 'wb'))
print('total', round(time.time() - t0, 1), 's')
