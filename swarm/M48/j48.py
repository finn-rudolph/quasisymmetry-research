"""M48 library: (AX0)(i) in model J with g_1 a PARAMETER, and a top-down linear elimination with monomial pivots.

Last updated 2026-11-19 03:55 by M48 (Claude Fable 5.2)

Model J = X29's exact (chi, u) jet exporter (swarm/X29/inv_model.py), driven as in swarm/M34/ax0_par.py (class ParModel
copied from there): axis-type point with g(x0) = 0, second jet (a, h, k, r, t) = (0, h, 1, h, 2s - h).  Nothing is
divided by W or g.

New here:
 * g_1 = [x^1] (d_y G)(x,0,0) is promoted to a parameter: after level 4 the equation  g1poly - g1 = 0  is appended, g1 a
   polynomial variable (it takes the slot of the unused variable 'omega'), protected like h and s.  The elimination then
   removes one level-3 kernel coordinate with it (k3v0, pivot -12, when s is symbolic).
 * eliminate(): port of M43's loop (swarm/M43/cluster/core10_sym.py) to nmod_mpoly: unknowns are tried from the top level
   down; a pivot is the coefficient of an unknown that occurs with degree 1 in an equation and is a constant times a
   MONOMIAL in the parameters (h, s, g1); substitution is fraction-free; afterwards the parameter-monomial content of
   every equation is divided out.  The reduced system is equivalent to the raw one where h s g1 != 0 (those of the
   three that occur in a pivot or a removed content: 'guards' in the result).
"""
import re
import sys
import time
import json
from fractions import Fraction

sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel                    # noqa: E402
from model import constant_eliminate                    # noqa: E402
from wline_model import dyG_series                      # noqa: E402


