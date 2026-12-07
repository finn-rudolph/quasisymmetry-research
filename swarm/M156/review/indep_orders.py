"""M156 referee: an independent derivative-order count for levels <= 5 (not a copy of M145's or the lane's engine).

Formulation (written from the definitions, not from M145's operator formulas):
  - real tube coordinates (s, y1, y2) along a unit-speed axis with a parallel (Bishop) frame;
    x = gamma(s) + y1 e1 + y2 e2, dx = a T ds + e1 dy1 + e2 dy2, a = 1 - k1 y1 - k2 y2 (T' = k1 e1 + k2 e2);
  - <grad f, grad g> = f_s g_s / a^2 + f_y1 g_y1 + f_y2 g_y2;
  - det(grad F, grad G, grad chi) = (1/a) det [[F_s, F_1, F_2], [G_s, G_1, G_2], [chi_s, chi_1, chi_2]];
  - Laplace: d_s(chi_s / a) + d_y1(a chi_y1) + d_y2(a chi_y2) = 0 (volume a ds dy1 dy2);
  - F = |grad chi|^2, G = <grad chi, grad F>, H = <grad chi, grad G>, W = det(grad F, grad G, grad chi);
  - h(F, G), w(F, G): Taylor polynomials at (1, 0); h(f, 0) free (hF..hFFFF), L = log(w/w0) free to order 3, and the
    G-dependence of h from div B = 0 in flow-box coordinates, h_G = G L_F + h L_G (solved here by series);
  - NO level-2 substitution: k1, k2 and every q-coefficient are free derivative chains (classical reading).

Modes:
  qfree: chi = s + q2 + q3 + q4 + q5, q2 = Re(Q Zb^2) (harmonic: Laplace at degree 0), q3..q5 GENERAL real
         homogeneous polynomials with free chains.
  cfree: q_n = P_n + Re(c_n Zb^n), P_n solved from Laplace with P_n divisible by y1^2 + y2^2, c_n free chains.
Output: per fibre coefficient [Z^a Zb^b] of R_m = (H - h(F,G))_m (m <= 4) and S_m = (W - w(F,G))_m (m <= 3), the highest
s-derivative of each chain group. Also "before cancellation" Q-orders of the rows with c_n* orders taken from the pure
parts of S_{n-2}.
Usage: SW_CORES=12-15 SW_MEM_GB=1 swarm/sw run M156 swarm/M156/review/indep_orders.py
"""
import sys, time
from fractions import Fraction
from itertools import product
from flint import fmpq_mpoly_ctx, fmpq

T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:6.1f}s]', *a, flush=True)


NC = 11                      # chain length (top index NC-1 must never be reached)
NMAX = 5                     # fibre truncation
mode = sys.argv[1] if len(sys.argv) > 1 else 'both'

CONST = ['hF', 'hFF', 'hFFF', 'hFFFF', 'L10', 'L01', 'L20', 'L11', 'L02', 'L30', 'L21', 'L12', 'L03', 'w0']
chains = {'k1': None, 'k2': None, 'Qr': None, 'Qi': None}
for n in (3, 4, 5):
    for a in range(n + 1):
        chains[f'Y{n}_{a}'] = None
    chains[f'Cr{n}'] = None
    chains[f'Ci{n}'] = None
names = list(CONST)
for c in chains:
    chains[c] = [f'{c}__{i}' for i in range(NC)]
    names += chains[c]
ctx = fmpq_mpoly_ctx.get(tuple(names))
G_ = dict(zip(names, ctx.gens()))
IX = {n: j for j, n in enumerate(names)}
ZERO, ONE = ctx.constant(0), ctx.constant(1)
TOPS = [IX[c[-1]] for c in chains.values()]
SHIFT = {}
for c in chains.values():
    for v, w in zip(c, c[1:]):
        SHIFT[IX[v]] = G_[w]


def Ds(p):
    """d/ds on a polynomial in the chains (constants are constant)."""
    if p.is_zero():
        return p
    dg = p.degrees()
    assert not any(dg[t] for t in TOPS), 'chain top reached'
    out = ZERO
    for j, nxt in SHIFT.items():
        if dg[j]:
            out += p.derivative(j) * nxt
    return out


