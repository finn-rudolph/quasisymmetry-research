"""M145 brief writer, first test: the rows of levels 3-5 from X60's tube-operator form, symbolically.

Self-contained: no row, multipole or code of M126, X64, X73 is used to build anything. chi = s + q2 + q3 + q4 + q5 in a
Bishop tube, fibre variables Z = xi1 + i xi2, Zb (independent), the jets K, Kb, g, gb, Q_j, Qb_j with the level-2
derivation, Laurent in K, Kb. a = 1 - P, P = <k, xi>.
  a Lap chi = (chi_s/a)_s + a Lap_v chi - <k, d_v chi>            (Laplace, solved degree by degree)
  F = (chi_s/a)^2 + |d_v chi|^2,  B.grad f = (chi_s/a^2) f_s + <d_v chi, d_v f>,
  a W = chi_s [F,G] + F_s [G,chi] + G_s [chi,F]                  (X60 result.md (2)-(5))
The harmonic part (X_n Zb^n + Xb_n Z^n)/2 of q_n is solved from the pure parts of (W - w(F,G))_{n-2}.
Profiles: h with h(1,0) = 0, h_G from (D) h_G = G (log w)_F + h (log w)_G; w = w0 exp(L), w0 = W_0.
At the end every row of swarm/X73/brief/res_L45.json and X64's C3 is compared symbolically (difference exactly 0).

Usage: swarm/sw run M145 swarm/M145/brief/tube5.py [--max-level 5]
"""
import sys, json, math, time
from pathlib import Path
import sympy as sp
from sympy import QQ_I
from sympy.polys.rings import ring

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
MAXL = int(sys.argv[sys.argv.index('--max-level') + 1]) if '--max-level' in sys.argv else 5


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


NQ = 10
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
names = ['K', 'Kb', 'g', 'gb'] + CONSTS + [f'Q{j}' for j in range(NQ)] + [f'Qb{j}' for j in range(NQ)]
names += ['X3', 'Xb3', 'X4', 'Xb4', 'X5', 'Xb5', 'DUMMY', 'Z', 'Zb']
R, *gens = ring(names, QQ_I)
V = dict(zip(names, gens))
ix = {n: j for j, n in enumerate(names)}
K, Kb, g, gb, Z, Zb = (V[n] for n in ('K', 'Kb', 'g', 'gb', 'Z', 'Zb'))
hF = V['hF']
iZ, iZb = ix['Z'], ix['Zb']
i = QQ_I(0, 1)


def mono(**e):
    m = [0] * len(names)
    for k, v in e.items():
        m[ix[k]] = v
    return R.from_dict({tuple(m): QQ_I.one})


Kinv, Kbinv = mono(K=-1), mono(Kb=-1)

# level-2 derivation along the axis (Bishop frame: Z, Zb are parallel, dot Z = 0)
RULES = {K: g - 2 * Kb * V['Q0'], Kb: gb - 2 * K * V['Qb0'], g: hF * K - 2 * gb * V['Q0'], gb: hF * Kb - 2 * g * V['Qb0']}
for st in ('Q', 'Qb'):
    for j in range(NQ - 1):
        RULES[V[f'{st}{j}']] = V[f'{st}{j + 1}']
for n_ in ('X3', 'Xb3', 'X4', 'Xb4', 'X5', 'Xb5'):     # an unsolved multipole: its derivative is marked, and
    RULES[V[n_]] = V['DUMMY']                          # must not reach the pure parts used to solve it


def dot(a):
    top = [ix['Q' + str(NQ - 1)], ix['Qb' + str(NQ - 1)]]
    for e in a.keys():
        assert e[top[0]] == 0 and e[top[1]] == 0, 'raise NQ'
    return sum((a.diff(v) * r for v, r in RULES.items()), R.zero)


def deg(e):
    return e[iZ] + e[iZb]


def tr(a, N):
    return R.from_dict({e: c for e, c in a.items() if deg(e) <= N}) if a else a


def part(a, d):
    return R.from_dict({e: c for e, c in a.items() if deg(e) == d}) if a else a


def inner(a, b):            # <d_v a, d_v b>
    return 2 * (a.diff(Z) * b.diff(Zb) + a.diff(Zb) * b.diff(Z))


def area(a, b):             # [a, b] = a_1 b_2 - a_2 b_1
    return 2 * i * (a.diff(Zb) * b.diff(Z) - a.diff(Z) * b.diff(Zb))


def lap(a):
    return 4 * a.diff(Z).diff(Zb)


def invlap(a):              # the preimage divisible by Z Zb
    return R.from_dict({tuple(x + (1 if j in (iZ, iZb) else 0) for j, x in enumerate(e)):
                        c / (4 * (e[iZ] + 1) * (e[iZb] + 1)) for e, c in a.items()})