def rss_mb():
    try:
        return [int(l.split()[1]) // 1024 for l in open('/proc/self/status') if l.startswith('VmRSS')][0]
    except Exception:
        return -1


class ParModel(InvariantModel):
    """swarm/M34/ax0_par.py's ParModel: constant-pivot elimination with the parameters protected."""
    par_idx = []
    keep = set()
    quiet = False

    def step(self, lev, compatibility_only=False):
        ts = time.time(); b = self.residual(lev); M, piv, ci = self.symbol(lev)
        rank = len(piv); nc = len(ci); nr = len(b); C = self.ctx
        free = [j for j in range(nc) if j not in piv]
        if not compatibility_only:
            for j, k in zip(free, self.kvars[lev]):
                self.X[ci[j]] = C.gen(k)
            for i, pv in enumerate(piv):
                value = -sum((self.scalar(M[i, nc + j]) * b[j] for j in range(nr) if M[i, nc + j]), C.constant(0))
                value -= sum((self.scalar(M[i, j]) * self.X[ci[j]] for j in free if M[i, j]), C.constant(0))
                self.X[ci[pv]] = value
        new = [sum((self.scalar(M[i, nc + j]) * b[j] for j in range(nr) if M[i, nc + j]), C.constant(0))
               for i in range(rank, nr)]
        self.eqs.extend(new)
        if compatibility_only:
            self.X = [f if (self.S.collev[j] <= 3 or j in self.keep) else C.constant(0) for j, f in enumerate(self.X)]
        self.eqs, self.X, nsub = constant_eliminate(self.eqs, self.X, C, list(self.par_idx), (), self.pairs)
        info = dict(level=lev, last=compatibility_only, new=len([e for e in new if e]), equations=len(self.eqs),
                    substitutions=nsub, terms=sum(len(e) for e in self.eqs), seconds=round(time.time() - ts, 1),
                    rss=rss_mb())
        if not self.quiet:
            print(json.dumps(info), flush=True)
        return info


def build_raw(L, h='sym', s='sym', p=65521, g1par=True, quiet=False):
    """Raw (AX0) conditions of stage L after constant-pivot elimination.
    Returns (ctx, names, eqs, par_idx, info); names[io] is renamed 'g1' (the ctx still calls it omega)."""
    t0 = time.time()
    Mo = ParModel(L, ['0', '0', '1', '0', '0'], free2=True, prime=p, unit_k=True, strain_coords=True)
    Mo.quiet = quiet
    C = Mo.ctx
    names = list(Mo.names)
    ih, is_, io = names.index('h'), names.index('s'), names.index('omega')
    gens = list(C.gens())
    hval = gens[ih] if h == 'sym' else C.constant(Mo.scalar(Fraction(h)))
    sval = gens[is_] if s == 'sym' else C.constant(Mo.scalar(Fraction(s)))
    sub = list(gens); sub[ih] = hval; sub[is_] = sval; sub[io] = hval - sval          # r = s + omega = h
    Mo.X = [f.compose(*sub) if f else f for f in Mo.X]
    Mo.par_idx = [ih, is_, io]
    for lev in (1, 2):
        assert not any(Mo.residual(lev))
    g1poly = None
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        Mo.step(lev, last)
        if last:
            break
        if lev == 3:
            g0 = dyG_series(Mo, 0)[0]
            assert not g0, 'g(x0) must vanish: r = h'
        if lev == 4:
            g1poly = dyG_series(Mo, 1)[1]
            if not quiet:
                print('g_1 =', str(g1poly)[:300], flush=True)
            if g1par:
                Mo.eqs.append(g1poly - gens[io])
                Mo.eqs, Mo.X, nsub = constant_eliminate(Mo.eqs, Mo.X, C, list(Mo.par_idx), (), Mo.pairs)
                if not quiet:
                    print('g1 promoted: %d constant substitutions' % nsub, flush=True)
    names[io] = 'g1'
    eqs = [e for e in Mo.eqs if e]
    info = dict(L=L, h=str(h), s=str(s), p=p, raw=len(eqs), terms=sum(len(e) for e in eqs),
                seconds=round(time.time() - t0, 1), g1=str(g1poly)[:400])
    return C, names, eqs, [ih, is_, io], info


# ------------------------------------------------------------------------------------------------------------------
# elimination
# ------------------------------------------------------------------------------------------------------------------

def lev_of(name):
    m = re.match(r'k(\d+)v(\d+)$', name)
    return (int(m.group(1)), int(m.group(2))) if m else None


def split_var(f, j, C):
    """f = sum_i f_i x_j^i  ->  {i: f_i}"""
    out = {}
    for m, c in f.to_dict().items():
        i = m[j]
        mm = list(m); mm[j] = 0
        out.setdefault(i, {})[tuple(mm)] = c
    return {i: C.from_dict(d) for i, d in out.items()}


def par_only(c, pset):
    return all(d == 0 or j in pset for j, d in enumerate(c.degrees()))


def strip_par_content(f, C, pset):
    """divide f by the largest monomial in the parameters that divides it; make it monic.  Returns (f, exponents)."""
    if not f:
        return f, None
    tc = f.term_content()
    e = list(tc.monoms()[0])
    pe = tuple(v if j in pset else 0 for j, v in enumerate(e))
    if any(pe):
        f = f / C.from_dict({pe: 1})
    lc = int(f.leading_coefficient())
    if lc != 1:
        f = f * pow(lc, -1, C.modulus())
    return f, (pe if any(pe) else None)


def dedupe(eqs):
    seen = {}
    for f in eqs:
        if not f:
            continue
        key = (len(f), int(f.total_degree()), f.monoms()[0])
        bucket = seen.setdefault(key, [])
        if not any(f == g for g in bucket):
            bucket.append(f)
    return [f for b in seen.values() for f in b]


def eliminate(eqs, C, names, par_idx, order='top', verbose=True, t0=None, maxterms=None, skip=()):
    """Linear elimination with pivots = constant * monomial in the parameters.  order: 'top' (M43: unknowns from the top
    level down) or 'small' (parelim: globally shortest pivot equation).  skip: names never eliminated.
    Returns (eqs, pivots, guard_names, nonmono) with pivots = [(name, pivot string, terms of the pivot row)],
    nonmono = unknowns that occur linearly with a parameter-only NON-monomial coefficient at the end."""
    t0 = t0 or time.time()
    pset = set(par_idx)
    guards = set()
    eqs2 = []
    for f in eqs:
        f, pe = strip_par_content(f, C, pset)
        if pe:
            guards |= {names[j] for j, v in enumerate(pe) if v}
        eqs2.append(f)
    eqs = dedupe(eqs2)
    cand = [j for j in range(len(names)) if j not in pset and lev_of(names[j]) and names[j] not in skip]
    cand.sort(key=lambda j: (-lev_of(names[j])[0], lev_of(names[j])[1]))
    pivots = []
    while True:
        degs = [f.degrees() for f in eqs]
        found = None
        for v in cand:
            best = None
            for f, dg in zip(eqs, degs):
                if dg[v] != 1:
                    continue
                cf = f.derivative(v)
                if len(cf) != 1 or not par_only(cf, pset):
                    continue
                key = (0 if cf.is_constant() else 1, len(f))
                if best is None or key < best[0]:
                    best = (key, f, cf)
            if best is not None:
                if order == 'top':
                    found = (v, best); break
                if found is None or best[0] < found[1][0]:
                    found = (v, best)
        if found is None:
            break
        v, (_, f0, cf) = found
        if not cf.is_constant():
            guards |= {names[j] for j, d in enumerate(cf.degrees()) if d}
        mr = cf * C.gen(v) - f0                     # x_v = mr / cf
        new = []
        for g, dg in zip(eqs, degs):
            if g is f0:
                continue
            d = dg[v]
            if d == 0:
                new.append(g); continue
            parts = split_var(g, v, C)
            pw_r = [C.constant(1)]; pw_c = [C.constant(1)]
            for _ in range(d):
                pw_r.append(pw_r[-1] * mr); pw_c.append(pw_c[-1] * cf)
            acc = C.constant(0)
            for i, gi in parts.items():
                acc += gi * pw_r[i] * pw_c[d - i]
            acc, pe = strip_par_content(acc, C, pset)
            if pe:
                guards |= {names[j] for j, vv in enumerate(pe) if vv}
            if acc:
                new.append(acc)
        eqs = dedupe(new)
        cand.remove(v)
        pivots.append((names[v], str(cf).replace('omega', 'g1'), len(f0)))
        if verbose:
            print('  eliminated %-6s pivot %-28s row %6d terms -> %3d eqs, max terms %7d, total %8d, %.1fs, RSS %d MB' % (
                names[v], pivots[-1][1], len(f0), len(eqs), max([len(f) for f in eqs] or [0]),
                sum(len(f) for f in eqs), time.time() - t0, rss_mb()), flush=True)
        if maxterms and sum(len(f) for f in eqs) > maxterms:
            print('  STOP: more than %d terms' % maxterms, flush=True)
            break
    # unknowns with a linear, parameter-only but non-monomial coefficient (candidates for charts / guards)
    nonmono = []
    degs = [f.degrees() for f in eqs]
    for v in cand:
        for f, dg in zip(eqs, degs):
            if dg[v] == 1:
                cf = f.derivative(v)
                if par_only(cf, pset) and len(cf) > 1:
                    nonmono.append((names[v], str(cf).replace('omega', 'g1')[:200], len(f)))
    return eqs, pivots, sorted(guards), nonmono


def active(eqs, names):
    return [names[j] for j in sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))]


def to_dicts(eqs, names, order):
    """polys as {exponents over `order`: int coefficient} (for qslib.msolve.write_input with variables=order)"""
    pos = [names.index(n) for n in order]
    out = []
    for f in eqs:
        d = {}
        for m, c in f.to_dict().items():
            assert all(m[j] == 0 for j in range(len(names)) if j not in pos), 'variable outside the order'
            d[tuple(m[j] for j in pos)] = int(c)
        out.append(d)
    return out
