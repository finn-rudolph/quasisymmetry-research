"""M21: constant-pivot reduction of the exported stage-10 core (runs/core_<jet>_p<p>_full.pkl.gz).

For n = 8, 7, ..., 4: the stage-(n+2) equations are affine in the level-n junk variables.  Repeatedly find constant
linear combinations of the remaining level-n variables whose coefficient column (in the stage-(n+2) equations) is a
constant vector, make them coordinates, and eliminate them with a constant pivot (polynomial substitution, no division
by an unknown).  Writes the reduced model in msolve format, a version with the Rabinowitsch variable for the guard W0,
and checks (i) at random points: pivot equations vanish identically after substitution and the remaining full
equations equal the reduced ones; (ii) at the validation point (x7 jet) all reduced equations vanish.
usage: reduce21.py <jetname> [prime]"""
import sys, os, gzip, json, time
import numpy as np
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M16'))
from vj import rref, rank, nullspace, inv

name = sys.argv[1] if len(sys.argv) > 1 else 'x13'
p = int(sys.argv[2]) if len(sys.argv) > 2 else 32003
OUT = os.path.join(HERE, 'runs')
import lzma
meta = json.load(open(os.path.join(OUT, 'core_%s_p%d_full.json' % (name, p))))
names = meta['variables']
parts = sorted([f_ for f_ in os.listdir(OUT) if f_.startswith('core_%s_p%d_full.ms' % (name, p)) and f_.endswith('.xz')])
txt = ''.join(lzma.open(os.path.join(OUT, f_), 'rt').read() for f_ in parts)
lines = txt.strip().split('\n')
file_vars = lines[0].split(',')
assert int(lines[1]) == p
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens())
gi = {nm: i for i, nm in enumerate(names)}
ZERO = ctx.from_dict({})


def parse(sp_):
    d = {}
    for term in sp_.split('+'):
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac[0].isdigit():
                c = c * int(fac) % p
            else:
                if '^' in fac:
                    v, k = fac.split('^'); e[gi[v]] += int(k)
                else:
                    e[gi[fac]] += 1
        key = tuple(e)
        d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)


polys = [parse(l.rstrip(',')) for l in lines[2:]]
assert len(polys) == len(meta['stage_of_equation'])
eqs = [[L, f, True] for L, f in zip(meta['stage_of_equation'], polys)]
full_eqs = [e[1] for e in eqs]
W0 = parse(meta['W0'].replace(' ', ''))
D = {'val_point': meta.get('val_point')}
alive = {nm: True for nm in names}
subst_log = []                             # ('lin', level, vars, Lambda) or ('sub', var, poly)
level_of = {nm: int(nm[1]) for nm in names}


def compose_all(repl):
    """apply the substitution gens -> repl (list of polys, one per generator) to every equation and to W0"""
    global W0
    for e in eqs:
        if e[2]:
            e[1] = e[1].compose(*repl)
    W0 = W0.compose(*repl)


def coeff_column(f, x):
    """d f / d x for f affine in x"""
    return f.derivative(gi[x])


