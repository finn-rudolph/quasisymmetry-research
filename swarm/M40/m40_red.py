"""M40 reduction helpers on top of m40_engine.Model.build().

reduce_even(B): constant-pivot elimination of even kernel coordinates from the invariant system (the method of M32's
    gx10_lin.py step 1): returns the reduced invariant equations, the substitution map and the essential unknowns.
    Parameters (B['params']) are never eliminated and a pivot must be a non-zero CONSTANT of F_p.
odd_matrix(B, esub): the linearised odd system as a dict matrix {(row, oddname): poly}, optionally composed with esub.
"""
import time
from flint import nmod_mpoly_ctx


def reduce_even(B, verbose=True, max_terms=None):
    ctx, names = B['ctx'], B['names']
    p = ctx.modulus()
    G = list(ctx.gens())
    params = set(B['params']) | set(B.get('extra_vars', ()))
    inv = [f for st, mon, f in B['inv'] if not f.is_zero()]
    esub = list(G)
    elim = []
    t0 = time.time()
    while True:
        best = None
        for idx, f in enumerate(inv):
            for i, d in enumerate(f.degrees()):
                if d != 1 or names[i] in params:
                    continue
                cf = f.derivative(i)
                if cf.is_constant() and not cf.is_zero():
                    if best is None or len(f) < best[0]:
                        best = (len(f), idx, i, int(cf.coefficient(0)))
        if best is None:
            break
        _, idx, i, cv = best
        f = inv[idx]
        expr = (f - G[i] * cv) * (p - pow(cv, -1, p))
        imgs = list(G); imgs[i] = expr
        inv = [g2.compose(*imgs) if g2.degrees()[i] > 0 else g2 for j, g2 in enumerate(inv) if j != idx]
        inv = [g2 for g2 in inv if not g2.is_zero()]
        esub = [h.compose(*imgs) if (not h.is_zero() and h.degrees()[i] > 0) else h for h in esub]
        esub[i] = expr
        elim.append(names[i])
    used = set()
    for f in inv:
        for i, d in enumerate(f.degrees()):
            if d:
                used.add(i)
    ev = [names[i] for i in sorted(used) if names[i] not in params]
    free = [n for i, n in enumerate(names) if n not in params and n not in elim and i not in used]
    if verbose:
        print('reduce_even: %d equations in %s (+ params %s); terms %s; degrees %s; eliminated %d; free %s (%.1fs)'
              % (len(inv), ev, B['params'], [len(f) for f in inv], [f.total_degree() for f in inv], len(elim), free, time.time() - t0), flush=True)
    return dict(inv=inv, esub=esub, ev=ev, elim=elim, free=free)


def compose(f, esub):
    return f if f.is_zero() else f.compose(*esub)


def odd_matrix(B, esub=None):
    """rows: list of (stage, monomial, {oddname: poly}); with esub the entries are composed with the even substitution"""
    rows = []
    for st, mon, d in B['odd']:
        if esub is None:
            rows.append((st, mon, dict(d)))
        else:
            dd = {}
            for n, f in d.items():
                g = compose(f, esub)
                if not g.is_zero():
                    dd[n] = g
            if dd:
                rows.append((st, mon, dd))
    return rows


def poly_str(f):
    return str(f).replace(' ', '')


# ---------------------------------------------------------------------------------------------------------------------
# fraction-free elimination on a chart: pivots may be constants, monomials in UNITS (variables assumed non-zero on the
# chart: the caller adds their inverses, e.g. zz * unit - 1), or polynomials in the PARAMETERS only (recorded as guards)
# ---------------------------------------------------------------------------------------------------------------------
def _coeffs_in(f, i, ctx):
    """coefficients of f as a polynomial in variable i: {k: poly}"""
    out = {}
    for mon, c in f.to_dict().items():
        k = mon[i]
        m2 = list(mon); m2[i] = 0
        out.setdefault(k, {})[tuple(m2)] = c
    return {k: ctx.from_dict(d) for k, d in out.items()}


def _strip_units(f, unit_idx, ctx):
    if f.is_zero() or not unit_idx:
        return f
    d = f.to_dict()
    mins = {i: min(m[i] for m in d) for i in unit_idx}
    if not any(mins.values()):
        return f
    out = {}
    for m, c in d.items():
        m2 = list(m)
        for i, e in mins.items():
            m2[i] -= e
        out[tuple(m2)] = c
    return ctx.from_dict(out)