def conj_mono_swap():
    perm = list(range(len(names)))
    pairs = [('K', 'Kb'), ('g', 'gb'), ('Z', 'Zb'), ('X3', 'Xb3'), ('X4', 'Xb4'), ('X5', 'Xb5')]
    pairs += [(f'Q{j}', f'Qb{j}') for j in range(NQ)]
    for l, r in pairs:
        perm[ix[l]], perm[ix[r]] = ix[r], ix[l]
    return perm


PERM = conj_mono_swap()


def cj(a):
    return R.from_dict({tuple(e[j] for j in PERM): QQ_I(c.x, -c.y) for e, c in a.items()})


def harmonic(X, n):
    return (X * Zb ** n + cj(X) * Z ** n) / 2


P = (K * Zb + Kb * Z) / 2


def series_inv_a(N):
    out, pk = R.one, R.one
    for _ in range(N):
        pk = tr(pk * P, N)
        out += pk
    return out


# ---------- profiles from (D), as in the definitions
fs, Gs = sp.symbols('f G')
Lsym = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG',
        (3, 0): 'mFFF', (2, 1): 'mFFG', (1, 2): 'mFGG', (0, 3): 'mGGG'}
Lser = sum(sp.Symbol(nm) * fs ** a * Gs ** b / (math.factorial(a) * math.factorial(b)) for (a, b), nm in Lsym.items())
Hc = {(1, 0): sp.Symbol('hF'), (2, 0): sp.Symbol('hFF'), (3, 0): sp.Symbol('hFFF'), (4, 0): sp.Symbol('hFFFF'),
      (0, 0): sp.Integer(0)}
for d in range(1, 5):
    hcur = sum(c * fs ** a * Gs ** b / (math.factorial(a) * math.factorial(b)) for (a, b), c in Hc.items())
    rhs = sp.expand(Gs * sp.diff(Lser, fs) + hcur * sp.diff(Lser, Gs))
    for b in range(0, d):
        a = d - 1 - b
        Hc[(a, b + 1)] = sp.expand(sp.Poly(rhs, fs, Gs).coeff_monomial(fs ** a * Gs ** b) * math.factorial(a) * math.factorial(b))
HR = {k: R.from_expr(v) if v != 0 else R.zero for k, v in Hc.items()}
LR = {k: V[nm] for k, nm in Lsym.items()}


def compose(f, G, coeffs, N):
    fp, Gp = [R.one], [R.one]
    for _ in range(N):
        fp.append(tr(fp[-1] * f, N))
        Gp.append(tr(Gp[-1] * G, N))
    out = R.zero
    for (a, b), c in coeffs.items():
        if c and a + b <= N:
            out += c * tr(fp[a] * Gp[b], N) / (math.factorial(a) * math.factorial(b))
    return tr(out, N)


def fields(qs, N):
    """F, G, H to fibre degree N, W to degree N-1; qs = fibre part of chi (degrees >= 2)."""
    ia = series_inv_a(N)
    chis = R.one + dot(qs)
    u = tr(chis * ia, N)                       # chi_s / a
    u2 = tr(u * ia, N)                         # chi_s / a^2
    F = tr(u * u + inner(qs, qs), N)

    def B(f):
        return tr(u2 * dot(f) + inner(qs, f), N)
    G = B(F)
    H = B(G)
    aW = chis * area(F, G) + dot(F) * area(G, qs) + dot(G) * area(qs, F)
    W = tr(ia * tr(aW, N - 1), N - 1)
    return F, G, H, W


def residuals(qs, N):
    F, G, H, W = fields(qs, N)
    w0 = part(W, 0)
    f = F - 1
    Rr = tr(H - compose(f, G, HR, N), N)
    L = compose(f, G, LR, N - 1)
    ex, Lk, fac = R.one, R.one, 1
    for k in range(1, N):
        Lk = tr(Lk * L, N - 1)
        fac *= k
        ex += Lk / fac
    S = tr(W - w0 * ex, N - 1)
    return F, G, H, W, Rr, S


def coef(a, p, q):          # coefficient of Z^p Zb^q
    return R.from_dict({tuple(0 if j in (iZ, iZb) else x for j, x in enumerate(e)): c
                        for e, c in a.items() if e[iZ] == p and e[iZb] == q})


