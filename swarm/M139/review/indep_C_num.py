"""Referee of M139: independent re-derivation of the relations of Theorem C (strain angle constant along u-orbits)
and of the top-degree (Newton) data of its Step 3, in sympy (the lane used lp.py and hand forms (E11g)-(E32g)).

Shell chart (x,y,z) = (chi, tau, psi):  g = dx^2/F + (m/F)(dx - F dy + F c dz)^2 + dz^2/m,
F = e^{2p(y,z)}, m = e^{2r(x,y,z)},  c = c0(y,z) + t(y,z) e^{-p}/m   (the hypothesis beta' = t alpha).
B = F d_x + d_y,  X = d_y,  N = d_z + c d_y.
Route: Ricci from Christoffel symbols; contractions with B, X, N; second-order jets of r in the basis
(D v, D w, D r_z, r_yy, r_yz, r_zz), D = d_y + F d_x, v = D r, w = r_y; the first-order relations are found as the
left kernel of the coefficient matrix (not prescribed); then 4x4 determinants as in indep_B.py.
Modes: gen (default), P0 (c0 = -p_z/p_y, the branch N_t(F) = 0), cubic (Theorem D (i): c = c0 + t e^{-p}/m + c2/m^2 + c3/m^3;
the top-degree data must be those of Theorem C), cubicP0 (the cubic on c0 = -p_z/p_y: Theorem D, case P = 0).
This variant evaluates the jets of p, c0, t at random rational values (after all total derivatives are taken),
keeping v, w, k, m symbolic, and compares the top-degree data with the formulas of Step 3 of Theorem C.
Run:  swarm/sw run M139 swarm/M139/review/indep_C_num.py [gen|P0] seed
"""
import sympy as sp
import pickle, sys, time

MODE = sys.argv[1] if len(sys.argv) > 1 else 'gen'
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
import random
random.seed(SEED)
t0 = time.time()
def tick(msg): print(msg, round(time.time() - t0, 1), 's'); sys.stdout.flush()
x, y, z = sp.symbols('x y z'); X3 = (x, y, z)
pf = sp.Function('p')(y, z); tf = sp.Function('t')(y, z); rf = sp.Function('r')(x, y, z)
if MODE in ('P0', 'cubicP0'):
    c0f = -sp.diff(pf, z) / sp.diff(pf, y)
else:
    c0f = sp.Function('c')(y, z)
F = sp.exp(2 * pf); m = sp.exp(2 * rf)
cc = c0f + tf * sp.exp(-pf) / m
c2f = sp.Function('c2')(y, z); c3f = sp.Function('c3')(y, z)
if MODE in ('cubic', 'cubicP0'):
    cc = cc + c2f / m**2 + c3f / m**3
# metric from the inverse metric [[F,1,0],[1,(1+m)/(Fm)+c^2 m, m c],[0, m c, m]] (det 1)
gi = sp.Matrix([[F, 1, 0], [1, (1 + m) / (F * m) + cc**2 * m, m * cc], [0, m * cc, m]])
g = sp.Matrix([[(1 + m) / F, -m, m * cc], [-m, F * m, -F * m * cc], [m * cc, -F * m * cc, 1 / m + F * m * cc**2]])
assert sp.simplify(g * gi - sp.eye(3)) == sp.zeros(3, 3)
Gam = [[[sp.expand(sum(gi[k, l] * (sp.diff(g[l, i], X3[j]) + sp.diff(g[l, j], X3[i]) - sp.diff(g[i, j], X3[l]))
                       for l in range(3)) / 2) for j in range(3)] for i in range(3)] for k in range(3)]
tick('Christoffel')
def ric(i, j):
    e = 0
    for k in range(3):
        e += sp.diff(Gam[k][i][j], X3[k]) - sp.diff(Gam[k][i][k], X3[j])
        for l in range(3):
            e += Gam[k][k][l] * Gam[l][i][j] - Gam[k][j][l] * Gam[l][i][k]
    return e
Ric = [[None] * 3 for _ in range(3)]
for i in range(3):
    for j in range(i, 3):
        Ric[i][j] = Ric[j][i] = ric(i, j)
