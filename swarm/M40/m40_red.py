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
    params = set(B['params'])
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
