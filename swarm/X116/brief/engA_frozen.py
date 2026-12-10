"""X116 brief: chart A of the M158 referee's fan (primaries x, l, z), with the rows of the frozen Lean data.

The referee's engA.py builds the raw rows (X88 export: raw C3, raw W11, W12 +- t W21).  Here the rows are the ones
the frozen statement QS.GermCellII has on a germ:
    S      = D(a) - D_a                       (field, identically 0 on a germ; delegated to engA)
    C3     = (r_2 + s_2)/2 - A                (field.txt A; r_2 = Du + u^2, s_2 = Dv + v^2: the field residual of Dv)
    W11    = D(eta) - D_e,  eta = (r_2 - s_2)/2  (field.txt D_e)
    R0_Xi, R1_W12, R2_W21, R3_H04             (rows_jet.txt at the true jets; on a germ this is psi of the chart row)
All files: swarm/M146/attach/rows/ (the statement's files; the Lean data are generated from the same export).
Every element is a polynomial in T, x, l, z, IC = 1/c, ID = 1/d, log-jets, constants (times T^-sT), cleared by
c^Nc d^Nd at the end (c, d are units on the chart), as in engA.
"""
import os
import sys
from math import comb

import flint

REV = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M158', 'review')
sys.path.insert(0, os.path.abspath(REV))
import eng  # noqa: E402
import engA as _A  # noqa: E402

PRIM = _A.PRIM
TVARS = _A.TVARS
TCTX = _A.TCTX
G = _A.G
IDX = _A.IDX
CONSTS = eng.CONSTS
QMAX = _A.QMAX

SV = ['a', 'c', 'd', 't', 'ci', 'di', 'u', 'v', 'e'] + ['r%d' % j for j in range(2, 7)] + \
     ['s%d' % j for j in range(2, 7)] + CONSTS
SCTX = flint.fmpq_mpoly_ctx.get(tuple(SV), 'lex')
SIX = {v: i for i, v in enumerate(SV)}


def to_src(terms):
    Nt = 0
    for coef, mon in terms:
        Nt = max(Nt, mon.get('ti', 0) - mon.get('t', 0))
    dct = {}
    for coef, mon in terms:
        ex = [0] * len(SV)
        for v, e in mon.items():
            if v == 'ti':
                continue
            ex[SIX[v]] += e
        ex[SIX['t']] += -mon.get('ti', 0) + Nt
        key = tuple(ex)
        assert min(key) >= 0
        dct[key] = dct.get(key, 0) + flint.fmpq(coef.numerator, coef.denominator)
    return SCTX.from_dict(dct), Nt


def Dfull(P, Dc, Dd):
    """the germ derivation on a polynomial in T, primaries, IC, ID, jets (IC = 1/c, ID = 1/d)."""
    if P == 0:
        return P
    acc = G['T'] * P.derivative(IDX['T'])
    for Pn in PRIM:
        acc += G['y' + Pn] * G[Pn] * P.derivative(IDX[Pn])
        acc += G['q2' + Pn] * P.derivative(IDX['y' + Pn])
        for j in range(2, QMAX + 1):
            dq = P.derivative(IDX['q%d%s' % (j, Pn)])
            if dq != 0:
                assert j < QMAX
                acc += G['q%d%s' % (j + 1, Pn)] * dq
    out = -flint.fmpq(1, 2) * G['l'] * acc
    out += P.derivative(IDX['IC']) * (-(G['IC'] ** 2) * Dc)
    out += P.derivative(IDX['ID']) * (-(G['ID'] ** 2) * Dd)
    return out


def build(chart='A', rows=('S',), verbose=False):
    raw_names = [r for r in rows if r in ('S', 'Sz', 'g:c', 'g:d') or r.startswith('x') or r.startswith('P')]
    out = _A.build(chart, tuple(raw_names), verbose=False) if raw_names else {}
    frozen = [r for r in rows if r not in raw_names]
    if not frozen:
        return out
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
        Dc.append(_A.Dp(Dc[-1]))
        Dd.append(_A.Dp(Dd[-1]))
    phi = [zero + 1]
    psi = [zero + 1]
    for i in range(7):
        phi.append(_A.Dp(phi[-1]) - sigma * phi[-1])
        psi.append(_A.Dp(psi[-1]) + sigma * psi[-1])
    Rn = {j: sum((comb(j, k) * Dc[k] * phi[j - k] for k in range(j + 1)), zero) for j in range(1, 7)}
    Sn = {j: sum((comb(j, k) * Dd[k] * psi[j - k] for k in range(j + 1)), zero) for j in range(1, 7)}
    IC, ID = G['IC'], G['ID']
    r = {j: Rn[j] * IC for j in Rn}
    s = {j: Sn[j] * ID for j in Sn}
    eta = (r[2] - s[2]) / 2
    sub = {'a': a, 'c': cpoly, 'd': dpoly, 't': t, 'ci': IC, 'di': ID, 'u': r[1], 'v': s[1], 'e': eta}
    for j in range(2, 7):
        sub['r%d' % j] = r[j]
        sub['s%d' % j] = s[j]
    for k in CONSTS:
        sub[k] = G[k]
    args = [sub[v_] for v_ in SV]

    def comp(text):
        P, Nt = to_src(eng.parse_poly(text))
        return P.compose(*args, ctx=TCTX), 2 * Nt

    def finish(P, sT):
        Q, Nc, Nd = _A.clear(P, cpoly, dpoly)
        return _A.ElT(Q, sT)

    fld = eng.parse_file(os.path.join(eng.ROWS, 'field.txt'))
    jet = eng.parse_file(os.path.join(eng.ROWS, 'rows_jet.txt'))
    for name in frozen:
        if name == 'C3':
            Ap, sT = comp(fld['A'])
            P = (r[2] + s[2]) / 2 * T ** sT - Ap
            out[name] = finish(P, sT)
        elif name == 'W11':
            De, sT = comp(fld['D_e'])
            P = Dfull(eta, Dc[1], Dd[1]) * T ** sT - De
            out[name] = finish(P, sT)
        elif name in jet:
            P, sT = comp(jet[name])
            out[name] = finish(P, sT)
        else:
            raise KeyError(name)
        if verbose:
            print('  built', name, len(out[name].p), flush=True)
    return out


ElT = _A.ElT
clear = _A.clear
Dp = _A.Dp