tick('Ricci')
Bv = [F, 1, 0]; Xv = [0, 1, 0]; Nv = [0, cc, 1]
def R2(a, b): return sum(a[i] * b[j] * Ric[i][j] for i in range(3) for j in range(3))
comps = {'BB': R2(Bv, Bv), 'XN': R2(Xv, Nv), 'BN': R2(Bv, Nv), 'BX': R2(Bv, Xv), 'NN': R2(Nv, Nv), 'XX': R2(Xv, Xv)}

NJ = 6
P = {(i, j): sp.Symbol('p%d%d' % (i, j)) for i in range(NJ) for j in range(NJ - i)}
C0 = {(i, j): sp.Symbol('c%d%d' % (i, j)) for i in range(NJ) for j in range(NJ - i)}
TT = {(i, j): sp.Symbol('t%d%d' % (i, j)) for i in range(NJ) for j in range(NJ - i)}
C2 = {(i, j): sp.Symbol('d%d%d' % (i, j)) for i in range(NJ) for j in range(NJ - i)}
C3 = {(i, j): sp.Symbol('e%d%d' % (i, j)) for i in range(NJ) for j in range(NJ - i)}
rx, ry, rz = sp.symbols('rx ry rz')
rxx, rxy, rxz, ryy, ryz, rzz = sp.symbols('rxx rxy rxz ryy ryz rzz')
Ep, mm = sp.symbols('Ep m', positive=True)   # Ep = e^p (the lane's E is e^{-p}), m = e^{2r}
rsub = {(1, 0, 0): rx, (0, 1, 0): ry, (0, 0, 1): rz, (2, 0, 0): rxx, (1, 1, 0): rxy, (1, 0, 1): rxz,
        (0, 2, 0): ryy, (0, 1, 1): ryz, (0, 0, 2): rzz}
def tosym(e):
    reps = {}
    for d in e.atoms(sp.Derivative):
        fn = d.expr; cnt = [0, 0, 0]
        for v_, n_ in d.variable_count: cnt[X3.index(v_)] += n_
        if fn == rf: reps[d] = rsub[tuple(cnt)]
        elif fn == pf: reps[d] = P[(cnt[1], cnt[2])]
        elif fn == tf: reps[d] = TT[(cnt[1], cnt[2])]
        elif 'P0' not in MODE and fn == c0f: reps[d] = C0[(cnt[1], cnt[2])]
        elif fn == c2f: reps[d] = C2[(cnt[1], cnt[2])]
        elif fn == c3f: reps[d] = C3[(cnt[1], cnt[2])]
        else: raise ValueError(d)
    e = e.xreplace(reps)
    sb = {rf: sp.log(mm) / 2, pf: sp.log(Ep), tf: TT[(0, 0)]}
    if 'P0' not in MODE: sb[c0f] = C0[(0, 0)]
    sb[c2f] = C2[(0, 0)]; sb[c3f] = C3[(0, 0)]
    e = e.subs(sb)
    return sp.cancel(sp.expand(e))
Cm = {k_: tosym(v_) for k_, v_ in comps.items()}
tick('components in jets')
Cm['E32'] = sp.cancel(mm * Cm['NN'] - Cm['XX'] / (Ep**2 * mm))
# c and its first derivatives as jet expressions (needed for k = N r and the total derivative)
c_J = tosym(cc)
# basis of second-order jets: A1 = D v, A2 = D r_y, A3 = D r_z, A4 = r_yy, A5 = r_yz, A6 = r_zz; D = d_y + F d_x
A = sp.symbols('A1:7')
FF = Ep**2; Fy = 2 * FF * P[(1, 0)]
r_xy = (A[1] - A[3]) / FF
r_xz = (A[2] - A[4]) / FF
r_xx = ((A[0] - A[1] - Fy * rx) / FF - r_xy) / FF
Asub = {rxx: r_xx, rxy: r_xy, rxz: r_xz, ryy: A[3], ryz: A[4], rzz: A[5]}
rows = {}
for nm in ('BB', 'XN', 'BN', 'BX', 'E32', 'NN', 'XX'):
    e = sp.expand(sp.numer(sp.together(Cm[nm])).subs(Asub))
    rows[nm] = e
    print(nm, 'contains', [str(a_) for a_ in A if e.has(a_)])
