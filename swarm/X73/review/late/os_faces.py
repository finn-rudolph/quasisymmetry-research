"""Late referee check of X73 one_slope.md, complex case: the unbounded-speed places over k = infinity.

Own route, different from the lane's term lists: the unreduced rows C3 and L4_W11 are evaluated EXACTLY on a model
curve in the section K = 1 (Kbar = k, g = a, gbar = a k + U, Q0 = 1/2, Qbar0 = (U + k(2a - k - l))/2, twist 2(a - k),
D k = k l), with a symbolic exponent:
  part A (l ~ L k^d, d > 0):      l = L Kd (1 + E Ks),                   Kd = k^d,  D Kd = d l Kd
  part B (l ~ -k, v = 2 Qbar0):   l = U/k + 2a - k - V M (1 + E Ks)/k,  M = k^m,   D M = m l M,   (v = V M (1 + E Ks))
with Ks = k^-s (s > 0), D Ks = -s l Ks, a correction symbol E.  The E-free part gives the leading coefficient on each
exponent range; every E-term must have exponent (at s = 0) <= the E-free top on that range, which makes the leading
coefficient valid for every Puiseux series with that leading term (corrections are sums of such terms).
Rows: X64 C3 and X73 res_L45.json (confirmed by the X73 referee, verdict 0).  The row evaluator is the X73 referee's
(cc_indep.evaluate), copied here so that cc_indep's own parts do not run.
Also: the bar-exchange symmetry of all 13 raw rows (used for the second assertion of the theorem).

Usage: swarm/sw run X73 swarm/X73/review/late/os_faces.py
"""
import json, re, sys, time
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq

T0 = time.time()
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
src = (ROOT / 'swarm/X64/lane/polys/C3.txt').read_text().replace('^', '**')
c3 = sp.Poly(sp.sympify(src))
rows['C3'] = [[int(c.p), int(c.q), [[str(g), int(e)] for g, e in zip(c3.gens, m) if e]] for m, c in c3.terms()]
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']


