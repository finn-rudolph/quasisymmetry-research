"""Referee engine, chart A (the lane's main chart, here from X88's section; own code).

Primaries x, l, z (Puiseux in T = sqrt t), D = -(l/2) theta, log-jets y_P, q_jP as in eng.py.
c = (2x - l + z + beta t)/4, d = (2x - l - z - beta t)/4, beta = -dl/2 (polynomials in the primaries);
sigma = dl t + 2(c - d);  u = Dc/c - sigma, v = Dd/d + sigma.
With D Phi = -sigma Phi, the Riccati jets are r_j = D^j(c Phi)/(c Phi) = (1/c) sum_k binom(j,k) D^k(c) phi_(j-k),
phi_0 = 1, phi_(i+1) = D phi_i - sigma phi_i; likewise s_j = (1/d) sum_k binom(j,k) D^k(d) psi_(j-k), psi_1 = sigma.
So every raw row (X88 section, jet form) is a polynomial in the primaries, their jets, IC = 1/c, ID = 1/d, T^(+-1);
it is cleared by c^Nc d^Nd (c, d != 0 on U): the row used for the faces is that polynomial.
Sub-charts: A (x, z not identically 0), Ax0 (x == 0), Az0 (z == 0).
"""
import os, sys
from fractions import Fraction
from math import comb
import flint

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng

CONSTS = eng.CONSTS
PRIM = ['x', 'l', 'z']
QMAX = 10
YV = ['y' + P for P in PRIM]
QV = ['q%d%s' % (j, P) for P in PRIM for j in range(2, QMAX + 1)]
TVARS = ['T'] + PRIM + ['IC', 'ID'] + YV + QV + CONSTS
TCTX = flint.fmpq_mpoly_ctx.get(tuple(TVARS), 'lex')
G = dict(zip(TVARS, TCTX.gens()))
IDX = {v: i for i, v in enumerate(TVARS)}

SVARS = ['a', 'c', 'd', 't', 'ci', 'di', 'u', 'v'] + ['r%d' % j for j in range(2, 7)] + ['s%d' % j for j in range(2, 7)] + CONSTS
SCTX = flint.fmpq_mpoly_ctx.get(tuple(SVARS), 'lex')
SIDX = {v: i for i, v in enumerate(SVARS)}


def Dp(P):
    if P == 0:
        return P
    assert P.derivative(IDX['IC']) == 0 and P.derivative(IDX['ID']) == 0
    acc = G['T'] * P.derivative(IDX['T'])
    for Pn in PRIM:
        acc += G['y' + Pn] * G[Pn] * P.derivative(IDX[Pn])
        acc += G['q2' + Pn] * P.derivative(IDX['y' + Pn])
        for j in range(2, QMAX + 1):
            dq = P.derivative(IDX['q%d%s' % (j, Pn)])
            if dq != 0:
                assert j < QMAX
                acc += G['q%d%s' % (j + 1, Pn)] * dq
    return -flint.fmpq(1, 2) * G['l'] * acc


def to_source(terms):
    """terms with negative t powers as ti: shift t by Nt (multiply by t^Nt)."""
    Nt = 0
    for coef, mon in terms:
        Nt = max(Nt, mon.get('ti', 0) - mon.get('t', 0))
    dct = {}
    for coef, mon in terms:
        ex = [0] * len(SVARS)
        for v, e in mon.items():
            if v == 'ti':
                continue
            ex[SIDX[v]] += e
        ex[SIDX['t']] += -mon.get('ti', 0) + Nt
        key = tuple(ex)
        assert min(key) >= 0
        dct[key] = dct.get(key, 0) + flint.fmpq(coef.numerator, coef.denominator)
    return SCTX.from_dict(dct), Nt


class ElT:
    """poly in T, primaries, jets, consts (no IC/ID) times T^-sT."""

    def __init__(self, p, sT):
        self.p, self.sT = p, sT

    def groups(self):
        out = {}
        for ex, cf in self.p.to_dict().items():
            ex = tuple(int(e) for e in ex)
            assert ex[IDX['IC']] == 0 and ex[IDX['ID']] == 0
            key = (ex[0] - self.sT, ex[1], ex[2], ex[3])
            rest = tuple(0 if i < 6 else ex[i] for i in range(len(ex)))
            out.setdefault(key, {})[rest] = cf
        return {k: TCTX.from_dict(v) for k, v in out.items()}