tick('second jets in A-basis')
good = ['BB', 'XN', 'BN', 'BX', 'E32']
for nm in good:
    for a_ in A[3:]:
        assert sp.expand(sp.diff(rows[nm], a_)) == 0, (nm, a_)
Mco = sp.Matrix([[sp.diff(rows[nm], a_) for a_ in A[:3]] for nm in good])
# left kernel of the 5x3 matrix
ker = Mco.T.nullspace()
print('dimension of first-order relations among', good, ':', len(ker))
assert len(ker) == 2
L = []
for kv in ker:
    e = sum(kv[i] * rows[good[i]] for i in range(5))
    e = sp.expand(sp.numer(sp.together(e)))
    assert all(not e.has(a_) for a_ in A)
    L.append(e)
tick('first-order relations')
# total derivative D on jets (first-order jets of r and jets of p, c0, t)
def Dtot(e):
    res = sp.diff(e, rx) * (r_xy + FF * r_xx) + sp.diff(e, ry) * A[1] + sp.diff(e, rz) * A[2]
    res += sp.diff(e, mm) * 2 * mm * (ry + FF * rx) + sp.diff(e, Ep) * Ep * P[(1, 0)]
    for D_ in (P, C0, TT, C2, C3):
        for (i, j), sym in D_.items():
            if i + j < NJ - 1: res += sp.diff(e, sym) * D_[(i + 1, j)]
    return res
DL = [sp.expand(Dtot(e)) for e in L]
def rowvec(e):
    e = sp.expand(e)
    return [sp.diff(e, a_) for a_ in A[:3]] + [e.subs({a_: 0 for a_ in A})]
Ma = sp.Matrix([rowvec(rows['E32']), rowvec(DL[0]), rowvec(DL[1]), rowvec(rows['BN'])])
Mb = sp.Matrix([rowvec(rows['E32']), rowvec(DL[0]), rowvec(DL[1]), rowvec(rows['BX'])])
tick('rows')

# ---- random rational jets (all total derivatives are already taken)
def rnd():
    a = random.randint(-9, 9) or 1
    return sp.Rational(a, random.randint(1, 7))
jets = {}
for D_ in (P, C0, TT, C2, C3):
    for key, sym in D_.items(): jets[sym] = rnd()
jets[Ep] = sp.Rational(random.randint(2, 9), random.randint(1, 5))
Man = Ma.subs(jets); Mbn = Mb.subs(jets)
Za_J = Man.det(method='berkowitz'); Zb_J = Mbn.det(method='berkowitz')
tick('determinants')
v, w, k = sp.symbols('v w k')
cn = c_J.subs(jets)
FFn = FF.subs(jets)
fo = {rx: (v - w) / FFn, ry: w, rz: k - cn * w}
Lv = [sp.expand(sp.numer(sp.together(e.subs(jets).subs(fo)))) for e in L]
for e in Lv:
    assert all(sum(mon) <= 1 for mon in sp.Poly(e, w, k).monoms()), 'not linear in (w,k)'
sol = sp.solve(Lv, [w, k], dict=True)[0]
Wsol = sp.cancel(sol[w]); Ksol = sp.cancel(sol[k])
print('Delta (denominator of w) =', sp.factor(sp.denom(Wsol)))
def final(e):
    e = sp.together(e.subs(fo))
    e = sp.numer(e).subs({w: Wsol, k: Ksol})
    return sp.expand(sp.numer(sp.together(e)))
Za = final(Za_J); Zb = final(Zb_J)
tick('Za, Zb')
def top(Z):
    Pz = sp.Poly(Z, v, mm); degs = {}
    for (i, d), cf in Pz.terms(): degs[i] = max(degs.get(i, -10**9), d)
    return {i: (degs[i], Pz.coeff_monomial(v**i * mm**degs[i])) for i in degs}