def evaluate(ctx, name, env, red):
    total = ctx.constant(0)
    cache = {}
    for n, d, mono in rows[name]:
        t = ctx.constant(fmpq(n, d))
        ip = 0
        for v, e in mono:
            if v == 'I':
                ip = e
                continue
            if (v, e) not in cache:
                cache[(v, e)] = red(env[v] ** e)
            t = red(t * cache[(v, e)])
        isW = '_W' in name
        assert ip % 2 == (1 if isW else 0), (name, ip)
        sgn = (-1) ** ((ip - (1 if isW else 0)) // 2)     # W rows are returned divided by i
        total = total + (t if sgn > 0 else -t)
    return red(total)


# ------------------------------------------------------------------ bar-exchange symmetry of the raw rows
def swap_name(v):
    pairs = {'K0': 'Kb0', 'g0': 'gb0', 'u0': 'ub0'}
    inv = {b: a for a, b in pairs.items()}
    if v in pairs:
        return pairs[v]
    if v in inv:
        return inv[v]
    if v.startswith('Qb'):
        return 'Q' + v[2:]
    if v.startswith('Q'):
        return 'Qb' + v[1:]
    return v


def as_dict(terms, flipG=False):
    out = {}
    for n, d, mono in terms:
        key = tuple(sorted((v, e) for v, e in mono if v != 'I'))
        ip = sum(e for v, e in mono if v == 'I')
        c = Fr(n, d) * (1 if ip % 4 in (0, 1) else -1)        # i^ip = (+-1) * i^(ip mod 2)
        c_im = ip % 2
        out[(key, c_im)] = out.get((key, c_im), 0) + c
    return out


def swapped(terms, flipG):
    new = []
    for n, d, mono in terms:
        sgn = 1
        mm = []
        for v, e in mono:
            if v == 'I':
                sgn *= (-1) ** e
                mm.append(['I', e])
                continue
            if flipG and v in CONSTS and v.count('G') % 2 == 1:
                sgn *= (-1) ** e
            mm.append([swap_name(v), e])
        new.append([sgn * n, d, mm])
    return new


print('== bar exchange (K<->Kb, g<->gb, u<->ub, Q_j<->Qb_j, i -> -i) on the raw rows; partner row H_pq <-> H_qp, '
      'W_pq <-> W_qp')


def partner(name):
    m_ = re.match(r'(L\d_[HW])(\d)(\d)$', name)
    return name if not m_ else f'{m_.group(1)}{m_.group(3)}{m_.group(2)}'


for flipG in (False, True):
    res = []
    for name in ['C3'] + [r for r in rows if r != 'C3']:
        A = as_dict(rows[partner(name)])
        B = as_dict(swapped(rows[name], flipG))
        if A == B:
            res.append(f'{name}->{partner(name)}:+')
        elif A == {k_: -v for k_, v in B.items()}:
            res.append(f'{name}->{partner(name)}:-')
        else:
            res.append(f'{name}:NO')
    print(f'  G-odd constants flipped = {flipG}:', ' '.join(res))


# ------------------------------------------------------------------ the section from the level-two equations
# Level two as in the X73 referee's independent engine (indep_engine.py): D K = g - 2 Kb Q, D g = h_F K - 2 gb Q and
# the barred pair.  Invariants: k = K Kb, a = g/K, b = gb/Kb, q = Q/K^2, qb = Qb K^2; then D K/K = a - 2 k q,
# D Kb/Kb = b - 2 qb/k, D a = h_F - a^2 - 2 k q (b - a), D b = h_F - b^2 - 2 qb (a - b)/k.
print('\n== section of one_slope.md from level two (a constant, delta = k (b - a) = U, h_F = a^2 + U)')
kk, ll, aa, UU = sp.symbols('k l a U')
bb = aa + UU / kk
q = sp.Rational(1, 2)
qb = (UU + kk * (2 * aa - kk - ll)) / 2
Db = sp.diff(bb, kk) * kk * ll                     # D b = (db/dk) D k, D k = k l
checks = {
    'D a = 0 (fixes q = 1/2)': sp.simplify(aa**2 + UU - aa**2 - 2 * kk * q * (bb - aa)),
    'l = D K/K + D Kb/Kb (fixes qb)': sp.simplify((aa - 2 * kk * q) + (bb - 2 * qb / kk) - ll),
    'D b from the barred g equation': sp.simplify(Db - (aa**2 + UU - bb**2 - 2 * qb * (aa - bb) / kk)),
    'twist D K/K = a - k': sp.simplify((aa - 2 * kk * q) - (aa - kk)),
}
for kname, val in checks.items():
    print(f'   {kname}: residual {val}')


# ------------------------------------------------------------------ the curve engine
PROF = [c for c in CONSTS if c != 'hF']


def build(part):
    names = ['k', 'ki', 'M', 'Ks', 'E', 'm', 's', 'V', 'a', 'U'] + PROF
    R = fmpq_mpoly_ctx.get(names)
    G = dict(zip(names, R.gens()))
    k, ki, M, Ks, E, m, s, V, a, U = (G[x] for x in names[:10])
    unit = k * ki - 1

    def red(f):
        return f % unit
    if part == 'A':      # M = k^d, m = d, V = L
        l = red(V * M * (1 + E * Ks))
    elif part == 'C':    # bounded speed: l = L + E k^-s (M unused), V = L
        l = red(V + E * Ks)
    else:                # M = k^m, v = V M (1 + E Ks)
        l = red(U * ki + 2 * a - k - V * M * ki * (1 + E * Ks))
    der = {'k': red(k * l), 'ki': red(-ki * l), 'M': red(m * l * M), 'Ks': red(-s * l * Ks)}

    def D(f):
        out = R.constant(0)
        for x, dx in der.items():
            out = out + f.derivative(x) * dx
        return red(out)
    env = {c: G[c] for c in PROF}
    env['hF'] = a * a + U
    env.update(K0=R.constant(1), Kb0=k, g0=a, gb0=a * k + U, u0=R.constant(1), ub0=ki,
               Q0=R.constant(fmpq(1, 2)), Qb0=red((U + k * (2 * a - k - l)) / 2))
    tw = 2 * (a - k)
    for j in range(4):
        env[f'Q{j + 1}'] = red(D(env[f'Q{j}']) + tw * env[f'Q{j}'])
        env[f'Qb{j + 1}'] = red(D(env[f'Qb{j}']) - tw * env[f'Qb{j}'])
    return R, names, env, red, l, D


def groups(f, names):
    """(e, mu, nu) -> sympy coefficient; e = deg k - deg ki, mu = deg M, nu = deg E (= deg Ks)."""
    ik, iki, iM, iKs, iE = (names.index(x) for x in ('k', 'ki', 'M', 'Ks', 'E'))
    out = {}
    for ex, c in f.terms():
        assert ex[iKs] == ex[iE], 'E and Ks must come together'
        key = (int(ex[ik]) - int(ex[iki]), int(ex[iM]), int(ex[iE]))
        t = sp.Rational(int(c.p), int(c.q))
        for i, x in enumerate(names):
            if i in (ik, iki, iM, iKs, iE) or not ex[i]:
                continue
            t *= sp.Symbol(x) ** int(ex[i])
        out[key] = out.get(key, 0) + t
    return {key: sp.expand(v) for key, v in out.items() if sp.expand(v) != 0}


def top_on(gr, lo, hi):
    """E-free leading face on the open interval (lo, hi) of the exponent parameter (None = infinite); split at every
    breakpoint; also each breakpoint inside.  Returns list of (description, exponent line(s), coefficient)."""
    lines = sorted({(e, mu) for (e, mu, nu) in gr if nu == 0})
    bps = set()
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            (e1, m1), (e2, m2) = lines[i], lines[j]
            if m1 != m2:
                x = Fr(e2 - e1, m1 - m2)
                if (lo is None or x > lo) and (hi is None or x < hi):
                    bps.add(x)
    bps = sorted(bps)
    pts = [lo] + bps + [hi]
    res = []

    def at(x):
        vals = {(e, mu): e + mu * x for (e, mu) in lines}
        mx = max(vals.values())
        best = [ln for ln, v in vals.items() if v == mx]
        return mx, best

    def eterms_ok(xa, xb, best_fun):
        # every E-term (nu >= 1) has e + mu x <= top(x) on [xa, xb] (top linear there): check endpoints / slopes
        bad = []
        for (e, mu, nu) in gr:
            if nu == 0:
                continue
            for x in (xa, xb):
                if x is None:
                    continue
                if e + mu * x > best_fun(x):
                    bad.append((e, mu, nu, x))
        return bad
    for i in range(len(pts) - 1):
        a_, b_ = pts[i], pts[i + 1]
        if a_ is None:
            mid = b_ - 1
        elif b_ is None:
            mid = a_ + 1
        else:
            mid = (a_ + b_) / 2
        mx, best = at(mid)
        assert len(best) == 1
        e0, mu0 = best[0]
        coef = sp.factor(gr[(e0, mu0, 0)])
        topf = lambda x, e0=e0, mu0=mu0: e0 + mu0 * x
        bad = eterms_ok(a_, b_, topf)
        # unbounded ends: compare slopes of E-terms with mu0
        for (e, mu, nu) in gr:
            if nu and ((a_ is None and mu < mu0) or (b_ is None and mu > mu0)):
                bad.append((e, mu, nu, 'slope'))
        res.append((f'({a_}, {b_})', f'k^({e0} + {mu0} x)', coef, bad))
        if b_ is not None and b_ != hi:
            mx, best = at(b_)
            nxt = pts[i + 2]
            mid2 = b_ + 1 if nxt is None else (b_ + nxt) / 2
            if len(best) == 1 and best[0] == (e0, mu0) and at(mid2)[1] == [(e0, mu0)]:
                continue
            coef = sp.factor(sum(gr[(e, mu, 0)] for (e, mu) in best).subs(sp.Symbol('m'), b_))
            bad = eterms_ok(b_, b_, lambda x, mx=mx: mx)
            res.append((f'x = {b_}', f'k^{mx}', coef, bad))
    return res


def report(part, rowname, lo, hi, xname):
    t = time.time()
    R, names, env, red, l, D = build(part)
    f = evaluate(R, rowname, env, red)
    gr = groups(f, names)
    sub = {'m': sp.Symbol(xname)} if True else {}
    print(f'-- part {part}, {rowname}{" (divided by i)" if "_W" in rowname else ""}: {len(f)} terms, '
          f'{len(gr)} (e, mu, nu) groups, {time.time() - t:.1f} s')
    for rng, face, coef, bad in top_on(gr, lo, hi):
        coef = coef.subs({sp.Symbol('m'): sp.Symbol(xname)})
        if part in 'AC':
            coef = coef.subs({sp.Symbol('V'): sp.Symbol('L')})
        print(f'   {xname} in {rng}: leading {face.replace("x", xname)}: {coef};  E-terms above it: {bad if bad else "none"}')
    return f, gr


print('\n== part A: l ~ L k^d, d > 0 (curve l = L k^d (1 + E k^-s)); unreduced C3')
report('A', 'C3', Fr(0), None, 'd')
print('\n== part B: l ~ -k, v = 2 Qbar0 = V k^m (1 + E k^-s), m < 2; unreduced C3 and L4_W11')
for rn in ('C3', 'L4_W11'):
    report('B', rn, None, Fr(2), 'm')
print('\n== part C (cross-check of the bounded case): l = L + E k^-s; unreduced C3, L4_W11, L4_H03 (M absent)')
eqs = []
for rn in ('C3', 'L4_W11', 'L4_H03'):
    f, gr = report('C', rn, None, Fr(0), 'x')
    e0 = max(e for (e, mu, nu) in gr if nu == 0)
    eqs.append(sp.expand(gr[(e0, 0, 0)].subs(sp.Symbol('V'), sp.Symbol('L'))))
L_, a_, U_ = sp.symbols('L a U')
Gb = sp.groebner(eqs + [U_ * sp.Symbol('Ui') - 1], L_, a_, U_, sp.Symbol('Ui'), order='lex')
print('   Groebner basis of the three leading coefficients with U invertible:', list(Gb.exprs))
print(f'\ntotal {time.time() - T0:.1f} s')