# ---------- tube functions: {(i, j): poly} for y1^i y2^j, truncated at total degree NMAX
def t_add(*A):
    out = {}
    for X in A:
        for k, v in X.items():
            out[k] = out.get(k, ZERO) + v
    return {k: v for k, v in out.items() if not v.is_zero()}


def t_scale(A, c):
    return {k: v * c for k, v in A.items() if not (v * c).is_zero()}


def t_mul(A, B, N=NMAX):
    out = {}
    for (i1, j1), a in A.items():
        for (i2, j2), b in B.items():
            if i1 + i2 + j1 + j2 > N:
                continue
            k = (i1 + i2, j1 + j2)
            out[k] = out.get(k, ZERO) + a * b
    return {k: v for k, v in out.items() if not v.is_zero()}


def t_ds(A):
    out = {k: Ds(v) for k, v in A.items()}
    return {k: v for k, v in out.items() if not v.is_zero()}


def t_d1(A):
    return {(i - 1, j): v * i for (i, j), v in A.items() if i}


def t_d2(A):
    return {(i, j - 1): v * j for (i, j), v in A.items() if j}


def t_deg(A, m):
    return {k: v for k, v in A.items() if k[0] + k[1] == m}


def t_trunc(A, m):
    return {k: v for k, v in A.items() if k[0] + k[1] <= m}


def c0(name, i=0):
    return G_[chains[name][i]]


k1, k2 = c0('k1'), c0('k2')
ONE_T = {(0, 0): ONE}
Pk = {(1, 0): k1, (0, 1): k2}                  # P = k1 y1 + k2 y2, a = 1 - P
A_T = t_add(ONE_T, t_scale(Pk, -1))
INV_A = dict(ONE_T)                            # 1/a = sum P^j
pw = dict(ONE_T)
for _ in range(NMAX):
    pw = t_mul(pw, Pk)
    INV_A = t_add(INV_A, pw)
INV_A2 = t_mul(INV_A, INV_A)


def zbar_pow(n):
    """(y1 - i y2)^n = A + i B as two real tube functions (rational coefficients)."""
    A, B = {}, {}
    from math import comb
    for j in range(n + 1):
        c = comb(n, j)                       # y1^(n-j) (-i y2)^j
        r = j % 4                            # (-i)^j: 1, -i, -1, i
        re, im = {0: (1, 0), 1: (0, -1), 2: (-1, 0), 3: (0, 1)}[r]
        if re:
            A[(n - j, j)] = A.get((n - j, j), 0) + c * re
        if im:
            B[(n - j, j)] = B.get((n - j, j), 0) + c * im
    return A, B


def re_c_zbar(cr, ci, n):
    """Re((cr + i ci) (y1 - i y2)^n) = cr A - ci B."""
    A, B = zbar_pow(n)
    out = {}
    for k, v in A.items():
        out[k] = out.get(k, ZERO) + cr * v
    for k, v in B.items():
        out[k] = out.get(k, ZERO) - ci * v
    return {k: v for k, v in out.items() if not v.is_zero()}


# ---------- Laplace inverse on r^2 * (homogeneous degree m)
def lap_y(A):
    return t_add(t_d1(t_d1(A)), t_d2(t_d2(A)))


def solve_r2(rhs, m):
    """find p homogeneous of degree m with Delta_y (r^2 p) = rhs (homogeneous degree m); return r^2 p."""
    import sympy as sp
    basis = [(a, m - a) for a in range(m + 1)]
    def lap_int(D):
        out = {}
        for (i, j), c in D.items():
            if i >= 2:
                out[(i - 2, j)] = out.get((i - 2, j), 0) + c * i * (i - 1)
            if j >= 2:
                out[(i, j - 2)] = out.get((i, j - 2), 0) + c * j * (j - 1)
        return out
    cols = []
    for b in basis:
        img = lap_int({(b[0] + 2, b[1]): 1, (b[0], b[1] + 2): 1})
        cols.append([img.get(bb, 0) for bb in basis])
    M = sp.Matrix(cols).T                  # M[row=basis image, col=basis preimage]
    Mi = M.inv()
    p = {}
    for ci, b in enumerate(basis):
        acc = ZERO
        for ri, bb in enumerate(basis):
            coef = Mi[ci, ri]
            if coef != 0 and bb in rhs:
                acc += rhs[bb] * fmpq(int(sp.numer(coef)), int(sp.denom(coef)))
        if not acc.is_zero():
            p[b] = acc
    return t_mul({(2, 0): ONE, (0, 2): ONE}, p)


