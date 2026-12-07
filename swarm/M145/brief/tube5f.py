"""M145 brief writer, first test: the rows of levels 3-5 from X60's tube-operator form, symbolically (flint version).

Same mathematics as tube5.py (which is the readable sympy version and agrees at level 3), with fibre polynomials stored
as {(deg Z, deg Zb): coefficient} and coefficients a + I b, a, b in Q[jets] (python-flint fmpq_mpoly), u = 1/K and
ub = 1/Kb reduced by K u = Kb ub = 1 after every product.

Self-contained: no row, multipole or code of M126, X64, X73 is used to build anything. chi = s + q2 + ... + q5 in a
Bishop tube, Z = xi1 + i xi2, the jets K, Kb, g, gb, Q_j, Qb_j with the level-2 derivation (bars independent).
  a Lap chi = (chi_s/a)_s + a Lap_v chi - <k, d_v chi>, a = 1 - P, P = <k, xi>    (Laplace, degree by degree)
  F = (chi_s/a)^2 + |d_v chi|^2,  B.grad f = (chi_s/a^2) f_s + <d_v chi, d_v f>,
  a W = chi_s [F,G] + F_s [G,chi] + G_s [chi,F]                                 (X60 result.md (2)-(5))
The harmonic part (X_n Zb^n + Xb_n Z^n)/2 of q_n is solved from the pure parts of (W - w(F,G))_{n-2}.
Profiles: h(1,0) = 0, h_G from (D) h_G = G (log w)_F + h (log w)_G; w = w0 exp(L), w0 = W_0.
At the end every row of swarm/X73/brief/res_L45.json and X64's C3 are compared symbolically (difference exactly 0).

Usage: swarm/sw run M145 swarm/M145/brief/tube5f.py [--max-level 5] [--neg hFFGG|laplace|area]
"""
import sys, json, math, time
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
MAXL = int(sys.argv[sys.argv.index('--max-level') + 1]) if '--max-level' in sys.argv else 5
# negative controls: hFFGG (h_FFGG from (D) plus 1: only the five L5_H rows may change); laplace (drop -<k, d_v chi>);
# area (W without the term G_s [chi, F])
NEG = sys.argv[sys.argv.index('--neg') + 1] if '--neg' in sys.argv else None


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


NQ = 10
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
MULT = ['X3', 'Xb3', 'X4', 'Xb4', 'X5', 'Xb5']
names = ['K', 'Kb', 'u', 'ub', 'g', 'gb'] + CONSTS + [f'Q{j}' for j in range(NQ)] + [f'Qb{j}' for j in range(NQ)]
names += MULT + ['DUMMY']
ctx = fmpq_mpoly_ctx.get(tuple(names))
gens = ctx.gens()
V = dict(zip(names, gens))
ix = {n: j for j, n in enumerate(names)}
iK, iKb, iu, iub = ix['K'], ix['Kb'], ix['u'], ix['ub']
ZERO, ONE = ctx.constant(0), ctx.constant(1)


def lnorm(p):
    """normal form in Q[...]/(K u - 1, Kb ub - 1)"""
    d = p.to_dict()
    if not any((e[iK] and e[iu]) or (e[iKb] and e[iub]) for e in d):
        return p
    out = {}
    for e, c in d.items():
        e = list(e)
        m = min(e[iK], e[iu]); e[iK] -= m; e[iu] -= m
        m = min(e[iKb], e[iub]); e[iKb] -= m; e[iub] -= m
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    return ctx.from_dict({e: c for e, c in out.items() if c != 0})


