"""Item 1 (Prop 7.15, containing 7.10 / 7.12(a) at c1 = 0), item 4 (Prop 7.10(a),(b), fact (B), fact (C)) and
item 5b (top-order terms). Independent referee code; starts from the lane's exported base polynomials.
e = eps'^2 (written e2 in the brief), ei = 1/e."""
import sys, time, os
sys.path.insert(0, os.path.dirname(__file__))
from lp import Ring
from flint import fmpq

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
POLYS = os.path.join(HERE, '..', 'lanepolys')
NQ = 8
Qn = [f'Q{j}' for j in range(NQ)]
Qbn = [f'Qb{j}' for j in range(NQ)]
orig = ['g', 'gb', 'hF', 'hFF', 'hFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
new = ['aF', 'aG', 'bFF', 'bFG', 'bGG', 'eta', 'aFF', 'aFFF', 'al0', 'dFG', 'dGG', 'etat', 'dFF']
names = ['e', 'ei', 'c1', 'I', 'K', 'Kb', 'u', 'ub', 'G', 'Gb'] + Qn + Qbn + orig + new
conjperm = [('K', 'Kb'), ('u', 'ub'), ('G', 'Gb'), ('g', 'gb')] + list(zip(Qn, Qbn))
R = Ring(names, pairs=[('K', 'u'), ('Kb', 'ub'), ('e', 'ei')], conjperm=conjperm)
v = R.v
q = lambda a, b=1: R.const(fmpq(a, b))
mul = R.mul
norm = R.norm
results = []


def check(label, ok, extra=''):
    results.append((label, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + label + (('  ' + extra) if extra else ''), flush=True)


def emin(p):
    d = R.vdeg(p, 'e', 'ei')
    return min(d) if d else None


def nterms(p):
    return len(p.monoms())


ren = {'K0': 'K', 'Kb0': 'Kb', 'u0': 'u', 'ub0': 'ub', 'g0': 'g', 'gb0': 'gb'}
raw = {}
for nm in ['C3', 'c', 'w11', 'e03', 'e12', 'O', 'w0']:
    raw[nm] = R.parse(open(os.path.join(POLYS, nm + '.txt')).read(), ren)
    print(nm, nterms(raw[nm]), 'terms', flush=True)
for nm in raw:
    for j in range(5, NQ):
        assert not R.has(raw[nm], Qn[j]) and not R.has(raw[nm], Qbn[j])

K, Kb, u, ub, G, Gb, I, e, ei, c1 = (v[x] for x in ['K', 'Kb', 'u', 'ub', 'G', 'Gb', 'I', 'e', 'ei', 'c1'])
Q = [v[x] for x in Qn]
Qb = [v[x] for x in Qbn]
aF, aG, bFF, bFG, bGG, eta, aFF, aFFF = (v[x] for x in ['aF', 'aG', 'bFF', 'bFG', 'bGG', 'eta', 'aFF', 'aFFF'])
al0, dFG, dGG = v['al0'], v['dFG'], v['dGG']

# sanity: realness of the raw polynomials (C3 real; w11 real as stated)
check('raw C3 is real (formal conjugate equal)', R.conj(raw['C3']) == raw['C3'])
check('raw w11 is real (formal conjugate equal)', R.conj(raw['w11']) == raw['w11'])
check('raw w0 = 4 Im(Kb g) form: conj(w0) = w0', R.conj(raw['w0']) == raw['w0'])

# ---------------- sheared substitution (Prop 7.15) ----------------
S = {}
S['g'] = norm(c1 * K + e * G)
S['gb'] = norm(c1 * Kb + e * Gb)
hF = norm(c1 ** 2 + e ** 2 * eta)
omG = norm(aG * ei ** 2)
omF = norm(aF * ei - c1 * omG)
lGG = norm(bGG * ei ** 4)
lFG = norm(bFG * ei ** 3 - c1 * lGG)
lFF = norm(bFF * ei ** 2 - 2 * c1 * bFG * ei ** 3 + c1 ** 2 * lGG)
hFF = norm(e * aFF - 2 * c1 * mul(hF, omG) - c1 ** 2 * omF)
hFFF = norm(aFFF - 3 * c1 * (mul(hFF, omG) + 2 * mul(hF, lFG))
            - 3 * c1 ** 2 * (lFF + mul(hF, omG, omG) + mul(hF, lGG))
            - c1 ** 3 * (2 * lFG + mul(omF, omG)))
S.update(hF=hF, hFF=hFF, hFFF=hFFF, omF=omF, omG=omG, lFF=lFF, lFG=lFG, lGG=lGG)

P = {nm: R.subs_map(raw[nm], S) for nm in raw}
for nm in P:
    print('sheared', nm, nterms(P[nm]), 'terms; min e-power', emin(P[nm]), flush=True)

# sheared derivation
DK = norm(c1 * K + e * G - 2 * Kb * Q[0])
DKb = R.conj(DK)
DG = norm(e * eta * K - c1 * G - 2 * Gb * Q[0])
DGb = R.conj(DG)
Dimg = {'K': DK, 'Kb': DKb, 'u': norm(-u ** 2 * DK), 'ub': norm(-ub ** 2 * DKb), 'G': DG, 'Gb': DGb}
for j in range(NQ - 1):
    Dimg[Qn[j]] = Q[j + 1]
    Dimg[Qbn[j]] = Qb[j + 1]
check('conj(DK) consistent', R.conj(DKb) == DK)


def Dsh(p, img=Dimg):
    r = R.zero
    for x, dx in img.items():
        px = p.derivative(x)
        if not px.is_zero():
            r = r + px * dx
    if R.has(p, Qn[NQ - 1]) or R.has(p, Qbn[NQ - 1]):
        raise ValueError('jet too short')
    return norm(r)


# limit derivations: D_c (e -> 0 at fixed c1), D0 (c1 = 0 too)
Dc_img = {k: R.coeff(vv, 'e', 0, 'ei') for k, vv in Dimg.items()}
D0_img = {k: R.coeff(norm(vv.subs({'c1': 0})), 'e', 0, 'ei') for k, vv in Dimg.items()}

d = norm(G * Kb - Gb * K)
check('7.15: d = G Kb - Gb K is constant under the sheared derivation', Dsh(d).is_zero())
check('w0.txt (W|axis) = -2 i e d after substitution', P['w0'] == norm(-2 * I * e * d))
check('sheared derivation is the image of (L2): D(g) - (hF K - 2 gb Q) = 0',
      norm(c1 * DK + e * DG - (mul(hF, K) - 2 * S['gb'] * Q[0])).is_zero())

# ---------------- (a): no new singular terms ----------------
check('7.15(a): C3 has no negative power of e', emin(P['C3']) >= 0, f"min {emin(P['C3'])}")
check('7.15(a): Kb^2 C has no negative power of e', emin(P['c']) >= 0, f"min {emin(P['c'])}")
for nm in ['w11', 'e03', 'e12', 'O']:
    check(f'7.15(a): {nm} has no power below e^-1 (eps\'^-2)', emin(P[nm]) >= -1, f'min {emin(P[nm])}')

# ---------------- (b) ----------------
KK = norm(K * Kb)  # |K|^2
QQ = norm(Q[0] * Qb[0])
I3 = norm(4 * (Q[1] * Qb[0] + Q[0] * Qb[1]) * u * ub - q(1, 2) * (Kb ** 2 * Q[0] + K ** 2 * Qb[0]) * u * ub
          - q(1, 2) * aF * (G * u + Gb * ub) - q(1, 2) * aG * G * Gb * u * ub)
Ihat = norm(I3 - 2 * c1 * QQ * u * ub + q(3, 2) * c1)
al0g = norm(aF ** 2 + bFF)
al1 = norm(aF * aG + bFG)
al2 = norm(aG ** 2 + bGG)
del1 = norm(al1 + aF * aG)
del2 = norm(al2 + aG ** 2)
Jt = norm(2 * aG * Ihat + al0g)
Xt = norm(K ** 2 * Jt + 2 * del1 * G * K + del2 * G ** 2)
K4 = mul(KK, KK)

Tc = norm(P['C3'] - 2 * K4 * (Dsh(Ihat) + 3 * c1 * Ihat) + e * K4 * (aFF - 2 * aF * eta))
eta_terms_ok = all(ex[R.idx['e']] - ex[R.idx['ei']] >= 2 for ex in Tc.monoms() if ex[R.idx['eta']])
check('7.15(b): T := C3 - 2|K|^4(dI^/ds + 3c1 I^) + e|K|^4(aFF - 2aF eta) is O(e)', emin(Tc) >= 1, f'min {emin(Tc)}')
check('7.15(b): T free of aFF', not R.has(Tc, 'aFF'))
check('7.15(b): T contains eta only with factor e^2 (eps\'^4)', eta_terms_ok)
Dc_Ihat = Dsh(Ihat, Dc_img)
check('7.15(b): C3 = 2|K|^4 (D_c + 3c1) I^ + O(e)',
      R.coeff(P['C3'], 'e', 0, 'ei') == norm(2 * K4 * (Dc_Ihat + 3 * c1 * Ihat)))
print('   T:', nterms(Tc), 'terms', flush=True)

W0 = norm(P['w11'] - 2 * I * d * ei * (KK * Jt + del1 * (Kb * G + K * Gb) + del2 * G * Gb))
def rest_ok(p, lab):
    check(f'7.15(b): {lab} has no negative power of e', emin(p) >= 0, f'min {emin(p)}')
    check(f'7.15(b): {lab} free of bFF,bFG,bGG,aFF,aFFF', not R.free_of(p, ['bFF', 'bFG', 'bGG', 'aFF', 'aFFF']),
          str(R.free_of(p, ['bFF', 'bFG', 'bGG', 'aFF', 'aFFF'])))
    check(f'7.15(b): {lab} contains eta only with factor e', all(ex[R.idx['e']] - ex[R.idx['ei']] >= 1
                                                                 for ex in p.monoms() if ex[R.idx['eta']]))
rest_ok(W0, 'w0 := w11 - (2id/e)[...]')
O0 = norm(P['O'] - d * ei * ub ** 2 * Xt * q(1, 24))
rest_ok(O0, 'O0 := O - d/(24 e Kb^2) X~')
c0 = norm(P['c'] - q(1, 6) * d * (aF * K + aG * G))
fc = R.free_of(c0, new + ['c1'])
check('7.15(b): c0 := Kb^2 C - d/6 (aF K + aG G) contains no constants', not R.free_of(c0, new), f'c0 contains: {fc}')

# joint degree 1 in x = (aFFF, aFF, eta)
def xdeg(p):
    ia, ib, ic = R.idx['aFFF'], R.idx['aFF'], R.idx['eta']
    return max(ex[ia] + ex[ib] + ex[ic] for ex in p.monoms())
for nm in ['C3', 'w11', 'e03', 'e12']:
    check(f'7.15(c)/(A): sheared {nm} of joint degree <= 1 in (aFFF, aFF, eta)', xdeg(P[nm]) <= 1, f'deg {xdeg(P[nm])}')

# ---------------- (c) case II ----------------
caseII = {'bFF': norm(al0 - aF ** 2), 'bFG': norm(e * dFG - 2 * aF * aG), 'bGG': norm(e * dGG - 2 * aG ** 2)}
PII = {nm: R.subs_map(P[nm], caseII) for nm in ['C3', 'w11', 'e03', 'e12']}
JtII = R.subs_map(Jt, caseII)
assert JtII == norm(2 * aG * Ihat + al0)
m0 = norm(q(1, 3) * (K ** 3 * Qb[0] * ub ** 2 - 2 * K * Q[0]))


def make_X(Pd, Dfun):
    C3_, w11_, e03_, e12_ = Pd['C3'], Pd['w11'], Pd['e03'], Pd['e12']
    X1 = norm(2 * I * K * Kb ** 2 * e12_ - Qb[0] * K ** 2 * w11_)
    X2 = norm(e03_ - q(1, 6) * aG * d * K ** 2 * ei * ub * (u * ub) ** 2 * C3_ + q(1, 2) * I * m0 * u * ub * w11_)
    X3 = norm(Dfun(norm(w11_ * u * ub)) - 2 * I * d * aG * ei * (u * ub) ** 2 * C3_)
    return [X1, X2, X3]


X = make_X(PII, Dsh)
t1 = time.time()
GK = norm(2 * G * Kb + Gb * K)
Lam = [norm(2 * I * K4 * GK * aG - 6 * I * mul(K4, KK) * aF), norm(q(1, 3) * K ** 2 * ub * GK * aG - K ** 3 * aF),
       norm(-12 * I * d * aG)]
Mm = [norm(-2 * I * K4 * GK), norm(-q(1, 3) * K ** 2 * ub * GK), R.zero]
X0 = []
for j in range(3):
    mn = emin(X[j])
    check(f'7.15(c): X{j+1} has no power below e^-1', mn >= -1, f'min {mn}; {nterms(X[j])} terms')
    sing = R.coeff(X[j], 'e', -1, 'ei')
    check(f'7.15(c): e^-1 coefficient of X{j+1} = c1 (Lambda_{j+1} I^ + M_{j+1} alpha0)',
          sing == norm(c1 * (Lam[j] * Ihat + Mm[j] * al0)))
    X0.append(R.coeff(X[j], 'e', 0, 'ei'))
    check(f'7.15(c): X{j+1}^0 affine in x=(aFFF,aFF,eta)', xdeg(X0[j]) <= 1)
E = [norm(x0.subs({'c1': 0})) for x0 in X0]
for j in range(3):
    print(f'   E{j+1}: {nterms(E[j])} terms (incl. I as a variable); X{j+1}^0: {nterms(X0[j])} terms', flush=True)
    check(f'7.12(a): E{j+1} free of c1, e, ei, bFF.., dFF', not R.free_of(E[j], ['c1', 'e', 'ei', 'bFF', 'bFG', 'bGG', 'dFF']))
check('7.12(a): E3 real', R.conj(E[2]) == E[2])
# number of terms counted as a complex polynomial (real+imag parts merged per monomial)
for j in range(3):
    re_, im_ = R.re_im(E[j])
    mons = set(re_.monoms()) | set(im_.monoms())
    print(f'   E{j+1}: {len(mons)} distinct monomials with complex coefficients', flush=True)
# dFF absent if alpha0 = alpha0^0 + e dFF
for j in range(3):
    Xd = R.subs_map(norm(X[j].subs({'c1': 0})), {'al0': norm(v['al0'] + e * v['dFF'])})
    check(f'7.12(a): with alpha0 = alpha0^0 + e dFF, e^0 coeff of X{j+1}|c1=0 has no dFF',
          not R.has(R.coeff(Xd, 'e', 0, 'ei'), 'dFF') and emin(Xd) >= 0)
cvec = [norm(-3 * I * mul(K4, KK)), norm(-q(1, 2) * K ** 3), R.zero]
for j in range(3):
    lhs = norm(Lam[j] - 2 * aG * Mm[j])
    rhs = norm(-6 * E[j].derivative('aFF') + 6 * aF * E[j].derivative('aFFF'))
    check(f'7.15(c1): Lambda_{j+1} - 2aG M_{j+1} = -6 dE/daFF + 6aF dE/daFFF', lhs == rhs)
    check(f'7.15(c2): dX{j+1}^0/daFFF and dX{j+1}^0/daFF free of c1',
          not R.has(X0[j].derivative('aFFF'), 'c1') and not R.has(X0[j].derivative('aFF'), 'c1'))
    dv = norm(3 * al0 * X0[j].derivative('aFFF') + 2 * aF * X0[j].derivative('aFF') + X0[j].derivative('eta'))
    check(f'7.15(c3): d_x X{j+1}^0 . v = c_{j+1} J~ (all c1)', dv == norm(cvec[j] * JtII))
    dv0 = norm(3 * al0 * E[j].derivative('aFFF') + 2 * aF * E[j].derivative('aFF') + E[j].derivative('eta'))
    J0 = norm(2 * aG * I3 + al0)
    check(f'fact (B): d_x E{j+1} . v = c_{j+1} J', dv0 == norm(cvec[j] * J0))
print('   (c) time', round(time.time() - t1, 1), 's', flush=True)

# save E_j, conjugates, level-3 rows for the linearisation scripts
out = os.path.join(HERE, 'E_polys.txt')
C3_0 = R.coeff(norm(PII['C3'].subs({'c1': 0})), 'e', 0, 'ei')
D0I3 = Dsh(I3, D0_img)
check('7.10(a): C3 = 2|K|^4 D0 I3 + O(e) (c1 = 0)', C3_0 == norm(2 * K4 * D0I3))
with open(out, 'w') as f:
    for nm, p in [('E1', E[0]), ('E2', E[1]), ('E3', E[2]), ('Eb1', R.conj(E[0])), ('Eb2', R.conj(E[1])),
                  ('C3_0', C3_0), ('D0I3', D0I3), ('I3', I3)]:
        f.write(nm + ' := ' + str(p) + '\n')
print('wrote', out, os.path.getsize(out), 'bytes', flush=True)

# ---------------- item 4: Prop 7.10(b) at c1 = 0 (general delta1, delta2) ----------------
P0 = {nm: norm(P[nm].subs({'c1': 0})) for nm in P}
J0g = norm(2 * aG * I3 + al0g)
X_0 = norm(K ** 2 * J0g + 2 * del1 * G * K + del2 * G ** 2)
lead = lambda p: R.coeff(p, 'e', -1, 'ei')
check('7.10(b): w11 leading = 2id [|K|^2 J + 2 d1 Re(Kb G) + d2 |G|^2]',
      lead(P0['w11']) == norm(2 * I * d * (KK * J0g + del1 * (Kb * G + K * Gb) + del2 * G * Gb)))
check('7.10(b): e12 leading = (Qb d / Kb) X', lead(P0['e12']) == norm(Qb[0] * d * ub * X_0))
D0J = Dsh(J0g, D0_img)
ReKbG = norm(q(1, 2) * (Kb * G + K * Gb))
e03lead = norm(d * (q(1, 6) * K ** 2 * ub * D0J + q(1, 3) * (K ** 3 * Qb[0] * ub ** 2 - 2 * K * Q[0]) * J0g
                    + q(2, 3) * del1 * (G * K ** 2 * Qb[0] * ub ** 2 - 2 * Q[0] * ReKbG * ub)
                    + q(1, 3) * del2 * (G ** 2 * K * Qb[0] * ub ** 2 - 2 * G * Gb * Q[0] * ub)))
check('7.10(b): e03 leading as displayed', lead(P0['e03']) == e03lead)
check('7.10(b): O leading = d/(24 Kb^2) X', lead(P0['O']) == norm(q(1, 24) * d * ub ** 2 * X_0))
for nm in ['w11', 'e03', 'e12', 'O']:
    check(f'7.10(b): {nm} (c1=0) no power below e^-1', emin(P0[nm]) >= -1)
cl = R.coeff(P0['c'], 'e', 0, 'ei')
rem = norm(cl - q(1, 6) * d * (aF * K + aG * G))
remQ0 = rem.subs({x: 0 for x in Qn + Qbn})
check('7.10(b): Kb^2 C = d/6 (aF K + aG G) + (terms vanishing with Q) + O(e)', remQ0.is_zero() and emin(P0['c']) >= 0)
# 7.12(a) last line: X1 = e^-1 2i d^2 Qb K (d1 K + d2 G) + O(1) for arbitrary d1, d2 (c1 = 0)
X1g = norm(2 * I * K * Kb ** 2 * P0['e12'] - Qb[0] * K ** 2 * P0['w11'])
check('7.12(a): arbitrary delta: X1 = e^-1 2i d^2 Qb K (d1 K + d2 G) + O(1)',
      emin(X1g) >= -1 and lead(X1g) == norm(2 * I * d * d * Qb[0] * K * (del1 * K + del2 * G)))

# ---------------- fact (C) of Theorem 9': hF = e etat, c1 = 0 ----------------
etat = v['etat']
SC = dict(S)
SC.update(g=norm(e * G), gb=norm(e * Gb), hF=norm(e * etat), omF=norm(aF * ei), omG=omG, lGG=lGG,
          lFG=norm(bFG * ei ** 3), lFF=norm(bFF * ei ** 2), hFF=norm(e * aFF), hFFF=aFFF)
# reading of fact (C): the large part of x = (hFFF, aFF, eta) is eta*v (Theorem 9', Step 0), i.e. hFF = e*c2 + 2 aF etat,
# hFFF = c3 + 3 alpha0 etat/e with bounded c2 (named aFF here), c3 (named aFFF here), alpha0 = aF^2 + bFF.
# (With hFF = e*aFF, hFFF = aFFF bounded instead, the formulas below fail; both variants are run.)
import sys as _s
if '--plain' not in _s.argv:
    SC.update(hFF=norm(e * aFF + 2 * aF * etat), hFFF=norm(aFFF + 3 * (aF ** 2 + bFF) * etat * ei))
    print('fact (C) with x = x\' + eta v', flush=True)
else:
    print('fact (C) with hFF = e aFF, hFFF = aFFF bounded', flush=True)
PC = {nm: R.subs_map(raw[nm], SC) for nm in ['C3', 'w11', 'e12', 'O']}
DimgC = {'K': norm(e * G - 2 * Kb * Q[0]), 'G': norm(etat * K - 2 * Gb * Q[0])}
DimgC['Kb'] = R.conj(DimgC['K']); DimgC['Gb'] = R.conj(DimgC['G'])
DimgC['u'] = norm(-u ** 2 * DimgC['K']); DimgC['ub'] = norm(-ub ** 2 * DimgC['Kb'])
for j in range(NQ - 1):
    DimgC[Qn[j]] = Q[j + 1]; DimgC[Qbn[j]] = Qb[j + 1]
check('fact (C): w11 leading as in 7.10(b), free of etat',
      emin(PC['w11']) >= -1 and lead(PC['w11']) == norm(2 * I * d * (KK * J0g + del1 * (Kb * G + K * Gb) + del2 * G * Gb)))
check('fact (C): O leading as in 7.10(b)', emin(PC['O']) >= -1 and lead(PC['O']) == norm(q(1, 24) * d * ub ** 2 * X_0))
ReGK = norm(q(1, 2) * (G * u + Gb * ub))
check('fact (C): C3 = 2|K|^4 [D0 I3 - etat (aF + aG Re(G/K))] + O(e)',
      emin(PC['C3']) >= 0 and R.coeff(PC['C3'], 'e', 0, 'ei') == norm(2 * K4 * (D0I3 - etat * (aF + aG * ReGK))))
# "which is 2|K|^4 dI3/ds along (L2)": e^0 part of the exact derivative of I3 with this derivation
DI3C = R.coeff(Dsh(I3, DimgC), 'e', 0, 'ei')
check('fact (C): ... = 2|K|^4 dI3/ds + O(e) with the exact derivation', R.coeff(PC['C3'], 'e', 0, 'ei') == norm(2 * K4 * DI3C))
X1C = norm(2 * I * K * Kb ** 2 * PC['e12'] - Qb[0] * K ** 2 * PC['w11'])
brace = norm(2 * I * d * d * Qb[0] * K * (del1 * K + del2 * G) - 3 * I * etat * mul(K4, KK) * J0g
             - 2 * I * etat * K4 * (2 * del1 * Kb * G + del1 * K * Gb + q(1, 2) * del2 * G ** 2 * Kb * u + del2 * G * Gb))
check('fact (C): X1 = e^-1 {brace} + O(1)', emin(X1C) >= -1 and lead(X1C) == brace)
# brace with |K|^2 J = -2 d1 Re(Kb G) - d2 |G|^2: becomes i d K^2 (d1 + d2 G/K)(2 d Qb - etat Kb^2)
brace2 = R.subs_map(brace, {})
Jsub = norm(-(del1 * (Kb * G + K * Gb) + del2 * G * Gb) * u * ub)  # J from the w11 relation
# substitute J -> Jsub: brace is affine in J0g through the explicit term only
bJ = norm(brace + 3 * I * etat * mul(K4, KK) * J0g - 3 * I * etat * mul(K4, KK) * Jsub)
check('fact (C): with the w11 relation the brace = i d K^2 (d1 + d2 G/K)(2 d Qb - etat Kb^2)',
      bJ == norm(I * d * K ** 2 * (del1 + del2 * G * u) * (2 * d * Qb[0] - etat * Kb ** 2)))

# ---------------- item 5b: top-order terms ----------------
for j, (lab, exp_) in enumerate([('E1', norm(-8 * I * KK * Qb[0])), ('E2', norm(-q(4, 3) * K * ub ** 2 * Qb[0])),
                                 ('E3', norm(16 * I * u * ub * Qb[0]))]):
    cQ4 = E[j].derivative('Q4')
    cQb4 = E[j].derivative('Qb4')
    check(f'5b: coefficient of Q4 in {lab} = {exp_}', cQ4 == exp_)
    if j < 2:
        check(f'5b: {lab} has no Qb4 term', cQb4.is_zero())
    else:
        check('5b: coefficient of Qb4 in E3 = -16i Q/|K|^2', cQb4 == norm(-16 * I * u * ub * Q[0]))
    check(f'5b: {lab} has no Q5, Qb5', not R.has(E[j], 'Q5') and not R.has(E[j], 'Qb5'))
    check(f'5b: {lab} linear in (Q4, Qb4)', E[j].derivative('Q4').derivative('Q4').is_zero()
          and E[j].derivative('Qb4').derivative('Qb4').is_zero() and E[j].derivative('Q4').derivative('Qb4').is_zero())
# full X1 (case II and general delta), sheared: coefficient of Q4/Qb4 at Q-jets = 0, c1 = 0
X1gen = norm(2 * I * K * Kb ** 2 * P['e12'] - Qb[0] * K ** 2 * P['w11'])
for lab, XX in [('case II', X[0]), ('general delta', X1gen)]:
    check(f'5b: full X1 ({lab}) has no Q5/Qb5', not R.has(XX, 'Q5') and not R.has(XX, 'Qb5'))
    for qv in ['Q4', 'Qb4']:
        cf = XX.derivative(qv)
        cf0 = norm(cf.subs({x: 0 for x in Qn + Qbn}))
        cf00 = norm(cf0.subs({'c1': 0}))
        ie, iei, ieta = R.idx['e'], R.idx['ei'], R.idx['eta']
        pw = [(ex[ie] - ex[iei], ex[ieta]) for ex in cf00.monoms()]
        ok = all(k >= 1 for k, m in pw)
        ok2 = all(m <= k for k, m in pw)
        check(f'5b: full X1 ({lab}): coeff of {qv} at Q=0, c1=0 is O(e) [e-powers {sorted(set(pw))}]', ok)
        check(f'5b: full X1 ({lab}): ... and each eta^m comes with e^k, k >= m', ok2)
        print(f'   coeff of {qv} in full X1 ({lab}) = {cf}', flush=True)
        print(f'   coeff of {qv} in full X1 ({lab}): {nterms(cf)} terms; at Q=0: {nterms(cf0)}; at Q=0,c1=0: {nterms(cf00)};'
              f' min e-power of the full coefficient {emin(cf) if not cf.is_zero() else None}', flush=True)

print('\nSUMMARY:', sum(ok for _, ok in results), 'pass,', sum(not ok for _, ok in results), 'fail; time',
      round(time.time() - T0, 1), 's')
for lab, ok in results:
    if not ok:
        print('  FAILED:', lab)