# ---------- profile: h(f, G), L(f, G) as Taylor polynomials; h_G = G L_F + h L_G
def profile():
    import sympy as sp
    f, Gs = sp.symbols('f G')
    hF, hFF, hFFF, hFFFF = sp.symbols('hF hFF hFFF hFFFF')
    Ls = {(1, 0): 'L10', (0, 1): 'L01', (2, 0): 'L20', (1, 1): 'L11', (0, 2): 'L02', (3, 0): 'L30', (2, 1): 'L21',
          (1, 2): 'L12', (0, 3): 'L03'}
    L = sum(sp.Symbol(nm) * f ** a * Gs ** b / (sp.factorial(a) * sp.factorial(b)) for (a, b), nm in Ls.items())
    # unknown h_ab with b >= 1, a + b <= 4
    unk = {}
    h = hF * f + hFF * f ** 2 / 2 + hFFF * f ** 3 / 6 + hFFFF * f ** 4 / 24
    for a in range(5):
        for b in range(1, 5 - a):
            unk[(a, b)] = sp.Symbol(f'u{a}{b}')
            h += unk[(a, b)] * f ** a * Gs ** b / (sp.factorial(a) * sp.factorial(b))
    eq = sp.expand(sp.diff(h, Gs) - Gs * sp.diff(L, f) - h * sp.diff(L, Gs))
    # coefficients of f^a G^b with a + b <= 3 must vanish
    poly = sp.Poly(eq, f, Gs)
    eqs = [c for (a, b), c in zip(poly.monoms(), poly.coeffs()) if a + b <= 3]
    sol = sp.solve(eqs, list(unk.values()), dict=True)
    assert len(sol) == 1
    h = sp.expand(h.subs(sol[0]))
    w_over = sp.expand(sp.series(sp.exp(L), f, 0, 4).removeO())     # crude: re-truncate below
    # exp(L) to total degree 3 in (f, G)
    t = sp.Symbol('t')
    eL = sp.expand(sp.series(sp.exp(L.subs({f: t * f, Gs: t * Gs})), t, 0, 4).removeO().subs(t, 1))
    hpoly = sp.Poly(h, f, Gs)
    wpoly = sp.Poly(eL, f, Gs)
    return hpoly, wpoly, sol[0]


def sym_to_ctx(expr):
    import sympy as sp
    expr = sp.expand(expr)
    out = ZERO
    for term in sp.Add.make_args(expr):
        c, rest = term.as_coeff_Mul()
        m = ctx.constant(fmpq(int(sp.numer(c)), int(sp.denom(c))))
        for fac in sp.Mul.make_args(rest):
            if fac == 1:
                continue
            b, e = fac.as_base_exp()
            m = m * G_[str(b)] ** int(e)
        out += m
    return out


def compose_profile(poly, fT, GT, N):
    """sum c_ab f^a G^b with tube functions fT, GT; truncated at fibre degree N."""
    out = {}
    powf = {0: dict(ONE_T)}
    powG = {0: dict(ONE_T)}
    for (a, b), c in zip(poly.monoms(), poly.coeffs()):
        while a not in powf:
            k = max(powf)
            powf[k + 1] = t_mul(powf[k], fT, N)
        while b not in powG:
            k = max(powG)
            powG[k + 1] = t_mul(powG[k], GT, N)
        cc = sym_to_ctx(c)
        out = t_add(out, t_scale(t_mul(powf[a], powG[b], N), cc))
    return out


# ---------- orders
GROUPS = {'K': ['k1', 'k2'], 'Q': ['Qr', 'Qi'], 'q3': [f'Y3_{a}' for a in range(4)],
          'q4': [f'Y4_{a}' for a in range(5)], 'q5': [f'Y5_{a}' for a in range(6)],
          'c3': ['Cr3', 'Ci3'], 'c4': ['Cr4', 'Ci4'], 'c5': ['Cr5', 'Ci5']}