class C:
    """a + I b"""
    __slots__ = ('a', 'b')

    def __init__(s, a=ZERO, b=ZERO):
        s.a, s.b = a, b

    def __add__(s, o):
        return C(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return C(s.a - o.a, s.b - o.b)

    def __neg__(s):
        return C(-s.a, -s.b)

    def __mul__(s, o):
        if isinstance(o, C):
            return C(lnorm(s.a * o.a - s.b * o.b), lnorm(s.a * o.b + s.b * o.a))
        return C(s.a * o, s.b * o)          # rational scalar

    def iszero(s):
        return s.a.is_zero() and s.b.is_zero()

    def __len__(s):
        return len(s.a.coeffs()) + len(s.b.coeffs())


CI = C(ZERO, ONE)


def cr(p):
    return C(p, ZERO)


# level-2 derivation; dot Z = dot Zb = 0 (parallel frame)
Kj, Kbj, gj, gbj, Q0, Qb0, hF = (V[n] for n in ('K', 'Kb', 'g', 'gb', 'Q0', 'Qb0', 'hF'))
RULES = {'K': gj - 2 * Kbj * Q0, 'Kb': gbj - 2 * Kj * Qb0, 'g': hF * Kj - 2 * gbj * Q0, 'gb': hF * Kbj - 2 * gj * Qb0}
RULES['u'] = -V['u'] ** 2 * RULES['K']
RULES['ub'] = -V['ub'] ** 2 * RULES['Kb']
for st in ('Q', 'Qb'):
    for j in range(NQ - 1):
        RULES[f'{st}{j}'] = V[f'{st}{j + 1}']
for n_ in MULT:          # an unsolved multipole: its derivative is marked and must not reach what solves it
    RULES[n_] = V['DUMMY']
RULES = {ix[k]: v for k, v in RULES.items()}
TOP = (ix[f'Q{NQ - 1}'], ix[f'Qb{NQ - 1}'])


def Dp(p):
    out = ZERO
    for j, r in RULES.items():
        dp = p.derivative(j)
        if not dp.is_zero():
            out += dp * r
    for e in p.monoms():
        assert e[TOP[0]] == 0 and e[TOP[1]] == 0, 'raise NQ'
    return lnorm(out)


# complex conjugation: swap the barred jets, I -> -I, Z <-> Zb
SW = list(range(len(names)))
for l, r in [('K', 'Kb'), ('u', 'ub'), ('g', 'gb'), ('X3', 'Xb3'), ('X4', 'Xb4'), ('X5', 'Xb5')] + \
        [(f'Q{j}', f'Qb{j}') for j in range(NQ)]:
    SW[ix[l]], SW[ix[r]] = ix[r], ix[l]
SWG = [gens[SW[j]] for j in range(len(names))]


def sig(p):
    return p.compose(*SWG)


# ---------- fibre series {(p, q): C}
def s_add(*As):
    out = {}
    for A in As:
        for k, v in A.items():
            out[k] = out[k] + v if k in out else v
    return {k: v for k, v in out.items() if not v.iszero()}


def s_scale(A, c):        # c: rational or C
    return {k: (v * c) for k, v in A.items()}


def s_neg(A):
    return {k: -v for k, v in A.items()}


def s_mul(A, B, N):
    out = {}
    for (p1, q1), a in A.items():
        for (p2, q2), b in B.items():
            k = (p1 + p2, q1 + q2)
            if k[0] + k[1] > N:
                continue
            t = a * b
            out[k] = out[k] + t if k in out else t
    return {k: v for k, v in out.items() if not v.iszero()}


def s_tr(A, N):
    return {k: v for k, v in A.items() if k[0] + k[1] <= N}


def s_part(A, d):
    return {k: v for k, v in A.items() if k[0] + k[1] == d}


def s_dZ(A):
    return {(p - 1, q): v * p for (p, q), v in A.items() if p}


def s_dZb(A):
    return {(p, q - 1): v * q for (p, q), v in A.items() if q}


def s_dot(A):
    out = {k: C(Dp(v.a), Dp(v.b)) for k, v in A.items()}
    return {k: v for k, v in out.items() if not v.iszero()}


def s_cj(A):
    return {(q, p): C(sig(v.a), -sig(v.b)) for (p, q), v in A.items()}


def inner(A, B, N):        # <d_v a, d_v b> = 2 (a_Z b_Zb + a_Zb b_Z)
    return s_scale(s_add(s_mul(s_dZ(A), s_dZb(B), N), s_mul(s_dZb(A), s_dZ(B), N)), 2)


def area(A, B, N):         # [a, b] = 2 i (a_Zb b_Z - a_Z b_Zb)
    return s_scale(s_add(s_mul(s_dZb(A), s_dZ(B), N), s_neg(s_mul(s_dZ(A), s_dZb(B), N))), C(ZERO, 2 * ONE))


def lap(A):
    return s_scale(s_dZ(s_dZb(A)), 4)


def invlap(A):
    return {(p + 1, q + 1): v * fmpq(1, 4 * (p + 1) * (q + 1)) for (p, q), v in A.items()}


ONE_S = {(0, 0): cr(ONE)}
P = {(0, 1): cr(Kj * fmpq(1, 2)), (1, 0): cr(Kbj * fmpq(1, 2))}        # (K Zb + Kb Z)/2


def harmonic(X, n):        # (X Zb^n + cj(X) Z^n)/2, X = a + I b with a, b jet polynomials (or one jet polynomial)
    X = X if isinstance(X, C) else cr(X)
    return {(0, n): X * fmpq(1, 2), (n, 0): C(sig(X.a), -sig(X.b)) * fmpq(1, 2)}


def inv_a(N):
    out, pk = dict(ONE_S), dict(ONE_S)
    for _ in range(N):
        pk = s_mul(pk, P, N)
        out = s_add(out, pk)
    return out


# ---------- profiles from (D)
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
        Hc[(a, b + 1)] = sp.expand(sp.Poly(rhs, fs, Gs).coeff_monomial(fs ** a * Gs ** b)
                                   * math.factorial(a) * math.factorial(b))


def to_jet(expr):
    expr = sp.expand(expr)
    out = ZERO
    for term in sp.Add.make_args(expr):
        c, rest = term.as_coeff_Mul()
        m = ONE
        for f_, e_ in rest.as_powers_dict().items():
            if f_ != 1:
                m = m * V[str(f_)] ** int(e_)
        out += m * fmpq(int(sp.Rational(c).p), int(sp.Rational(c).q))
    return out


HR = {k: cr(to_jet(v)) for k, v in Hc.items() if v != 0}
if NEG == 'hFFGG':
    HR[(2, 2)] = HR[(2, 2)] + cr(ONE)
LR = {k: cr(V[nm]) for k, nm in Lsym.items()}
log('h jets from (D):', {k: str(v) for k, v in Hc.items() if k[1] > 0})


def compose(f, G, coeffs, N):
    fp, Gp = [ONE_S], [ONE_S]
    for _ in range(N):
        fp.append(s_mul(fp[-1], f, N))
        Gp.append(s_mul(Gp[-1], G, N))
    out = {}
    for (a, b), c in coeffs.items():
        if a + b <= N:
            out = s_add(out, s_scale(s_mul(fp[a], Gp[b], N), c * fmpq(1, math.factorial(a) * math.factorial(b))))
    return out


def fields(qs, N, need_H=True):
    """F, G, H to fibre degree N, W to degree N-1; qs = fibre part of chi (degrees >= 2, up to N+1)."""
    ia = inv_a(N)
    chis = s_add(ONE_S, s_dot(s_tr(qs, N)))
    u = s_mul(chis, ia, N)               # chi_s / a
    u2 = s_mul(u, ia, N)                 # chi_s / a^2
    F = s_add(s_mul(u, u, N), inner(qs, qs, N))

    def B(f):
        return s_add(s_mul(u2, s_dot(f), N), inner(qs, f, N))
    G = B(F)
    H = B(G) if need_H else None
    M = N - 1
    aW = s_add(s_mul(chis, area(F, G, M), M), s_mul(s_dot(F), area(G, qs, M), M),
               {} if NEG == 'area' else s_mul(s_dot(G), area(qs, F, M), M))
    W = s_mul(ia, aW, M)
    return F, G, H, W


def residuals(qs, N, need_H=True):
    F, G, H, W = fields(qs, N, need_H)
    w0 = W.get((0, 0), cr(ZERO))
    f = s_add(F, s_neg(ONE_S))
    Rr = s_add(H, s_neg(compose(f, G, HR, N))) if need_H else None
    L = compose(f, G, LR, N - 1)
    ex, Lk, fac = dict(ONE_S), dict(ONE_S), 1
    for k in range(1, N):
        Lk = s_mul(Lk, L, N - 1)
        fac *= k
        ex = s_add(ex, s_scale(Lk, fmpq(1, fac)))
    S = s_add(W, s_neg(s_scale(ex, w0)))
    return F, G, H, W, Rr, S


def has_var(c, name):
    j = ix[name]
    return any(e[j] for e in c.a.monoms()) or any(e[j] for e in c.b.monoms())


# ---------- build chi degree by degree
q = {2: harmonic(V['Q0'], 2)}
for n in range(3, MAXL + 1):
    qs = s_add(*q.values())
    N = n - 1
    ia = inv_a(N)
    chis = s_add(ONE_S, s_dot(qs))
    E = s_add(s_dot(s_mul(chis, ia, N)), s_mul(s_add(ONE_S, s_neg(P)), lap(qs), N),
              {} if NEG == 'laplace' else s_neg(inner(P, qs, N)))
    E = s_tr(E, N)
    assert not any(k[0] + k[1] < n - 2 for k in E), f'Laplace fails below degree {n - 2}'
    Xn, Xbn = f'X{n}', f'Xb{n}'
    qn = s_add(invlap(s_neg(s_part(E, n - 2))), harmonic(V[Xn], n))
    _, _, _, _, _, S = residuals(s_add(qs, qn), N, need_H=False)
    assert not any(has_var(v, 'DUMMY') for v in S.values()), 'a derivative of the unsolved multipole reached S'
    pure = S[(0, n - 2)]
    alpha = C(pure.a.derivative(ix[Xn]), pure.b.derivative(ix[Xn]))
    rest = C(pure.a - alpha.a * V[Xn], pure.b - alpha.b * V[Xn])
    assert not has_var(rest, Xn) and not has_var(pure, Xbn), 'pure part not linear in X_n alone'
    # alpha should be c i Kb^2 (M126 Lemma 4.2: c = -2n(n-1)); then X_n = -rest / alpha = rest * i ub^2 / c
    assert alpha.a.is_zero() and len(alpha.b.coeffs()) == 1, alpha.b
    (em, cm), = list(alpha.b.terms())
    assert em == tuple(2 if j == iKb else 0 for j in range(len(names))), em
    log(f'n={n}: pure coefficient of X_n = {cm} i Kb^2 (M126 Lemma 4.2: {-2 * n * (n - 1)} i Kb^2)')
    sol = rest * C(ZERO, V['ub'] ** 2 * (1 / cm))           # -rest / (cm i Kb^2) = rest * i ub^2 / cm
    q[n] = s_add(invlap(s_neg(s_part(E, n - 2))), harmonic(sol, n))
    _, _, _, _, _, S = residuals(s_add(qs, q[n]), N, need_H=False)
    assert (0, n - 2) not in S and (n - 2, 0) not in S, 'pure parts not killed'
    log(f'  q{n}: {sum(len(v) for v in q[n].values())} terms; X_{n}: {len(sol)} terms'
        f'{" (real coefficients)" if sol.b.is_zero() else ""}')

qs = s_add(*q.values())
N = MAXL - 1
F, G, H, W, Rr, S = residuals(qs, N)
log('fields:', {nm: sum(len(v) for v in A.values()) for nm, A in (('F', F), ('G', G), ('H', H), ('W', W),
                                                                   ('R', Rr), ('S', S))})
assert not any(k[0] + k[1] < 2 for k in Rr), '(H - h) below degree 2'
assert not any(k[0] + k[1] < 1 for k in S), '(W - w)_0'
mine = {}
if MAXL >= 4:
    mine['L4_W11'] = S.get((1, 1))
    for a in range(4):
        mine[f'L4_H{a}{3 - a}'] = Rr.get((a, 3 - a))
if MAXL >= 5:
    mine['L5_W12'] = S.get((1, 2))
    mine['L5_W21'] = S.get((2, 1))
    for a in range(5):
        mine[f'L5_H{a}{4 - a}'] = Rr.get((a, 4 - a))

# ---------- the references, read only now
NAMEMAP = {'K0': 'K', 'Kb0': 'Kb', 'u0': 'u', 'ub0': 'ub', 'g0': 'g', 'gb0': 'gb'}


def from_terms(terms):
    re_, im_ = ZERO, ZERO
    for num, den, mon in terms:
        m = ONE
        isI = False
        for v, k in mon:
            if v == 'I':
                assert k == 1
                isI = True
            else:
                m = m * V[NAMEMAP.get(v, v)] ** k
        if isI:
            im_ += m * fmpq(num, den)
        else:
            re_ += m * fmpq(num, den)
    return C(lnorm(re_), lnorm(im_))


ok = True
src = (ROOT / 'swarm/X64/lane/polys/C3.txt').read_text().replace('^', '**')
loc = {n: sp.Symbol(m) for n, m in NAMEMAP.items()}
loc.update({n: sp.Symbol(n) for n in names})
C3 = sp.expand(sp.sympify(src, locals=loc))
assert C3.has(sp.I) is False
C3j = cr(to_jet(C3))
shape = {(2, 0): cr(V['u'] ** 2 * fmpq(1, 2)), (1, 1): cr(V['u'] * V['ub']), (0, 2): cr(V['ub'] ** 2 * fmpq(1, 2))}
pred = s_scale(shape, C3j)
R2 = s_part(Rr, 2)
same = set(pred) == set(R2) and all((pred[k] - R2[k]).iszero() for k in pred)
ok &= same
log('level 3: (H - h)_2 = C3 (Z^2/(2K^2) + Z Zb/(K Kb) + Zb^2/(2Kb^2)), C3 of X64' if same else 'level 3: C3 DIFFERS')
same = not s_part(S, 1)
ok &= same
log('level 3: (W - w)_1 = 0 after the sextupole' if same else 'level 3: (W - w)_1 != 0')
import hashlib
for f_ in ('swarm/X64/lane/polys/C3.txt', 'swarm/X73/brief/res_L45.json'):
    log('input', f_, 'sha256', hashlib.sha256((ROOT / f_).read_bytes()).hexdigest())
rows = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
for name, terms in rows.items():
    if name not in mine:
        continue
    m = mine[name] if mine[name] is not None else cr(ZERO)
    diff = m - from_terms(terms)
    same = diff.iszero()
    ok &= same
    log(name, f'agrees symbolically ({len(m)} terms)' if same else f'DIFFERS: {len(diff)} terms of difference')
if MAXL >= 5:
    for nm, k in (('W03', (0, 3)), ('W30', (3, 0))):
        same = k not in S
        ok &= same
        log(nm, 'zero after the quintupole' if same else 'NOT zero')
log('ALL AGREE' if ok else 'MISMATCH')
sys.exit(0 if ok else 1)