t0 = time.time()
for n in (8, 7, 6, 5, 4):
    while True:
        Vn = [nm for nm in names if level_of[nm] == n and alive[nm]]
        En = [e for e in eqs if e[2] and e[0] == n + 2]
        if not Vn or not En:
            break
        cols = {x: [coeff_column(e[1], x) for e in En] for x in Vn}
        # affine check
        for x in Vn:
            for c in cols[x]:
                bad = [(nm, int(dg)) for nm, dg in zip(names, c.degrees()) if level_of[nm] == n and alive[nm] and dg > 0]
                assert not bad, ('not affine', n, x, bad[:4], [e[0] for e in En][:3])
        # non-constant parts: rows (eq index, monomial), columns x
        rows = {}
        for xi, x in enumerate(Vn):
            for ei, c in enumerate(cols[x]):
                for mon, cf in c.to_dict().items():
                    if any(mon):
                        rows.setdefault((ei, mon), {})[xi] = int(cf)
        Nc = np.zeros((max(len(rows), 1), len(Vn)), dtype=np.int64)
        for r_, (key, dct) in enumerate(rows.items()):
            for xi, cf in dct.items():
                Nc[r_, xi] = cf
        C = nullspace(Nc, p)                                   # combinations with constant column
        if C.shape[1] == 0:
            break
        M0 = np.zeros((len(En), len(Vn)), dtype=np.int64)
        for xi, x in enumerate(Vn):
            for ei, c in enumerate(cols[x]):
                d = c.to_dict()
                M0[ei, xi] = int(d.get((0,) * len(names), 0))
        MC = M0 @ C % p
        _, pivc = rref(MC, p)
        if len(pivc) == 0:
            break
        Cs = C[:, pivc]                                        # independent constant columns
        # new coordinates: Vn = Lam Vn', first columns Cs, completed to an invertible matrix
        Lam = np.hstack([Cs, np.eye(len(Vn), dtype=np.int64)])
        _, pv = rref(Lam, p)
        Lam = Lam[:, pv[:len(Vn)]]
        assert rank(Lam, p) == len(Vn) and all(q < Cs.shape[1] or True for q in pv)
        nfirst = sum(1 for q in pv[:len(Vn)] if q < Cs.shape[1])
        assert nfirst == Cs.shape[1]
        repl = list(G)
        for i, x in enumerate(Vn):
            acc = ZERO
            for k, xk in enumerate(Vn):
                if Lam[i, k]:
                    acc = acc + int(Lam[i, k]) * G[gi[xk]]
            repl[gi[x]] = acc
        compose_all(repl)
        subst_log.append(('lin', n, list(Vn), Lam.copy()))
        # eliminate the first nfirst new variables with constant pivots
        for k in range(nfirst):
            x = Vn[k]
            En = [e for e in eqs if e[2] and e[0] == n + 2]
            piv = None
            for e in En:
                c = coeff_column(e[1], x)
                if c.is_constant() and not c.is_zero():
                    piv = (e, int(c.leading_coefficient())); break
            assert piv is not None, 'constant pivot lost'
            e, c = piv
            expr = (e[1] - c * G[gi[x]]) * (p - inv(c, p))     # x = -(e - c x)/c
            assert expr.degrees()[gi[x]] == 0
            repl = list(G); repl[gi[x]] = expr
            e[2] = False
            compose_all(repl)
            alive[x] = False
            subst_log.append(('sub', x, expr, full_eqs.index(e[1]) if False else None))
        print('level', n, ': eliminated', nfirst, 'variables with constant pivots; remaining level-%d variables' % n,
              sum(1 for nm in names if level_of[nm] == n and alive[nm]), 'time', round(time.time() - t0, 1), flush=True)
red = [e[1] for e in eqs if e[2] and not e[1].is_zero()]
rv = [nm for nm in names if alive[nm]]
used = set()
for f in red:
    for nm, dg in zip(names, f.degrees()):
        if dg > 0:
            used.add(nm)
rv_used = [nm for nm in names if nm in used]
print('REDUCED MODEL:', len(rv_used), 'variables', rv_used)
print('  equations', len(red), ' total terms', sum(len(f) for f in red), ' max degree', max(f.total_degree() for f in red),
      ' terms per equation (min/median/max):', min(len(f) for f in red), int(np.median([len(f) for f in red])), max(len(f) for f in red))
print('  equations per stage:', {L: sum(1 for e in eqs if e[2] and e[0] == L) for L in range(6, 11)})
print('  guard W0 =', W0)