def orders(*polys):
    res = {}
    for g, cl in GROUPS.items():
        best = None
        for p in polys:
            if p.is_zero():
                continue
            dg = p.degrees()
            for c in cl:
                for i, v in enumerate(chains[c]):
                    if dg[IX[v]]:
                        best = i if best is None else max(best, i)
        res[g] = best
    return res


def to_Z(A, m):
    """real tube function, degree-m part -> {(a, b): (re, im)} coefficients of Z^a Zb^b."""
    # y1 = (Z + Zb)/2, y2 = (Z - Zb)/(2i) = -i (Z - Zb)/2
    from math import comb
    out = {}
    for (i, j), v in t_deg(A, m).items():
        # (Z + Zb)^i (Z - Zb)^j / 2^(i+j) * (-i)^j
        for p in range(i + 1):
            for q in range(j + 1):
                c = Fraction(comb(i, p) * comb(j, q) * (-1) ** (j - q), 2 ** (i + j))
                a, b = p + q, (i - p) + (j - q)          # Z^(p+q) Zb^(i-p + j-q)
                r = j % 4
                re, im = {0: (1, 0), 1: (0, -1), 2: (-1, 0), 3: (0, 1)}[r]
                cur = out.get((a, b), (ZERO, ZERO))
                cf = fmpq(c.numerator, c.denominator)
                out[(a, b)] = (cur[0] + v * (cf * re), cur[1] + v * (cf * im))
    return {k: v for k, v in out.items() if not (v[0].is_zero() and v[1].is_zero())}


def run(md):
    log(f'mode {md}: building chi')
    Qr, Qi = c0('Qr'), c0('Qi')
    q = {2: re_c_zbar(Qr, Qi, 2)}
    chi_y = None
    if md == 'qfree':
        for n in (3, 4, 5):
            q[n] = {(a, n - a): c0(f'Y{n}_{a}') for a in range(n + 1)}
    else:
        # Laplace degree by degree: Delta_y q_{m+2} = -[d_s(chi_s/a)]_m + [P Delta_y chi]_m + [k . grad_y chi]_m
        for m in (1, 2, 3):
            chi = t_add(*[q[j] for j in q])
            chis = t_add(ONE_T, t_ds(chi))
            t1 = t_ds(t_mul(chis, INV_A))
            t2 = t_mul(Pk, lap_y(chi))
            t3 = t_add(t_scale(t_d1(chi), k1), t_scale(t_d2(chi), k2))
            rhs = t_deg(t_add(t_scale(t1, -1), t2, t3), m)
            Pn = solve_r2(rhs, m)
            n = m + 2
            q[n] = t_add(Pn, re_c_zbar(c0(f'Cr{n}'), c0(f'Ci{n}'), n))
            log(f'  P_{n}: orders {orders(*Pn.values())}')
        # check Laplace through degree 3
        chi = t_add(*[q[j] for j in q])
        chis = t_add(ONE_T, t_ds(chi))
        lapl = t_add(t_ds(t_mul(chis, INV_A)), t_d1(t_mul(A_T, t_d1(chi))), t_d2(t_mul(A_T, t_d2(chi))))
        for m in range(4):
            assert not t_deg(lapl, m), f'Laplace fails at degree {m}'
        log('  Laplace holds through fibre degree 3')
    chi = t_add(*[q[j] for j in q])
    chis = t_add(ONE_T, t_ds(chi))
    chi1, chi2 = t_d1(chi), t_d2(chi)

    def grad_dot(fs, f1, f2, gs, g1, g2):
        return t_add(t_mul(t_mul(fs, gs), INV_A2), t_mul(f1, g1), t_mul(f2, g2))

    F = grad_dot(chis, chi1, chi2, chis, chi1, chi2)
    assert F.get((0, 0)) == ONE
    log('  F built', sum(len(v.terms()) if hasattr(v, 'terms') else 0 for v in F.values()) if False else '')
    Fs, F1, F2 = t_ds(F), t_d1(F), t_d2(F)
    Gf = grad_dot(chis, chi1, chi2, Fs, F1, F2)
    Gf = t_trunc(Gf, 4)              # exact only through degree 4 (q6 omitted)
    log('  G built')
    Gs_, G1, G2 = t_ds(Gf), t_d1(Gf), t_d2(Gf)
    H = t_trunc(grad_dot(chis, chi1, chi2, Gs_, G1, G2), 4)
    log('  H built')
    # W = (1/a) det [[Fs,F1,F2],[Gs,G1,G2],[chis,chi1,chi2]]
    det = t_add(t_mul(Fs, t_add(t_mul(G1, chi2, 4), t_scale(t_mul(G2, chi1, 4), -1)), 4),
                t_scale(t_mul(F1, t_add(t_mul(Gs_, chi2, 4), t_scale(t_mul(G2, chis, 4), -1)), 4), -1),
                t_mul(F2, t_add(t_mul(Gs_, chi1, 4), t_scale(t_mul(G1, chis, 4), -1)), 4))
    W = t_trunc(t_mul(INV_A, det, 3), 3)
    log('  W built')
    hpoly, wpoly, hsol = profile()
    fT = t_add(F, t_scale(ONE_T, -1))
    hFG = compose_profile(hpoly, t_trunc(fT, 4), Gf, 4)
    wFG = t_scale(compose_profile(wpoly, t_trunc(fT, 3), t_trunc(Gf, 3), 3), G_['w0'])
    R = t_add(H, t_scale(hFG, -1))
    S = t_add(W, t_scale(wFG, -1))
    res = {}
    global POLYS
    POLYS = {}
    for m in range(0, 5):
        for (a, b), (re, im) in sorted(to_Z(R, m).items()):
            res[('R', m, a, b)] = orders(re, im)
            POLYS[('R', m, a, b)] = (re, im)
    for m in range(0, 4):
        for (a, b), (re, im) in sorted(to_Z(S, m).items()):
            res[('S', m, a, b)] = orders(re, im)
            POLYS[('S', m, a, b)] = (re, im)
    return res, hsol


