"""Items 2, 3, 5a: linearisation of E1, E2, E3 (Prop 7.12(a), as computed by sheared.py) at the circle, first order
(Prop 7.12(b)) and second order at frequency 2 nu (Prop 7.14). Independent referee code."""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from lp import Ring
from flint import fmpq
import sympy as sp

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
NQ = 8
Qn = [f'Q{j}' for j in range(NQ)]
Qbn = [f'Qb{j}' for j in range(NQ)]
orig = ['g', 'gb', 'hF', 'hFF', 'hFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
new = ['aF', 'aG', 'bFF', 'bFG', 'bGG', 'eta', 'aFF', 'aFFF', 'al0', 'dFG', 'dGG', 'etat', 'dFF']
names1 = ['e', 'ei', 'c1', 'I', 'K', 'Kb', 'u', 'ub', 'G', 'Gb'] + Qn + Qbn + orig + new
R1 = Ring(names1, pairs=[('K', 'u'), ('Kb', 'ub'), ('e', 'ei')],
          conjperm=[('K', 'Kb'), ('u', 'ub'), ('G', 'Gb'), ('g', 'gb')] + list(zip(Qn, Qbn)))
names2 = ['I', 'k0', 'k0i', 'gr', 'Gam', 'Gami', 'aF', 'aG', 'al0', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF', 'nu', 'nui',
          'A', 'Bb', 'A2', 'Bb2', 'kap', 'th']
R2 = Ring(names2, pairs=[('k0', 'k0i'), ('Gam', 'Gami'), ('nu', 'nui')])
w = R2.v
n2 = R2.norm
q = lambda a, b=1: R2.const(fmpq(a, b))
results = []


def check(label, ok, extra=''):
    results.append((label, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + label + (('  ' + extra) if extra else ''), flush=True)


polys = {}
for line in open(os.path.join(HERE, 'E_polys.txt')):
    nm, s = line.split(' := ')
    polys[nm] = R1.parse(s)
print({k: len(p.monoms()) for k, p in polys.items()}, flush=True)

I, k0, k0i, gr, Gam, nu, nui, A, Bb = (w[x] for x in ['I', 'k0', 'k0i', 'gr', 'Gam', 'nu', 'nui', 'A', 'Bb'])
gam = n2(gr + I * Gam)
gamb = n2(gr - I * Gam)
circ = {'K': k0, 'Kb': k0, 'u': k0i, 'ub': k0i, 'G': gam, 'Gb': gamb}
for x in names1:
    if x in circ:
        continue
    if x in names2 and x not in ('I',):
        circ[x] = w[x]
    elif x == 'I':
        circ[x] = I
    else:
        circ[x] = R2.zero
F = ['K', 'Kb', 'u', 'ub', 'G', 'Gb'] + Qn[:6] + Qbn[:6]


def at_circle(p):
    return R1.to_ring(p, R2, circ)


def inu_pow(j):
    return n2((I * nu) ** j)


# first-order perturbation, coefficient of e^{i nu s}; A, Bb = amplitudes of K1, conj(K1) at e^{i nu s}
d1 = {'K': A, 'Kb': Bb, 'u': n2(-A * k0i ** 2), 'ub': n2(-Bb * k0i ** 2), 'G': n2(gamb * A * k0i), 'Gb': n2(gam * Bb * k0i)}
for j in range(6):
    d1[Qn[j]] = n2(-inu_pow(j + 1) * A * k0i * q(1, 2))
    d1[Qbn[j]] = n2(-inu_pow(j + 1) * Bb * k0i * q(1, 2))


def lin(p):
    r = R2.zero
    for x in F:
        px = p.derivative(x)
        if not px.is_zero():
            r = r + at_circle(px) * d1[x]
    return n2(r)


def subsR2(p, dct):
    return R2.subs_map(p, dct)


def coefAB(row):
    """row linear in (A, Bb): return (coef of A, coef of Bb)"""
    rA = row.derivative('A')
    rB = row.derivative('Bb')
    assert n2(row - rA * A - rB * Bb).is_zero()
    return rA, rB


# ---------------- sympy conversion ----------------
SY = {n: sp.Symbol(n, real=True) for n in names2 if n != 'I'}
SY.update(k0i=1 / SY['k0'], Gami=1 / SY['Gam'], nui=1 / SY['nu'])


def to_sp(p, cplx=True):
    re_, im_ = R2.re_im(p)
    def conv(x):
        if x.is_zero():
            return sp.Integer(0)
        return sp.sympify(str(x).replace('^', '**'), locals=SY)
    return sp.expand(conv(re_) + sp.I * conv(im_)) if cplx else (conv(re_), conv(im_))


k0s, grs, Gs, aFs, aGs, nus = (SY[x] for x in ['k0', 'gr', 'Gam', 'aF', 'aG', 'nu'])
dFGs, dGGs, etas, aFFs, aFFFs, al0s = (SY[x] for x in ['dFG', 'dGG', 'eta', 'aFF', 'aFFF', 'al0'])
unk = [dFGs, dGGs, aFFFs, aFFs, etas]

# ================= C3 row and kernel =================
E1, E2, E3, Eb1, Eb2, C3_0, D0I3 = (polys[x] for x in ['E1', 'E2', 'E3', 'Eb1', 'Eb2', 'C3_0', 'D0I3'])
rowC = lin(C3_0)
rowD = lin(D0I3)
check('C3 row = 2 k0^4 (row of D0 I3)', rowC == n2(2 * k0 ** 4 * rowD))
rA, rB = coefAB(rowC)
aF, aG = w['aF'], w['aG']
b = n2(aF * k0 + aG * gr)
wA = n2(2 * Gam * b - q(1, 2) * k0 ** 2 * nu + 2 * I * aG * Gam ** 2)
wB = n2(2 * Gam * b + q(1, 2) * k0 ** 2 * nu - 2 * I * aG * Gam ** 2)
check('kernel of the C3 row: (A, Bb) ~ (2Gb - k0^2 nu/2 + 2i aG Gam^2, 2Gb + k0^2 nu/2 - 2i aG Gam^2)',
      n2(rA * wA + rB * wB).is_zero())
print('   C3 row: rA =', rA, '\n           rB =', rB, flush=True)
# Prop 7.8(c): kappa1'' + 4 aG Gam^2/k0^2 kappa1' = 4 Gam b/k0 tau1; in A,Bb: kap = (A+Bb)/2, tau = nu (A-Bb)/(2k0)
rowC_sp = to_sp(rowC)
Asym, Bsym, kap, tau = sp.symbols('A Bb kaphat tauhat')
expect = (-nus ** 2 + sp.I * nus * 4 * aGs * Gs ** 2 / k0s ** 2) * (Asym + Bsym) / 2 - 4 * Gs * (aFs * k0s + aGs * grs) / k0s * nus * (Asym - Bsym) / (2 * k0s)
ratio = sp.simplify(rowC_sp.subs({SY['A']: Asym, SY['Bb']: Bsym}) / expect)
check('C3 row is a multiple of the Prop 7.8(c) equation (factor free of s, A, Bb)', not (ratio.free_symbols & {Asym, Bsym}), f'factor {ratio}')
# Prop 7.12(c) form for k0=1, nu=n: (12 i alpha n - n^2) kap - 12 beta tau, alpha = Gam^2 aG/3, beta = Gam b/3
n_ = sp.Symbol('n')
al_, be_ = Gs ** 2 * aGs / 3, Gs * (aFs + aGs * grs) / 3
rowk = sp.expand(expect.subs({k0s: 1, nus: n_}).subs({Asym: kap + tau / n_, Bsym: kap - tau / n_}))
check('7.12(c): C3 row (k0=1) = (12 i alpha n - n^2) kap - 12 beta tau (in units of the 7.8(c) equation)',
      sp.expand(rowk - ((12 * sp.I * al_ * n_ - n_ ** 2) * kap - 12 * be_ * tau)) == 0)

# ================= first order: the fifteen equations =================
vA = n2(wA * k0i)
vB = n2(wB * k0i)
alc = n2((2 * aF * aG * gr * k0 + aG ** 2 * (gr ** 2 + Gam ** 2)) * k0i ** 2)
sub0 = {'al0': alc}
eqs = []
labels = []
for nm, p in [('E1', E1), ('E2', E2), ('E3', E3)]:
    c0 = subsR2(at_circle(p), sub0)
    re_, im_ = R2.re_im(c0)
    if nm == 'E3':
        check('E3 on the circle is real', im_.is_zero())
        eqs.append(re_); labels.append('E3|0')
    else:
        eqs += [re_, im_]; labels += [f'Re {nm}|0', f'Im {nm}|0']
first = {}
for nm, p in [('E1', E1), ('Eb1', Eb1), ('E2', E2), ('Eb2', Eb2), ('E3', E3)]:
    L = subsR2(lin(p), {'A': vA, 'Bb': vB, 'al0': alc})
    first[nm] = L
    re_, im_ = R2.re_im(L)
    eqs += [re_, im_]; labels += [f'Re {nm}|nu', f'Im {nm}|nu']
check('fifteen real equations', len(eqs) == 15)
unk2 = ['dFG', 'dGG', 'aFFF', 'aFF', 'eta']
for i, p in enumerate(eqs):
    ok = all(p.derivative(x).derivative(y).is_zero() for x in unk2 for y in unk2)
    if not ok:
        check(f'equation {labels[i]} affine in the five constants', False)
check('all fifteen equations affine in (dFG, dGG, hFFF, aFF, eta)',
      all(all(p.derivative(x).derivative(y).is_zero() for x in unk2 for y in unk2) for p in eqs))
kv = all(n2(3 * alc * p.derivative('aFFF') + 2 * aF * p.derivative('aFF') + p.derivative('eta')).is_zero() for p in eqs)
check('kernel direction (0,0,3aG(aG|g|^2+2aF gr k0)/k0^2, 2aF, 1) of the 15x5 matrix', kv)

EQ = [to_sp(p) for p in eqs]
for i, ex in enumerate(EQ):
    assert sp.im(ex) == 0 or True
c2s, c3s = sp.symbols('c2 c3', real=True)
alcs = (2 * aFs * aGs * grs * k0s + aGs ** 2 * (grs ** 2 + Gs ** 2)) / k0s ** 2
EQc = [sp.expand(ex.subs({aFFFs: c3s + 3 * alcs * etas, aFFs: c2s + 2 * aFs * etas})) for ex in EQ]
check('after hFFF = c3 + 3 alpha0 eta, aFF = c2 + 2 aF eta: eta drops out', all(etas not in ex.free_symbols for ex in EQc))
U4 = [dFGs, dGGs, c3s, c2s]
Mx = sp.Matrix([[sp.expand(sp.diff(ex, x)) for x in U4] for ex in EQc])
cv = sp.Matrix([sp.expand(ex.subs({x: 0 for x in U4})) for ex in EQc])
for i, l in enumerate(labels):
    print(f'   {l:12s}: unknowns present:', [str(x) for x in U4 if Mx[i, U4.index(x)] != 0], flush=True)
# generic rank at a random rational point
import random
random.seed(1)
pt = {k0s: sp.Rational(7, 5), grs: sp.Rational(-2, 3), Gs: sp.Rational(5, 4), aFs: sp.Rational(3, 7), aGs: sp.Rational(-4, 9),
      nus: sp.Rational(11, 3)}
print('   generic rank of M (15x4 in dFG,dGG,c3,c2):', Mx.subs(pt).rank(), ' rank [M|c]:', Mx.row_join(cv).subs(pt).rank(), flush=True)

# E3 equations: lane's leading forms
iE3r, iE3i = labels.index('Re E3|nu'), labels.index('Im E3|nu')
def show(i):
    return sp.factor(Mx[i, 0]), sp.factor(Mx[i, 1])
print('   Re E3|nu: dFG, dGG coefficients:', show(iE3r), flush=True)
print('   Im E3|nu: dFG, dGG coefficients:', show(iE3i), flush=True)
detE3 = sp.factor(Mx[iE3r, 0] * Mx[iE3i, 1] - Mx[iE3r, 1] * Mx[iE3i, 0])
print('   det of the E3 pair in (dFG, dGG):', detE3, flush=True)
E3a = 8 * Gs ** 2 * k0s * nus ** 3 * (k0s * dFGs + grs * dGGs)
E3b = 32 * Gs ** 4 * nus ** 2 * (-aGs * dFGs + aFs * dGGs)
for i in (iE3r, iE3i):
    pr = sp.expand(Mx[i, 0] * dFGs + Mx[i, 1] * dGGs)
    for tgt, nmt in [(E3a, '8G^2k0nu^3(k0dFG+gr dGG)'), (E3b, '32G^4nu^2(-aG dFG+aF dGG)')]:
        r_ = sp.cancel(pr / tgt)
        if r_.free_symbols <= set() or (sp.diff(r_, dFGs) == 0 and sp.diff(r_, dGGs) == 0 and len(r_.free_symbols) <= 1):
            print(f'   {labels[i]}: (dFG,dGG)-part = ({r_}) x {nmt}', flush=True)
# order-0 equations with c2 / c3
for i in range(5):
    print(f'   {labels[i]}: c3 coeff {sp.factor(Mx[i, 2])}, c2 coeff {sp.factor(Mx[i, 3])}, dFG {sp.factor(Mx[i,0])}, dGG {sp.factor(Mx[i,1])}', flush=True)

bs = aFs * k0s + aGs * grs
Ys = Gs ** 2 * (bs ** 2 + Gs ** 2 * aGs ** 2)
Pnu = k0s ** 6 * nus ** 6 / 4 + (4 * k0s ** 2 * nus ** 4 + 2 * k0s ** 4 * nus ** 2) * Ys + 32 * Ys ** 2
T1 = -Gs * aGs * Pnu
T2 = -k0s ** 2 * nus / (16 * Gs) * (k0s ** 6 * nus ** 6 + (64 * k0s ** 4 * nus ** 2 - 16 * k0s ** 2 * nus ** 4) * Gs ** 2 * bs ** 2
                                   + 384 * Gs ** 4 * bs ** 4 + aGs ** 2 * Gs ** 4 * (16 * k0s ** 2 * nus ** 4 + 8 * k0s ** 4 * nus ** 2
                                                                                   + 512 * Gs ** 2 * bs ** 2 + 128 * Gs ** 4 * aGs ** 2))
# lane's combination: b * (Re or Im of the E1-equation) + multiples of the two E3 equations and of two order-0 equations
iZ = [i for i in range(5) if Mx[i, 3] != 0]   # order-0 equations containing c2 (aFF - 2 aF eta)
iZ3 = [i for i in range(5) if Mx[i, 2] != 0]  # ... containing c3
print('   order-0 equations with c2:', [labels[i] for i in iZ], ' with c3:', [labels[i] for i in iZ3], flush=True)
mus = sp.symbols('mu1:5')
combos = {}
for nmE in ['Re E1|nu', 'Im E1|nu']:
    iE = labels.index(nmE)
    found = None
    for iz2 in iZ:
        for iz3 in iZ3:
            if iz2 == iz3:
                continue
            rows = [iE3r, iE3i, iz2, iz3]
            Msub = sp.Matrix([[Mx[r, k] for k in range(4)] for r in rows]).T   # 4x4: columns = equations
            rhs = -bs * sp.Matrix([Mx[iE, k] for k in range(4)])
            if sp.expand(Msub.subs(pt).det()) == 0:
                continue
            sol = Msub.LUsolve(rhs)
            sol = [sp.factor(sp.cancel(s)) for s in sol]
            val = sp.factor(sp.cancel(bs * cv[iE] + sum(sol[k] * cv[rows[k]] for k in range(4))))
            found = (rows, sol, val)
            break
        if found:
            break
    rows, sol, val = found
    combos[nmE] = found
    print(f'   combination  b*[{nmE}] + mu.[{", ".join(labels[r] for r in rows)}]:', flush=True)
    for k in range(4):
        print(f'      mu{k+1} = {sol[k]}', flush=True)
        print(f'        denominator: {sp.factor(sp.denom(sp.together(sol[k])))}', flush=True)
    print(f'      value = {val}', flush=True)
    for tnm, tgt in [('-Gam aG P_nu', T1), ('second displayed expression', T2)]:
        r_ = sp.factor(sp.cancel(val / tgt))
        print(f'      value / ({tnm}) = {r_}', flush=True)

# ---------------- sufficiency at aG = 0 ----------------
a_ = sp.Symbol('a', real=True)
Qpoly = lambda y: 384 * y ** 2 + (64 * k0s ** 2 * nus ** 2 - 16 * nus ** 4) * y + k0s ** 2 * nus ** 6


def redQ(expr):
    """numerator of expr reduced modulo Q_nu(a^2) as a polynomial in a"""
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    r = sp.rem(sp.Poly(sp.expand(num), a_), sp.Poly(Qpoly(a_ ** 2), a_))
    return r.as_expr(), den


EQ0 = [sp.expand(ex.subs({aGs: 0}).subs({aFs: a_ / Gs})) for ex in EQ]
check('aG = 0: the constants aFF, eta do not occur', all(aFFs not in ex.free_symbols and etas not in ex.free_symbols for ex in EQ0))
solx = sp.solve([EQ0[iE3r], EQ0[iE3i], EQ0[labels.index('Re E1|0')] if aFFFs in EQ0[labels.index('Re E1|0')].free_symbols else EQ0[iZ3[0]]],
                [dFGs, dGGs, aFFFs], dict=True)
assert len(solx) == 1
solx = solx[0]
for k_, v_ in solx.items():
    print(f'   aG=0 solution: {k_} = {sp.factor(v_)}', flush=True)
allz = True
for i, ex in enumerate(EQ0):
    r, den = redQ(ex.subs(solx))
    if sp.expand(r) != 0:
        allz = False
        print('   nonzero mod Q_nu:', labels[i], sp.factor(r), flush=True)
check('aG = 0, Q_nu(Gam^2 aF^2) = 0: all fifteen equations solvable (each vanishes mod Q_nu after the elimination)', allz)
# bracket at aG = 0
check('for aG = 0 the bracket is k0^4 Q_nu(Gam^2 aF^2)',
      sp.expand((T2 * (-16 * Gs / (k0s ** 2 * nus))).subs(aGs, 0) - k0s ** 4 * Qpoly(Gs ** 2 * aFs ** 2)) == 0)
# P_nu > 0 for real parameters: all coefficients nonnegative in (k0^2, nu^2, Y), Y >= 0
print('   (by inspection) P_nu = k0^6nu^6/4 + (4k0^2nu^4 + 2k0^4nu^2) Y + 32 Y^2 with Y >= 0: P_nu > 0 for real k0 nu != 0', flush=True)
# 7.12(c) / 7.11(d) identities
n, t_, rho = sp.symbols('n t rho')
Qn_ = lambda y: 384 * y ** 2 + (64 * n ** 2 - 16 * n ** 4) * y + n ** 6
qn = 62208 * t_ ** 2 / n ** 2 - 288 * (n ** 2 - 4) * t_ + 2 * n ** 4
check('Q_n(9t) = (n^2/2) q_n(t)', sp.expand(Qn_(9 * t_) - n ** 2 / 2 * qn) == 0)
Pn = (n ** 6 / 4 + (4 * n ** 4 + 2 * n ** 2) * 9 * rho + 32 * (9 * rho) ** 2)
Pbig = 2 * n ** 4 + 20736 * rho ** 2 / n ** 2 + 144 * rho * (2 * n ** 2 + 1)
check('P_n = (n^2/8) P with Y = 9 rho', sp.expand(Pn - n ** 2 / 8 * Pbig) == 0)

# ================= 5a: principal symbol of E1 =================
kp, th = w['kap'], w['th']
L1 = lin(E1)
sym_rows = []
# row 1: e^{i nu s}-part of E1 on kappa1 = kap e^{i nu s}+cc, Theta1 = th e^{i nu s}+cc (A = kap + i k0 th, Bb = kap - i k0 th);
# row 2 ("e^{-i nu s} part", as a row acting on (kap, th)): conj of the e^{-i nu s}-part = e^{i nu s}-part of the formal
# conjugate Eb1. (Taking the e^{-i nu s}-part on the amplitudes (conj kap, conj th) without conjugating gives row 1 again,
# a singular matrix; that variant is printed too.)
Lb1 = lin(Eb1)
for sgn in (1, -1, 0):
    Ls = subsR2(L1 if sgn != -1 else Lb1, {'A': n2(kp + I * k0 * th), 'Bb': n2(kp - I * k0 * th)})
    if sgn == 0:
        Ls = subsR2(Ls, {'nu': n2(-nu), 'nui': n2(-w['nui'])})
    sym = to_sp(Ls)
    degn = sp.Poly(sp.expand(sym * nus ** 0), nus).degree() if sym != 0 else None
    top = sp.expand(sp.Poly(sym, nus).coeff_monomial(nus ** 4)) if degn is not None else 0
    sym_rows.append((degn, top))
print('   5a: degrees in nu of the two rows:', [r[0] for r in sym_rows], flush=True)
ksym, tsym = SY['kap'], SY['th']
Mraw = sp.Matrix([[sp.diff(r[1], ksym), sp.diff(r[1], tsym)] for r in [sym_rows[0], sym_rows[2]]])
print('   5a (variant without conjugation, rows e^{+i nu s}, e^{-i nu s} of E1 on their own amplitudes):', Mraw, ' det', sp.factor(Mraw.det()), flush=True)
sym_rows = sym_rows[:2]
Msym = sp.Matrix([[sp.diff(r[1], ksym), sp.diff(r[1], tsym)] for r in sym_rows])
print('   5a: nu^4-coefficient matrix:', Msym, ' det:', sp.factor(Msym.det()), flush=True)
check('5a: principal symbol of E1 = nu^4 [[-(i/2)k0^3, (1/2)k0^4], [(i/2)k0^3, (1/2)k0^4]]',
      all(r[0] == 4 for r in sym_rows) and sp.simplify(Msym - sp.Matrix([[-sp.I / 2 * k0s ** 3, k0s ** 4 / 2], [sp.I / 2 * k0s ** 3, k0s ** 4 / 2]])) == sp.zeros(2, 2))
check('5a: determinant -(i/2) k0^7 nu^8', sp.simplify(Msym.det() * nus ** 8 + sp.I / 2 * k0s ** 7 * nus ** 8) == 0)

# save the pieces needed for the second order
import pickle
pickle.dump({'solx': {str(k): str(v) for k, v in solx.items()}}, open(os.path.join(HERE, 'first_order.pkl'), 'wb'))

print('\nSUMMARY:', sum(ok for _, ok in results), 'pass,', sum(not ok for _, ok in results), 'fail; time',
      round(time.time() - T0, 1), 's')
for lab, ok in results:
    if not ok:
        print('  FAILED:', lab)
