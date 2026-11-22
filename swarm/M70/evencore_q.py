"""M70 item 1 (c): the even sector by a monomial-pivot reduction (CORE10's method, K42/K58), exact over Z, (h, g, s)
symbolic, on the Q-model (qmodel.py); then the odd core N (oddcore_q.py) composed with the substitution (K45).

Even sector: the 28 invariant stage-9 conditions in the 33 even kernel coordinates. Fraction-free elimination over
Z[e, h, g, s] (fmpz_mpoly): a variable is eliminated from an equation that is linear in it with a coefficient that is an
integer times a monomial in (h, g, s) (a monomial pivot; no jet variable); the core unknowns CORE are protected. After
each substitution a polynomial is divided by its integer content and its monomial content in (h, g, s) (logged; units
off h g s = 0). Choice: constants first, then pivots of low degree, then short equations.
Then every eliminated variable is expressed in the final unknowns as M_k / Delta (Delta an integer times a monomial in
(h, g, s)), and N's entries are composed: row by row times a monomial, polynomial in the final unknowns.
Outputs: runs/evencore_q.txt (log), $M70_TMP/evencore_q.pkl (core, substitution, composed N).
usage: evencore_q.py [--nocompose]
"""
import sys, os, time, pickle, json
from math import gcd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, ROOT)
from flint import fmpz_mpoly_ctx, Ordering

TMP = os.environ.get('M70_TMP', '/tmp')
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
PAR = ('ph', 'pg', 'ps')


def coeffs_in(f, i, ctx):
    out = {}
    for mon, c in f.to_dict().items():
        k = mon[i]
        m2 = list(mon); m2[i] = 0
        out.setdefault(k, {})[tuple(m2)] = c
    return {k: ctx.from_dict(d) for k, d in out.items()}


def content_divide(f, pidx, ctx):
    """divide f by its integer content and its monomial content in the parameters; returns (f, (int, exps))"""
    if f.is_zero():
        return f, (1, None)
    c = int(f.content())
    mins = None
    for exps in f.monoms():
        e = [int(exps[k]) for k in pidx]
        mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
        if not any(mins):
            break
    if c == 1 and not any(mins):
        return f, (1, None)
    ex = [0] * len(ctx.names())
    for k, e in zip(pidx, mins):
        ex[k] = e
    q, r = divmod(f, ctx.from_dict({tuple(ex): c}))
    assert r.is_zero()
    return q, (c, mins)


def reduce_monomial(polys, ctx, protect, pidx, verbose=True):
    names = list(ctx.names())
    G = list(ctx.gens())
    jet = [i for i in range(len(names)) if i not in pidx]
    polys = [content_divide(f, pidx, ctx)[0] for f in polys if not f.is_zero()]
    elim, log = [], []
    t0 = time.time()
    while True:
        best = None
        for idx, f in enumerate(polys):
            dg = f.degrees()
            for i in jet:
                if dg[i] != 1 or names[i] in protect:
                    continue
                cf = f.derivative(i)
                if len(cf) != 1 or any(cf.degrees()[k] for k in jet):
                    continue
                key = (0 if cf.is_constant() else 1, int(cf.total_degree()), len(f))
                if best is None or key < best[0]:
                    best = (key, idx, i, cf)
        if best is None:
            break
        key, idx, i, cf = best
        f = polys[idx]
        num = -(f - G[i] * cf)
        new, conts, icont = [], [], []
        for j, g2 in enumerate(polys):
            if j == idx:
                continue
            d = int(g2.degrees()[i])
            if d:
                cs = coeffs_in(g2, i, ctx)
                acc = ctx.from_dict({})
                for kk, ck in cs.items():
                    acc = acc + ck * num ** kk * cf ** (d - kk)
                g2, cc = content_divide(acc, pidx, ctx)
                if cc[1] and any(cc[1]):
                    conts.append(tuple(cc[1]))
                if cc[0] != 1:
                    icont.append(int(cc[0]))
            if not g2.is_zero():
                new.append(g2)
        polys = new
        pe = [int(cf.degrees()[k]) for k in pidx]
        elim.append((names[i], num, cf))
        log.append(dict(var=names[i], pivot=int(cf.coeffs()[0]), pivot_exp_hgs=pe, eq_terms=len(f),
                        contents=sorted(set(conts)), int_contents=sorted(set(icont))))
        if verbose:
            print('  %2d: %-5s pivot %d h^%d g^%d s^%d (equation %d terms); monomial contents removed %s; '
                  '%d equations left, max %d terms (%.1fs)' % (len(elim), names[i], cf.coeffs()[0], *pe, len(f),
                  sorted(set(conts)), len(polys), max([len(x) for x in polys] + [0]), time.time() - t0), flush=True)
    return polys, elim, log