def top_check(seed):
    """after-cancellation top Q-coefficients of c_n* and of the rows, as real 2x2 maps at a random rational point."""
    import random
    import sympy as sp
    rnd = random.Random(seed)
    vals = [fmpq(rnd.randint(-9, 9) or 1, rnd.randint(1, 7)) for _ in names]

    def jac(key, pair):
        re, im = POLYS[key]
        xr, xi = (IX[v] for v in pair)
        rows = []
        for p in (re, im):
            rows.append([sp.Rational(str(p.derivative(xr)(*vals))) if not p.derivative(xr).is_zero() else 0,
                         sp.Rational(str(p.derivative(xi)(*vals))) if not p.derivative(xi).is_zero() else 0])
        return sp.Matrix(rows)

    ch = lambda nm, i: (chains[nm[0]][i], chains[nm[1]][i])
    piv = {n: jac(('S', n - 2, 0, n - 2), ch((f'Cr{n}', f'Ci{n}'), 0)) for n in (3, 4, 5)}
    A = jac(('S', 1, 0, 1), ch(('Qr', 'Qi'), 2))
    B = jac(('S', 2, 0, 2), ch(('Cr3', 'Ci3'), 2))
    Cm = jac(('S', 3, 0, 3), ch(('Cr4', 'Ci4'), 2))
    T3 = -piv[3].inv() * A
    T4 = -piv[4].inv() * B * T3
    T5 = -piv[5].inv() * Cm * T4
    log(f'   seed {seed}: det pivots {[piv[n].det() for n in (3, 4, 5)]}')
    log(f'   top Q-coefficient maps: c3* (Q\'\') {list(T3)}; c4* (Q^(4)) nonzero {T4 != sp.zeros(2)}; '
        f'c5* (Q^(6)) nonzero {T5 != sp.zeros(2)}')
    for nm, key in (('H04', ('R', 4, 0, 4)), ('H40', ('R', 4, 4, 0))):
        E4 = jac(key, ch(('Cr4', 'Ci4'), 3))
        E5 = jac(key, ch(('Cr5', 'Ci5'), 1))
        log(f'   {nm}: Q^(7) via c4\'\'\' {list(E4 * T4)}, via c5\' {list(E5 * T5)}, sum {list(E4 * T4 + E5 * T5)}')
    for nm, key in (('H13', ('R', 4, 1, 3)), ('H31', ('R', 4, 3, 1))):
        E4 = jac(key, ch(('Cr4', 'Ci4'), 2))
        E5 = jac(key, ch(('Cr5', 'Ci5'), 0))
        log(f'   {nm}: Q^(6) via c4\'\' + c5: sum nonzero {(E4 * T4 + E5 * T5) != sp.zeros(2)}')