ta, tb = top(Za), top(Zb)
# the lane's Step 3 (E = e^{-p}; P = p_z + c0 p_y, S = d_y c0 + 2P, T = 1 + t^2)
E_ = 1 / jets[Ep]; py_, pz_ = jets[P[(1, 0)]], jets[P[(0, 1)]]
if 'P0' in MODE:
    c0_ = -pz_ / py_
    c0y_ = -(jets[P[(1, 1)]] * py_ - pz_ * jets[P[(2, 0)]]) / py_**2
else:
    c0_, c0y_ = jets[C0[(0, 0)]], jets[C0[(1, 0)]]
t_ = jets[TT[(0, 0)]]; T_ = 1 + t_**2; P_ = pz_ + c0_ * py_; S_ = c0y_ + 2 * P_
J_ = pz_ * jets[P[(2, 0)]] - py_ * jets[P[(1, 1)]]
if 'P0' in MODE:
    # Theorem C, case P = 0: degrees [1,2,3,4] for both, coefficients up to a common monomial factor
    lane_a = {3: (1, -16 * t_ * E_**3 * T_**4 * py_**6), 2: (2, 36 * J_ * E_**2 * py_**4 * T_**4),
              1: (3, -24 * t_ * E_ * py_**2 * J_**2 * T_**3), 0: (4, 5 * J_**3 * T_**3)}
    lane_b = {3: (1, 16 * t_**2 * E_**3 * T_**4 * py_**6), 2: (2, -60 * t_ * J_ * E_**2 * py_**4 * T_**4),
              1: (3, 24 * (2 * t_**2 + 1) * E_ * py_**2 * J_**2 * T_**3), 0: (4, -11 * t_ * J_**3 * T_**3)}
else:
    lane_a = {3: (3, -16 * py_ * t_ * P_**2 * T_**3 * E_**4), 2: (5, -16 * t_ * S_ * E_**2 * T_**2 * P_**3),
              1: (6, 16 * E_ * S_**2 * T_**2 * P_**3), 0: (7, -4 * t_ * T_ * P_**3 * S_**3)}
    lane_b = {3: (4, 16 * t_ * E_**3 * P_**3 * T_**3), 2: (5, 8 * (3 * t_**2 + 1) * S_ * E_**2 * T_**2 * P_**3),
              1: (6, -36 * t_ * E_ * S_**2 * T_**2 * P_**3), 0: (7, 2 * (5 * t_**2 + 3) * T_ * P_**3 * S_**3)}
ok = True
def edge(Z):
    Pz = sp.Poly(Z, v, mm); M = max(i + d for (i, d) in Pz.monoms())
    return M, {i: (d, cf) for (i, d), cf in Pz.terms() if i + d == M}
for name, mine, lane, Z in (('Z_a', ta, lane_a, Za), ('Z_b', tb, lane_b, Zb)):
    Ml = max(i + lane[i][0] for i in lane)
    lane_edge = {i: lane[i] for i in lane if i + lane[i][0] == Ml}
    M, me = edge(Z)
    ratios = set(sp.nsimplify(me[i][1] / lane_edge[i][1]) for i in lane_edge) if set(me) == set(lane_edge) else {None}
    print(name, ': top total degree in (v,m): mine', M, 'lane', Ml, '| v-powers on the top edge: mine', sorted(me),
          'lane', sorted(lane_edge), '| ratios mine/lane:', ratios)
    ok &= set(me) == set(lane_edge) and len(ratios) == 1 and None not in ratios
    if 'cubic' not in MODE:
        shifts = set(mine[i][0] - lane[i][0] for i in lane)
        r2 = set(sp.nsimplify(mine[i][1] / lane[i][1]) for i in lane)
        print('   per v-power top m-degrees: mine', {i: mine[i][0] for i in sorted(mine)}, '| shift', shifts, '| ratios', r2)
        ok &= (len(shifts) == 1 and len(r2) == 1 and set(mine) == set(lane))
    else:
        print('   per v-power top m-degrees (mine):', {i: mine[i][0] for i in sorted(mine)})
print('Step 3 data of Theorem C reproduced (%s, seed %d):' % (MODE, SEED), ok)
assert ok
tick('total')