def clear(P, cpoly, dpoly):
    """sum_{i,j} coef_ij IC^i ID^j  ->  sum coef_ij c^(Nc-i) d^(Nd-j)."""
    iC, iD = IDX['IC'], IDX['ID']
    parts = {}
    for ex, cf in P.to_dict().items():
        ex = tuple(int(e) for e in ex)
        i, j = ex[iC], ex[iD]
        ex2 = list(ex)
        ex2[iC] = ex2[iD] = 0
        parts.setdefault((i, j), {})[tuple(ex2)] = cf
    Nc = max(i for i, j in parts)
    Nd = max(j for i, j in parts)
    out = TCTX.from_dict({})
    cp = {}
    dp = {}
    for (i, j), dct in parts.items():
        if Nc - i not in cp:
            cp[Nc - i] = cpoly ** (Nc - i)
        if Nd - j not in dp:
            dp[Nd - j] = dpoly ** (Nd - j)
        out += TCTX.from_dict(dct) * cp[Nc - i] * dp[Nd - j]
    return out, Nc, Nd


def build(chart='A', rows=('S', 'xC3', 'xL4_W11', 'P+1', 'P-1'), verbose=False):
    T, x, l, z = G['T'], G['x'], G['l'], G['z']
    dl = G['dl']
    zero = TCTX.from_dict({})
    if chart == 'Ax0':
        x = zero
    if chart == 'Az0':
        z = zero
    t = T ** 2
    beta = -dl / 2
    cpoly = (2 * x - l + z + beta * t) / 4
    dpoly = (2 * x - l - z - beta * t) / 4
    a = x - dl * t / 2
    sigma = dl * t + 2 * (cpoly - dpoly)
    Dc = [cpoly]
    Dd = [dpoly]
    for k in range(7):
        Dc.append(Dp(Dc[-1]))
        Dd.append(Dp(Dd[-1]))
    phi = [zero + 1]
    psi = [zero + 1]
    for i in range(7):
        phi.append(Dp(phi[-1]) - sigma * phi[-1])
        psi.append(Dp(psi[-1]) + sigma * psi[-1])
    Rn = {j: sum((comb(j, k) * Dc[k] * phi[j - k] for k in range(j + 1)), zero) for j in range(1, 7)}
    Sn = {j: sum((comb(j, k) * Dd[k] * psi[j - k] for k in range(j + 1)), zero) for j in range(1, 7)}
    IC, ID = G['IC'], G['ID']
    sub = {'a': a, 'c': cpoly, 'd': dpoly, 't': t, 'ci': IC, 'di': ID, 'u': Rn[1] * IC, 'v': Sn[1] * ID}
    for j in range(2, 7):
        sub['r%d' % j] = Rn[j] * IC
        sub['s%d' % j] = Sn[j] * ID
    for k in CONSTS:
        sub[k] = G[k]
    args = [sub[v_] for v_ in SVARS]

    def compose_raw(terms):
        P, Nt = to_source(terms)
        return ElT(P.compose(*args, ctx=TCTX), 2 * Nt)

    def cleared(el):
        Qc, Nc, Nd = clear(el.p, cpoly, dpoly)
        return ElT(Qc, el.sT)

    def compose_terms(terms):
        return cleared(compose_raw(terms))

    out = {}
    raw = {}
    for name in rows:
        if name == 'g:c':
            out[name] = ElT(cpoly, 0)
        elif name == 'g:d':
            out[name] = ElT(dpoly, 0)
        elif name == 'S':
            # D(a) - D_a with D_a from the statement's field file
            fld = eng.parse_file(os.path.join(eng.ROWS, 'field.txt'))
            Da = compose_terms(eng.parse_poly(fld['D_a']))
            assert Da.sT == 0
            out['S'] = ElT(Dp(a) - Da.p, 0)
        elif name == 'Sz':
            out['Sz'] = ElT(Dp(x) - G['hF'] + x * x - beta * t * z, 0)
        elif name.startswith('x'):
            out[name] = compose_terms(eng.x88_terms(name[1:])[1])
        elif name.startswith('P'):
            if 'W12' not in raw:
                raw['W12'] = compose_raw(eng.x88_terms('L5_W12')[1])
                raw['W21'] = compose_raw(eng.x88_terms('L5_W21')[1])
            sign = 1 if name[1] == '+' else -1
            sp_ = int(name[2:])
            A_, B_ = raw['W12'], raw['W21']
            # W12 + sign t^sp W21 ; both as poly * T^-sT ; bring to common shift
            sT = max(A_.sT, B_.sT - 2 * sp_)
            pa = A_.p * T ** (sT - A_.sT)
            pb = B_.p * T ** (sT - (B_.sT - 2 * sp_))
            out[name] = cleared(ElT(pa + sign * pb, sT))
        if verbose:
            print('  built', name, len(out[name].p), flush=True)
    return out


if __name__ == '__main__':
    import time
    t0 = time.time()
    o = build(sys.argv[1] if len(sys.argv) > 1 else 'A', tuple(sys.argv[2].split(',')) if len(sys.argv) > 2 else ('S', 'Sz', 'xC3', 'xL4_W11'), verbose=True)
    for k, v in o.items():
        print(k, 'terms', len(v.p), 'keys', len(v.groups()), '%.1fs' % (time.time() - t0))
    if 'S' in o and 'Sz' in o:
        print('S == Sz:', o['S'].p == o['Sz'].p)