def write_ms(fname, variables, lines):
    import lzma
    head = ','.join(variables) + '\n' + str(p) + '\n'
    for f_old in os.listdir(OUT):
        if f_old.startswith(fname + '.part') or f_old == fname + '.xz':
            os.remove(os.path.join(OUT, f_old))
    blob = (head + ',\n'.join(lines) + '\n').encode()
    comp = lzma.compress(blob, preset=9)
    if len(comp) < 1900000:
        open(os.path.join(OUT, fname + '.xz'), 'wb').write(comp)
        return [len(comp)], len(blob)
    sizes = []; part = 0; k = 0
    while k < len(lines):
        cur = []
        while k < len(lines):
            cur.append(lines[k]); k += 1
            if sum(len(x) for x in cur) > 2500000:
                break
        t_ = (head if part == 0 else '') + ',\n'.join(cur) + (',\n' if k < len(lines) else '\n')
        comp = lzma.compress(t_.encode(), preset=9)
        assert len(comp) < 2000000, 'chunk too large'
        open(os.path.join(OUT, fname + '.part%d.xz' % part), 'wb').write(comp)
        sizes.append(len(comp)); part += 1
    return sizes, len(blob)


red_lines = [str(f).replace(' ', '') for f in red]
s1 = write_ms('core_%s_p%d_red.ms' % (name, p), rv_used, red_lines)
sat_terms = []
for mon, cf in W0.to_dict().items():
    vs = '*'.join((nm if e == 1 else '%s^%d' % (nm, e)) for nm, e in zip(names, mon) if e)
    sat_terms.append('%d*tW' % int(cf) + ('*' + vs if vs else ''))
sat_line = '+'.join(sat_terms) + '+%d' % (p - 1)                       # tW * W0 - 1
s2 = write_ms('core_%s_p%d_red_sat.ms' % (name, p), ['tW'] + rv_used, red_lines + [sat_line])
print('  written runs/core_%s_p%d_red.ms.xz' % (name, p), s1, 'and ..._red_sat.ms.xz', s2)

# ---- validation
def evalp(f, point):
    v = f.subs(point)
    return 0 if v.is_zero() else int(v.leading_coefficient())


def full_point(redpoint):
    """reconstruct the values of all original variables from the values of the remaining ones (undo the log backwards)"""
    pt = dict(redpoint)
    for nm in names:
        pt.setdefault(nm, 0)
    for item in reversed(subst_log):
        if item[0] == 'sub':
            pt[item[1]] = evalp(item[2], pt)
        else:
            _, n, Vn, Lam = item
            newv = np.array([pt[x] for x in Vn], dtype=np.int64)
            old = Lam @ newv % p
            for x, v in zip(Vn, old):
                pt[x] = int(v)
    return pt


rng = np.random.default_rng(7)
okr = True
for trial in range(2):
    rp = {nm: int(v) for nm, v in zip(rv, rng.integers(0, p, len(rv)))}
    fp = full_point(rp)
    fv = [evalp(f, fp) for f in full_eqs]
    rvv = [evalp(e[1], rp) for e in eqs if e[2]]
    fa = [v for v, e in zip(fv, eqs) if e[2]]
    fd = [v for v, e in zip(fv, eqs) if not e[2]]
    okr &= (fa == rvv) and not any(fd)
print('validation R1 (random points: eliminated equations vanish, remaining ones agree with the full model):', okr)
if D.get('val_point'):
    # transform the exact point forward: apply the inverse linear changes in order
    pt = dict(D['val_point'])
    for item in subst_log:
        if item[0] == 'lin':
            _, n, Vn, Lam = item
            from vj import solve_affine
            old = np.array([pt[x] for x in Vn], dtype=np.int64)
            newv, _ = solve_affine(Lam, old, p)
            for x, v in zip(Vn, newv):
                pt[x] = int(v)
    vals = [evalp(f, pt) for f in red]
    print('validation R2 (exact X7 jet): all reduced equations vanish:', not any(vals), ' W0:', evalp(W0, pt))
json.dump({'jet': name, 'prime': p, 'variables': rv_used, 'n_equations': len(red), 'terms': sum(len(f) for f in red),
           'max_degree': max(f.total_degree() for f in red), 'W0': str(W0),
           'equations_per_stage': {str(L): sum(1 for e in eqs if e[2] and e[0] == L) for L in range(6, 11)}},
          open(os.path.join(OUT, 'core_%s_p%d_red.json' % (name, p)), 'w'), indent=1)