if __name__ == "__main__" and "--compose" not in sys.argv:
    t0 = time.time()
    Q = pickle.load(open(os.path.join(TMP, 'qmodel.pkl'), 'rb'))
    names = Q['names']
    ctx = fmpz_mpoly_ctx.get(tuple(names), Ordering.degrevlex)
    pidx = [names.index(n) for n in PAR]
    from math import lcm
    polys = []
    for lab in Q['inv_labels']:
        d = Q['inv'][lab]
        L = 1
        for c in d.values():
            L = lcm(L, c.denominator)
        polys.append(ctx.from_dict({m: int(c * L) for m, c in d.items()}))
    print('even conditions: %d, terms %d, max degree %d' % (len(polys), sum(len(f) for f in polys), max(f.total_degree() for f in polys)), flush=True)
    core, elim, log = reduce_monomial(polys, ctx, set(CORE), pidx)
    used = sorted(set(names[i] for f in core for i, d in enumerate(f.degrees()) if d and i not in pidx))
    eliminated = [e[0] for e in elim]
    free = [n for i, n in enumerate(names) if i not in pidx and n not in eliminated and n not in used]
    print('core: %d equations in %s; terms %s; total degrees %s; jet degrees %s' % (
        len(core), used, [len(f) for f in core], [int(f.total_degree()) for f in core],
        [sum(int(f.degrees()[i]) for i in range(len(names)) if i not in pidx) for f in core]), flush=True)
    print('eliminated %d: %s; free (in no equation, not eliminated): %s' % (len(elim), eliminated, free))
    print('pivots: %s' % [(e['var'], e['pivot'], e['pivot_exp_hgs']) for e in log])
    print('monomial contents removed (h, g, s exponents): %s' % sorted(set(c for e in log for c in e['contents'])))
    # parameter degrees of the core
    for f in core:
        print('   core equation: %d terms, degree in (h, g, s) %s, jet degree %d, max coefficient %d bits' % (
            len(f), [int(f.degrees()[k]) for k in pidx], max(sum(int(m[i]) for i in range(len(names)) if i not in pidx) for m in f.monoms()),
            max(abs(int(c)).bit_length() for c in f.coeffs())))
    out = dict(names=names, core=[f.to_dict() for f in core], core_vars=used, free=free,
               elim=[(v, num.to_dict(), cf.to_dict()) for (v, num, cf) in elim], log=log)
    pickle.dump(out, open(os.path.join(TMP, 'evencore_q.pkl'), 'wb'))
    print('saved; %.1fs' % (time.time() - t0), flush=True)