# ---------- build chi degree by degree
q = {2: harmonic(V['Q0'], 2)}
for n in range(3, MAXL + 1):
    qs = sum(q.values(), R.zero)
    N = n - 1
    ia = series_inv_a(N)
    chis = R.one + dot(qs)
    E = tr(dot(tr(chis * ia, N)) + tr((1 - P) * lap(qs), N) - inner(P, qs), N)   # a Lap chi without q_n
    for d in range(n - 2):
        assert not part(E, d), f'Laplace fails below degree {n - 2}'
    Xn = V[f'X{n}']
    qn = invlap(-part(E, n - 2)) + harmonic(Xn, n)
    _, _, _, _, _, S = residuals(qs + qn, N)
    assert not S.diff(V['DUMMY']), 'a derivative of the unsolved multipole reached S'
    pure = coef(S, 0, n - 2)
    alpha = pure.diff(Xn)
    rest = pure - alpha * Xn
    assert not rest.diff(Xn) and not pure.diff(V[f'Xb{n}']), 'pure part not linear in X_n alone'
    assert len(alpha) == 1, f'alpha not a monomial: {alpha}'
    (em, cm), = alpha.items()
    sol = -rest * R.from_dict({tuple(-x for x in em): QQ_I.one / cm})
    log(f'n={n}: alpha = {alpha.as_expr()}  (expect -2n(n-1) i Kb^2 = {-2 * n * (n - 1)} i Kb^2); '
        f'solution: {len(sol)} terms')
    q[n] = qn.compose(Xn, sol).compose(V[f'Xb{n}'], cj(sol))
    # the solved pure parts vanish, both of them
    _, _, _, _, _, S = residuals(qs + q[n], N)
    assert not coef(S, 0, n - 2) and not coef(S, n - 2, 0)
log('chi built:', {k: len(v) for k, v in q.items()})

qs = sum(q.values(), R.zero)
N = MAXL - 1
F, G, H, W, Rr, S = residuals(qs, N)
log('fields:', 'F', len(F), 'G', len(G), 'H', len(H), 'W', len(W), 'R', len(Rr), 'S', len(S))
for d in range(2):
    assert not part(Rr, d), f'(H - h)_{d} != 0'
for d in range(1):
    assert not part(S, d), f'(W - w)_{d} != 0'
mine = {}
if MAXL >= 4:
    mine['L4_W11'] = coef(S, 1, 1)
    for a in range(4):
        mine[f'L4_H{a}{3 - a}'] = coef(Rr, a, 3 - a)
if MAXL >= 5:
    mine['L5_W12'] = coef(S, 1, 2)
    mine['L5_W21'] = coef(S, 2, 1)
    for a in range(5):
        mine[f'L5_H{a}{4 - a}'] = coef(Rr, a, 4 - a)

# ---------- the references, read only now
NAMEMAP = {'K0': 'K', 'Kb0': 'Kb', 'g0': 'g', 'gb0': 'gb'}


def from_terms(terms):
    out = {}
    for num, den, mon in terms:
        e = [0] * len(names)
        c = QQ_I.from_sympy(sp.Rational(num, den))
        for v, k in mon:
            if v == 'I':
                c = c * i ** k
            elif v == 'u0':
                e[ix['K']] -= k
            elif v == 'ub0':
                e[ix['Kb']] -= k
            else:
                e[ix[NAMEMAP.get(v, v)]] += k
        e = tuple(e)
        out[e] = out.get(e, QQ_I.zero) + c
    return R.from_dict({e: c for e, c in out.items() if c})


ok = True
# level 3: (H - h)_2 = C3 (Z^2/(2K^2) + Z Zb/(K Kb) + Zb^2/(2 Kb^2)), C3 from X64
src = (ROOT / 'swarm/X64/lane/polys/C3.txt').read_text()
C3 = R.zero
for nm_old, nm_new in NAMEMAP.items():
    src = src.replace(nm_old, nm_new)
C3 = R.from_expr(sp.sympify(src.replace('^', '**'), locals={**{n: sp.Symbol(n) for n in names}, 'I': sp.I}))
shape = (Z * Kinv + Zb * Kbinv) ** 2 / 2
same = (part(Rr, 2) == C3 * shape)
ok &= same
log('level 3: (H - h)_2 = C3 * shape' if same else 'level 3: C3 DIFFERS')
same = not part(S, 1)
ok &= same
log('level 3: (W - w)_1 = 0 after the sextupole' if same else 'level 3: (W - w)_1 != 0')
rows = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
for name, terms in rows.items():
    if name not in mine:
        continue
    diff = mine[name] - from_terms(terms)
    same = not diff
    ok &= same
    log(name, f'agrees symbolically ({len(mine[name])} terms)' if same else f'DIFFERS: {len(diff)} terms of difference')
if MAXL >= 5:
    for nm, (p_, q_) in (('W03', (0, 3)), ('W30', (3, 0))):
        same = not coef(S, p_, q_)
        ok &= same
        log(nm, 'zero after the quintupole' if same else 'NOT zero')
log('ALL AGREE' if ok else 'MISMATCH')
sys.exit(0 if ok else 1)