def fmt(o, keys):
    return '  '.join(f'{k}:{"-" if o[k] is None else o[k]}' for k in keys)


if __name__ == '__main__':
    out = {}
    for md in (['qfree', 'cfree'] if mode == 'both' else [mode]):
        res, hsol = run(md)
        out[md] = res
        keys = ['K', 'Q', 'q3', 'q4', 'q5'] if md == 'qfree' else ['K', 'Q', 'c3', 'c4', 'c5']
        log(f'== {md}: highest s-derivative per chain group, per coefficient [Z^a Zb^b] of R_m, S_m')
        for key in sorted(res):
            log(f'   {key[0]}_{key[1]} [Z^{key[2]} Zb^{key[3]}]   {fmt(res[key], keys)}')
        # k needed: q_j in C^(k+1-j) => order i of q_j needs k >= i + j - 1; K in C^(k-1) => order i needs k >= i + 1
        jmap = {'K': 2, 'Q': 2, 'q3': 3, 'q4': 4, 'q5': 5, 'c3': 3, 'c4': 4, 'c5': 5}
        for lev in (2, 3, 4, 5):
            need = 0
            for key, o in res.items():
                if (key[0] == 'R' and key[1] <= lev - 1) or (key[0] == 'S' and key[1] <= lev - 2):
                    for g, i in o.items():
                        if i is not None:
                            need = max(need, i + jmap[g] - 1)
            log(f'   {md}: raw identities of levels <= {lev} need k >= {need} from jets; field floor m+2 = {lev + 1}')
    if 'cfree' in out:
        res = out['cfree']
        # c_n* orders before cancellation, from the pure parts of S_{n-2}
        cst = {}
        for n in (3, 4, 5):
            o1 = res.get(('S', n - 2, 0, n - 2), {})
            o2 = res.get(('S', n - 2, n - 2, 0), {})
            assert o1.get(f'c{n}') == 0 and o2.get(f'c{n}') == 0, 'pivot'
            best = max(x for x in [o1.get('Q'), o2.get('Q')] if x is not None)
            for j in range(3, n):
                for o in (o1, o2):
                    if o.get(f'c{j}') is not None:
                        best = max(best, o[f'c{j}'] + cst[j])
            cst[n] = best
            log(f'   c_{n}*: Q-order before cancellation {best}; K-orders in pure S_{n-2}: {o1.get("K")}, {o2.get("K")}')
        names_rows = {('R', 2, 1, 1): 'C3', ('S', 2, 1, 1): 'W11', ('R', 3, 0, 3): 'H03', ('R', 3, 1, 2): 'H12',
                      ('R', 3, 2, 1): 'H21', ('R', 3, 3, 0): 'H30', ('S', 3, 1, 2): 'W12', ('S', 3, 2, 1): 'W21',
                      ('R', 4, 0, 4): 'H04', ('R', 4, 1, 3): 'H13', ('R', 4, 2, 2): 'H22', ('R', 4, 3, 1): 'H31',
                      ('R', 4, 4, 0): 'H40'}
        log('== rows before cancellation (c_j^(i) -> D^i c_j*, Q-order of c_j* as above); K-order of the raw coefficient')
        for key, nm in names_rows.items():
            o = res[key]
            b = o['Q'] if o['Q'] is not None else -1
            for j in (3, 4, 5):
                if o[f'c{j}'] is not None:
                    b = max(b, o[f'c{j}'] + cst[j])
            log(f'   {nm:4s} Q-order before cancellation {b}  (raw: {fmt(o, ["K", "Q", "c3", "c4", "c5"])})')
        for seed in (1, 2):
            top_check(seed)
    log('INDEP ORDERS DONE')
