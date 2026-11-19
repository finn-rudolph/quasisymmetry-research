"""Linear elimination with parameter pivots (guards) for systems over F_p[parameters][unknowns] (python-flint nmod_mpoly).

lin_eliminate(eqs, extras, ctx, par_idx): repeatedly takes an equation  c * x + r = 0  that is linear in an unknown x
whose coefficient c is a non-zero polynomial in the PARAMETERS only (x not in r), and substitutes x = -r / c into all
other equations and into the 'extras' (targets, guards: only their numerators are kept), clearing denominators.
Then every equation is divided by the gcd of its coefficients (as a polynomial in the unknowns), a polynomial in the
parameters.  Returns (eqs, extras, guards) where guards is the list of all pivots c and removed contents: the reduced
system is equivalent to the original one on the set where no guard vanishes.
"""


def split_var(f, j, ctx):
    """f = sum_i f_i x_j^i  ->  {i: f_i}"""
    out = {}
    for m, c in f.to_dict().items():
        i = m[j]
        mm = list(m); mm[j] = 0
        out.setdefault(i, {})[tuple(mm)] = c
    return {i: ctx.from_dict(d) for i, d in out.items()}


def only_pars(f, par_idx):
    return all(d == 0 for j, d in enumerate(f.degrees()) if j not in par_idx)


def content(f, par_idx, ctx):
    """gcd of the coefficients of f as a polynomial in the unknowns (coefficients in F_p[parameters])"""
    groups = {}
    for m, c in f.to_dict().items():
        key = tuple(0 if j in par_idx else v for j, v in enumerate(m))
        par = tuple(v if j in par_idx else 0 for j, v in enumerate(m))
        groups.setdefault(key, {})[par] = c
    g = None
    for d in groups.values():
        q = ctx.from_dict(d)
        g = q if g is None else g.gcd(q)
        if g.is_constant():
            return None
    return g


def substitute(f, j, c, r, ctx):
    """numerator of f(x_j = -r/c)"""
    parts = split_var(f, j, ctx)
    d = max(parts)
    if d == 0:
        return f
    mr = -r
    pw_r = [ctx.constant(1)]; pw_c = [ctx.constant(1)]
    for _ in range(d):
        pw_r.append(pw_r[-1] * mr); pw_c.append(pw_c[-1] * c)
    out = ctx.constant(0)
    for i, fi in parts.items():
        out += fi * pw_r[i] * pw_c[d - i]
    return out


def strip(f, c):
    """divide f by c as often as possible"""
    if c.is_constant():
        return f
    while f:
        q, rem = divmod(f, c)
        if rem:
            break
        f = q
    return f


def lin_eliminate(eqs, extras, ctx, par_idx, verbose=False, maxterms=20000):
    par_idx = set(par_idx)
    guards = []
    eqs = [e for e in eqs if e]
    while True:
        best = None
        for ei, e in enumerate(eqs):
            degs = e.degrees()
            for j, dj in enumerate(degs):
                if dj != 1 or j in par_idx:
                    continue
                parts = split_var(e, j, ctx)
                c = parts[1]
                if not only_pars(c, par_idx):
                    continue
                key = (len(c), len(e))
                if best is None or key < best[0]:
                    best = (key, ei, j, c, parts.get(0, ctx.constant(0)))
        if best is None:
            break
        _, ei, j, c, r = best
        eqs.pop(ei)
        if not c.is_constant():
            guards.append(c)
        new = []
        for f in eqs:
            if f.degrees()[j] > 0:
                f = strip(substitute(f, j, c, r, ctx), c)
                if f:
                    g = content(f, par_idx, ctx)
                    if g is not None:
                        guards.append(g); f = f / g if hasattr(f, '__truediv__') else divmod(f, g)[0]
            if f:
                new.append(f)
        eqs = new
        for k in list(extras):
            f = extras[k]
            if f and f.degrees()[j] > 0:
                extras[k] = strip(substitute(f, j, c, r, ctx), c)
        if verbose:
            print('   eliminated %s (pivot %d terms): %d equations, %d terms' % (
                ctx.names()[j] if hasattr(ctx, 'names') else j, len(c), len(eqs), sum(len(e) for e in eqs)), flush=True)
        if sum(len(e) for e in eqs) > maxterms * 50:
            break
    # final content removal
    out = []
    for f in eqs:
        g = content(f, par_idx, ctx)
        if g is not None:
            guards.append(g); f = divmod(f, g)[0]
        out.append(f)
    return out, extras, guards


def squarefree_guards(guards, ctx):
    """distinct irreducible factors of the guards"""
    seen = {}
    for g in guards:
        if g.is_constant():
            continue
        _, fs = g.factor()
        for q, _e in fs:
            lc = q.leading_coefficient()
            qn = q * pow(int(lc), -1, ctx.modulus())
            seen[str(qn)] = qn
    return list(seen.values())