def _irreducible_factors(f):
    try:
        c, fac = f.factor()
        return [g for g, e in fac if not g.is_constant()]
    except Exception:
        return [f]


def reduce_ff(polys, ctx, units=(), params=(), protect=(), param_pivots=True, verbose=True, max_param_deg=60):
    """polys: nmod_mpolys.  Eliminates variables that occur linearly with an invertible coefficient.
    Returns dict(polys, elim=[(var, numerator, pivot)], guards=[param polynomials], used=[names])."""
    names = list(ctx.names())
    G = list(ctx.gens())
    ix = {n: i for i, n in enumerate(names)}
    unit_idx = [ix[n] for n in units]
    par_idx = set(ix[n] for n in params)
    skip = set(units) | set(params) | set(protect)
    polys = [_strip_units(f, unit_idx, ctx) for f in polys if not f.is_zero()]
    elim, guards = [], []
    t0 = time.time()

    def kind(cf):
        """0: constant; 1: unit monomial; 2: parameter polynomial; None: not invertible"""
        if cf.is_zero():
            return None
        if cf.is_constant():
            return 0
        degs = cf.degrees()
        if len(cf) == 1 and all(d == 0 or i in unit_idx for i, d in enumerate(degs)):
            return 1
        if param_pivots and all(d == 0 or i in par_idx or i in unit_idx for i, d in enumerate(degs)):
            rest = _strip_units(cf, unit_idx, ctx)          # (unit monomial) x (parameter polynomial)?
            if all(d == 0 or i in par_idx for i, d in enumerate(rest.degrees())) and rest.total_degree() <= max_param_deg:
                return 2
        return None

    while True:
        best = None
        for idx, f in enumerate(polys):
            for i, d in enumerate(f.degrees()):
                if d != 1 or names[i] in skip:
                    continue
                cf = f.derivative(i)
                k = kind(cf)
                if k is None:
                    continue
                key = (k, cf.total_degree(), len(f))
                if best is None or key < best[0]:
                    best = (key, idx, i, cf)
        if best is None:
            break
        (k, _, _), idx, i, cf = best
        f = polys[idx]
        num = -(f - G[i] * cf)                 # x = num / cf
        gpar = _strip_units(cf, unit_idx, ctx) if k == 2 else None      # the parameter part of the pivot
        if k == 2:
            for gf in _irreducible_factors(gpar):
                gf = gf * pow(int(gf.leading_coefficient()), -1, ctx.modulus())
                if all(str(gf) != str(g0) for g0 in guards):
                    guards.append(gf)
        new = []
        for j, g2 in enumerate(polys):
            if j == idx:
                continue
            d = g2.degrees()[i]
            if d:
                cs = _coeffs_in(g2, i, ctx)
                acc = ctx.from_dict({})
                for kk, ck in cs.items():
                    acc = acc + ck * num ** kk * cf ** (d - kk)
                g2 = _strip_units(acc, unit_idx, ctx)
                if guards and not g2.is_zero():           # remove powers of the guards (units off the guard loci)
                    for gf in guards:
                        while True:
                            qq, rr = divmod(g2, gf)
                            if rr.is_zero():
                                g2 = qq
                            else:
                                break
            if not g2.is_zero():
                new.append(g2)
        polys = new
        elim.append((names[i], num, cf))
    seen, out = set(), []
    for f in polys:
        key = str(f)
        if key not in seen:
            seen.add(key); out.append(f)
    used = set()
    for f in out:
        for i, d in enumerate(f.degrees()):
            if d:
                used.add(i)
    if verbose:
        print('reduce_ff: %d equations in %s; terms %s; degrees %s; eliminated %d (%d constant, %d unit, %d parameter pivots) (%.1fs)'
              % (len(out), [names[i] for i in sorted(used)], [len(f) for f in out], [f.total_degree() for f in out], len(elim),
                 sum(1 for e in elim if e[2].is_constant()), sum(1 for e in elim if len(e[2]) == 1 and not e[2].is_constant()),
                 len(guards), time.time() - t0), flush=True)
    return dict(polys=out, elim=elim, guards=guards, used=[names[i] for i in sorted(used)])