def compose_N(N, elim, ctx, pidx, verbose=True):
    """N: matrix of fmpz_mpoly in the original even variables; elim: [(var, num, cf)] in elimination order.
    Forward substitution var := num / cf; each entry carries a denominator (integer, exponent vector in (h, g, s)).
    Returns rows scaled to polynomials: N'[i][j] = N[i][j](substituted) * (row denominator), row denominators."""
    names = list(ctx.names())
    t0 = time.time()
    ent = [[(f, 1, [0, 0, 0]) for f in r] for r in N]
    for k, (v, num, cf) in enumerate(elim):
        i = names.index(v)
        c_int = int(cf.coeffs()[0]); c_exp = [int(cf.degrees()[t]) for t in pidx]
        cnt = 0
        for a in range(len(ent)):
            for b in range(len(ent[a])):
                f, dint, dexp = ent[a][b]
                if f.is_zero():
                    continue
                d = int(f.degrees()[i])
                if not d:
                    continue
                cnt += 1
                cs = coeffs_in(f, i, ctx)
                acc = ctx.from_dict({})
                for kk, ck in cs.items():
                    acc = acc + ck * num ** kk * cf ** (d - kk)
                ent[a][b] = (acc, dint * c_int ** d, [x + d * y for x, y in zip(dexp, c_exp)])
        if verbose:
            mx = max(len(e[0]) for r in ent for e in r)
            print('   N <- %-5s (%d entries changed): largest entry %d terms (%.1fs)' % (v, cnt, mx, time.time() - t0), flush=True)
    out, dens = [], []
    for r in ent:
        nz = [(f, di, de) for (f, di, de) in r if not f.is_zero()]
        from math import lcm as _lcm
        Lint = 1
        Lexp = [0, 0, 0]
        for (f, di, de) in nz:
            Lint = _lcm(Lint, abs(di)); Lexp = [max(x, y) for x, y in zip(Lexp, de)]
        row = []
        for (f, di, de) in r:
            if f.is_zero():
                row.append(f); continue
            ex = [0] * len(names)
            for t, (x, y) in zip(pidx, zip(Lexp, de)):
                ex[t] = x - y
            fac = Lint // di
            row.append(f * ctx.from_dict({tuple(ex): fac}))
        g, mins = row_content_simple(row, pidx, ctx)
        out.append(g); dens.append((Lint, Lexp, mins))
    return out, dens


def row_content_simple(row, pidx, ctx):
    nz = [f for f in row if not f.is_zero()]
    c = 0
    for f in nz:
        c = gcd(c, int(f.content()))
    mins = None
    for f in nz:
        for exps in f.monoms():
            e = [int(exps[k]) for k in pidx]
            mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
    ex = [0] * len(ctx.names())
    for k, e in zip(pidx, mins):
        ex[k] = e
    dv = ctx.from_dict({tuple(ex): c})
    res = []
    for f in row:
        if f.is_zero():
            res.append(f)
        else:
            q, r = divmod(f, dv)
            assert r.is_zero()
            res.append(q)
    return res, (c, mins)


def main_compose():
    t0 = time.time()
    E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
    O = pickle.load(open(os.path.join(TMP, 'oddcore_q.pkl'), 'rb'))
    names = E['names']
    assert O['names'] == names
    ctx = fmpz_mpoly_ctx.get(tuple(names), Ordering.degrevlex)
    pidx = [names.index(n) for n in PAR]
    elim = [(v, ctx.from_dict(num), ctx.from_dict(cf)) for (v, num, cf) in E['elim']]
    N = [[ctx.from_dict(d) for d in r] for r in O['N']]
    print('odd core N: rows %s, columns %s' % (O['left'], O['core_cols']), flush=True)
    Nc, dens = compose_N(N, elim, ctx, pidx)
    allv = sorted(set(names[i] for r in Nc for f in r if not f.is_zero() for i, d in enumerate(f.degrees()) if d and i not in pidx))
    print('variables in N after the even substitution:', allv)
    print('free coordinates in it (K45):', sorted(set(allv) & set(E['free'])) or 'none')
    for a, r in enumerate(Nc):
        print('  row %2d: %s' % (O['left'][a], '  '.join('%d/%d/%s/%db' % (len(f), max(sum(int(m[i]) for i in range(len(names)) if i not in pidx) for m in f.monoms()),
              [int(f.degrees()[k]) for k in pidx], max(abs(int(c)).bit_length() for c in f.coeffs())) if not f.is_zero() else '0' for f in r)), flush=True)
    pickle.dump(dict(names=names, rows=O['left'], cols=O['core_cols'], N=[[f.to_dict() for f in r] for r in Nc],
                     row_scales=dens), open(os.path.join(TMP, 'Ncore_q.pkl'), 'wb'))
    print('saved Ncore_q.pkl (%.1fs)' % (time.time() - t0), flush=True)


if __name__ == '__main__' and '--compose' in sys.argv:
    main_compose()
