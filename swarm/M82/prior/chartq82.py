"""M82 prior-art copy of swarm/M72/prior/chartq72.py (scratch directory $M82_SCR; the JSON records the core sha256 and the stage).
M72 prior-art: chart72.py OVER Q (fmpq_mpoly; --p is ignored, no .ms written; JSON rows made primitive integral).
Only for --line with --json. Derived from chart72.py, itself a copy of swarm/M61/chart61.py (sha256 recorded in prior/README.txt) with ONE addition:
  --json PATH : also write the chart (rows + the inverse row zt*target - 1) as an M53 line-system JSON
                (param t = the slot of h0 after --line; coefficients are integers mod p), for swarm/M53/cert_line.py.
Original docstring follows.
M61 lane generator: swarm/M61/prior/chart61.py (the prior-art check's copy of swarm/M52/chart.py, sha256 49d674a7...)
with its four additions, moved to swarm/M61/ (ROOT one level up; default output directory $M61_SCR or the lane's
scratch directory .../scratchpad/m61L; the CHART line also prints the full sha256 of the written input):
  --line a,b,c,d : restrict to the line (h0, g0) = (a + b t, c + d t); t is stored in the slot of h0 (named h0 in the
                   msolve input), g0 disappears; the guards h0, g0, 8h0 + g0 become linear polynomials in t (units)
  --wlin c       : append w - c with w = 3 a2v + 5 a3v + 7 nr2 + 11 nr3 (M52 engine.py's separating form)
  --kummer v=k,..: Kummer substitution v -> v^k before writing (weighted F4, knowledge K70; sound for [1])
  --outdir DIR   : where the .ms file goes (default: $M61_SCR or the scratchpad); nothing is written into swarm/M52/
Everything else is M52's chart.py unchanged (charts B, A, AN, N; ratio; c17 dropped; a4v, a5v eliminated).
Last updated 2026-11-21 09:35 by M61 (Claude Opus 5.5)

Input: the symbolic stage-L core over Q built by swarm/M52/core.py (restricted pivot order: guards g0, h0, 8h0 + g0),
       stored in swarm/M52/work/core_iia_L10_nr2_top_allow.json.
Steps (as in the prior-art probe prior/split_test.py, rewritten):
  1. reduce mod p, specialise the parameters given by --spec (plane | g0=6 | h0=1 | h0=1,g0=6 ...);
  2. drop each unknown that occurs in exactly one polynomial, linearly (a6v): the rest is a necessary subsystem;
  3. eliminate unknowns whose pivot is a unit on the chart: const x product of powers of nr2 and of the guard
     factors (a4v, a5v), fraction-free, unit factors stripped;
  4. the smallest polynomial E0 linear in a3v: E0 = u * L * a3v + r0 with u a unit, L linear in s1v with a unit
     coefficient;
     chart B : L = 0 (s1v eliminated through L; E0 becomes r0);
     chart A : L != 0, a3v substituted fraction-free (powers of L and of the units stripped), L joins the inverse;
     chart AN: L != 0, nothing substituted, L joins the inverse;
     chart N : no split (inverse nr2 * guards only).
  One joint inverse: zt * nr2 * h0 * g0 * (8h0 + g0) [* L] - 1 (guard factors that are constants after --spec drop out).
  The two charts B and A (or AN) cover {nr2 h0 g0 (8h0 + g0) != 0} on the specialised parameter set.
Options: --maxdeg D (keep only polynomials of total degree <= D: a subset; a [1] stays sound), --drop i,j (drop
polynomials by index after step 4), --order (variable order, comma list; zt is always last), --out NAME.
Writes work/<NAME>.ms (strict format, qslib.msolve.write_input) and prints one JSON line (CHART ...).
usage: swarm/sw run M61 swarm/M61/chart61.py --spec g0=6 --chart AN --ratio 1 --p 65521 [--kummer a2v=2,a3v=5,nr3=2] [--out tag]
"""
import argparse, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpz
from qslib import msolve

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ["M82_SCR"]

ap = argparse.ArgumentParser()
ap.add_argument('--core', default=os.path.join(ROOT, 'swarm', 'M52', 'work', 'core_iia_L10_nr2_top_allow.json'))
ap.add_argument('--line', default='')
ap.add_argument('--wlin', default='')
ap.add_argument('--kummer', default='')
ap.add_argument('--outdir', default='')
ap.add_argument('--json', default='')
ap.add_argument('--stage', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--spec', default='plane')
ap.add_argument('--chart', default='B', choices=['B', 'A', 'AN', 'N'])
ap.add_argument('--maxdeg', type=int, default=0)
ap.add_argument('--drop', default='')
ap.add_argument('--keep', default='')          # keep only these indices (after step 4), comma list
ap.add_argument('--keep_labels', default='')   # keep only the polynomials with these core labels (c0, c15, ...; prime-independent)
ap.add_argument('--order', default='')
ap.add_argument('--out', default='')
ap.add_argument('--nodrop1', type=int, default=0)
ap.add_argument('--show', type=int, default=0)
ap.add_argument('--at', default='')            # specialise the finished chart at these parameter values (tests)
ap.add_argument('--zfirst', type=int, default=0)  # 1: the inverse variable zt first (for msolve -e: eliminate zt and the jets)
ap.add_argument('--singular', type=int, default=0)  # 1: also write <tag>.sing for Singular std, from the flint polynomials (NOT through qslib; K40)
ap.add_argument('--keepvars', default='')   # unknowns NOT to eliminate in step 3 (e.g. a5v)
ap.add_argument('--n17', default='drop', choices=['drop', 'zero', 'zeronob', 'inv'])  # a6v row c17: drop (necessary subsystem), zero (add N17 and c17|a6v=0), inv (invert N17: dropping c17 is then exact)
ap.add_argument('--ratio', type=int, default=0)   # 1: s1v -> nr2*s1v, nr3 -> nr2*nr3 (X37's ratio; invertible on nr2 != 0)
ap.add_argument('--core_keep', default='')     # use only these core polynomials (indices into the stage-10 core; 0-11 = stage 9)
A = ap.parse_args()
t0 = time.time()
p = A.p
d = json.load(open(A.core))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
gens = ctx.gens()
gen = dict(zip(names, gens))
idx = {n: i for i, n in enumerate(names)}
fix = {}
if A.spec != 'plane':
    for item in A.spec.split(','):
        k, v = item.split('=')
        num, _, den = v.partition('/')
        fix[k] = int(num) * pow(int(den) if den else 1, -1, p) % p


def conv(terms):
    dd = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        dd[tuple(m)] = fmpq(int(num), int(den) if den else 1)
    return ctx.from_dict(dd)


LINE = [int(x) for x in A.line.split(',')] if A.line else None
if LINE:
    _img = list(gens)
    _img[idx['h0']] = LINE[0] + LINE[1] * gens[idx['h0']]
    _img[idx['g0']] = LINE[2] + LINE[3] * gens[idx['h0']]


def sub(f):
    if LINE:
        f = f.compose(*_img)
    return f.subs({idx[k]: v for k, v in fix.items()}) if fix else f


ckeep = [int(x) for x in A.core_keep.split(',')] if A.core_keep else None
polys = [('c%d' % k, sub(conv(t))) for k, t in enumerate(d['stage%d' % A.stage]['polys']) if ckeep is None or k in ckeep]
polys = [(l, g) for l, g in polys if not g.is_zero()]
if A.ratio:
    img = list(gens)
    for v in ('s1v', 'nr3'):
        img[idx[v]] = gen['nr2'] * gen[v]
    rp = []
    for l, g in polys:
        g = g.compose(*img)
        while True:
            q, r = divmod(g, gen['nr2'])
            if not r.is_zero():
                break
            g = q
        rp.append((l, g))
    polys = rp
del d
guards = []
for gs in ('g0', 'h0', '8*h0 + g0'):
    g = sub(eval(gs.replace('^', '**'), {}, {n: gen[n] for n in ('h0', 'g0')}))
    if g.is_zero():
        raise SystemExit('on the guard locus %s' % gs)
    if g.total_degree() > 0:
        guards.append(g)
units = guards + [gen['nr2']]


def monic(f):
    return f * (fmpq(1) / f.leading_coefficient())


NODEDUPE = os.environ.get('M72_NODEDUPE') == '1'   # keep rows that are constant multiples of others (height probes at points)


def dedupe(ps):
    seen, out = set(), []
    for l, f in ps:
        if f.is_zero():
            continue
        f = monic(f)
        k = str(f) if not NODEDUPE else repr((len(out), str(f)))
        if k not in seen:
            seen.add(k)
            out.append((l, f))
    return out


def strip(f, us):
    for u in us:
        while not f.is_zero():
            q, r = divmod(f, u)
            if not r.is_zero():
                break
            f = q
    return f


def unit_part(c, us):
    if c.is_zero():
        return False
    return strip(c, us).total_degree() == 0


def subst(ps, f, i, cpiv, us):
    """fraction-free substitution x_i = -(f - cpiv x_i)/cpiv into ps (f removed); strip the units us"""
    mg = -(f - cpiv * gens[i])
    img0 = list(gens)
    img0[i] = ctx.from_dict({})
    new = []
    for l, h in ps:
        if h is f:
            continue
        dd = h.degrees()[i]
        if dd == 0:
            new.append((l, h))
            continue
        acc, cur, fact = ctx.from_dict({}), h, 1
        for k in range(dd + 1):
            hk = cur.compose(*img0) * fmpq(1, fact)
            if not hk.is_zero():
                acc = acc + hk * mg ** k * cpiv ** (dd - k)
            cur = cur.derivative(i)
            fact *= (k + 1)
        acc = strip(acc, us)
        if not acc.is_zero():
            new.append((l, acc))
    return new


polys = dedupe(polys)
N17 = None
if A.n17 != 'drop':
    i6 = idx['a6v']
    row = [(l, f) for l, f in polys if f.degrees()[i6] > 0]
    assert len(row) == 1 and row[0][1].degrees()[i6] == 1, 'a6v row not unique/linear'
    l17, f17 = row[0]
    al = f17.derivative(i6)
    be = f17 - al * gens[i6]
    co, fac = al.factor()
    nonu = [q for q, e in fac if not unit_part(q, units)]
    assert len(nonu) == 1, [str(q) for q in nonu]
    N17 = nonu[0]
    if A.n17 == 'zero':
        polys = [(l, f) for l, f in polys if l != l17] + [('N17', N17), ('b17', strip(be, units))]
    elif A.n17 == 'zeronob':          # the dropped-c17 chart restricted to N17 = 0 (candidates there, c17 ignored)
        polys = [(l, f) for l, f in polys if l != l17] + [('N17', N17)]
jet = [n for n in names if n not in ('h0', 'g0', 'nr2') and n not in fix]
dropped = []
if not A.nodrop1:
    changed = True
    while changed:
        changed = False
        for v in jet:
            occ = [(l, f) for l, f in polys if f.degrees()[idx[v]] > 0]
            if len(occ) == 1 and occ[0][1].degrees()[idx[v]] == 1:
                polys = [(l, f) for l, f in polys if f is not occ[0][1]]
                dropped.append((v, occ[0][0]))
                changed = True
elim = []
while True:
    best = None
    for l, f in polys:
        for v in jet:
            if v in A.keepvars.split(','):
                continue
            i = idx[v]
            if f.degrees()[i] != 1:
                continue
            c = f.derivative(i)
            if not unit_part(c, units):
                continue
            key = (len(c), len(f))
            if best is None or key < best[0]:
                best = (key, f, v, c, l)
    if best is None:
        break
    _, f, v, c, l = best
    polys = dedupe(subst(polys, f, idx[v], c, units))
    elim.append((v, l))
    jet.remove(v)
target = gen['nr2']
for g in guards:
    target = target * g
if A.n17 == 'inv':
    target = target * N17
res = dict(spec=A.spec, chart=A.chart, p=p, stage=A.stage, dropped=dropped, eliminated=elim, n17=A.n17, N17=str(N17)[:300] if N17 is not None else None)
if A.chart != 'N':
    ia, isv = idx['a3v'], idx['s1v']
    pick = None
    for l, f in sorted(polys, key=lambda lf: len(lf[1])):
        if os.environ.get('M72_E0') and l != os.environ['M72_E0']:
            continue                    # force the plane chart's split row (K59: at a point the size rule picks c0)
        if f.degrees()[ia] != 1:
            continue
        c = f.derivative(ia)
        co, fac = c.factor()
        nonunit = [(q, e) for q, e in fac if not unit_part(q, units)]
        if len(nonunit) == 1 and nonunit[0][1] == 1:
            Lq = nonunit[0][0]
            if Lq.degrees()[isv] == 1 and unit_part(Lq.derivative(isv), units):
                pick = (f, c, Lq, l)
                break
    assert pick, 'no smallest equation of the expected shape'
    f, c, Lq, l = pick
    res.update(E0=l, E0_terms=len(f), a3v_coeff_terms=len(c), L=str(monic(Lq)))
    if A.chart == 'B':
        polys = dedupe(subst(polys + [('L', Lq)], Lq, isv, Lq.derivative(isv), units))
    elif A.chart == 'A':
        polys = dedupe(subst(polys, f, ia, c, units + [Lq]))
        target = target * Lq
    else:
        target = target * Lq
idxs = list(range(len(polys)))
if A.keep:
    idxs = [int(x) for x in A.keep.split(',')]
if A.keep_labels:
    want = A.keep_labels.split(',')
    missing = [w for w in want if w not in [l for l, f in polys]]
    assert not missing, 'labels not in the chart: %s' % missing
    idxs = [i for i, (l, f) in enumerate(polys) if l in want]
if A.drop:
    dr = {int(x) for x in A.drop.split(',')}
    idxs = [i for i in idxs if i not in dr]
if A.maxdeg:
    idxs = [i for i in idxs if polys[i][1].total_degree() <= A.maxdeg]
labels = [l for l, f in polys]
polys = [f for l, f in polys]
allpolys = polys
polys = [polys[i] for i in idxs]
if A.at:
    at = {}
    for item in A.at.split(','):
        k, v = item.split('=')
        num, _, den = v.partition('/')
        at[idx[k]] = int(num) * pow(int(den) if den else 1, -1, p) % p
    polys = [f.subs(at) for f in polys]
    polys = [f for f in polys if not f.is_zero()]
    target = target.subs(at)
res.update(n_all=len(allpolys), kept=idxs, kept_labels=[labels[i] for i in idxs],
           all=[[i, labels[i], int(g.total_degree()), len(g), {n: int(e) for n, e in zip(names, g.degrees()) if e}]
                for i, g in enumerate(allpolys)] if A.show else None)
if A.wlin:
    polys = polys + [3 * gen['a2v'] + 5 * gen['a3v'] + 7 * gen['nr2'] + 11 * gen['nr3'] - int(A.wlin)]
if A.kummer:
    _kimg = list(gens)
    for item in A.kummer.split(','):
        v, k = item.split('=')
        _kimg[idx[v]] = gens[idx[v]] ** int(k)
    polys = [f.compose(*_kimg) for f in polys]
    target = target.compose(*_kimg)
    res.update(kummer=A.kummer)
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys) or target.degrees()[i]]
if A.order:
    order = [x for x in A.order.split(',') if x in used]
    assert sorted(order) == sorted(used), (order, used)
else:
    order = used
tag = A.out or 'c%s_L%d_p%d_%s_%s%s' % (A.chart, A.stage, p, A.spec.replace('=', '').replace(',', '_').replace('/', 'o'),
                                       'd%d' % A.maxdeg if A.maxdeg else 'all', ('_at' + A.at.replace('=', '').replace(',', '_')) if A.at else '')
os.makedirs(A.outdir or WORK, exist_ok=True)
path = os.path.join(A.outdir or WORK, tag + '.ms')
info = None
if A.singular:
    with open(os.path.join(WORK, tag + '.sing'), 'w') as fh:
        fh.write('ring R = %d, (%s, zt), dp;\noption(redSB);\nideal I =\n' % (p, ','.join(order)))
        fh.write(',\n'.join(str(f) for f in polys))
        fh.write(',\nzt*(%s)-1;\nideal G = std(I);\nprint("SIZE"); print(size(G));\nprint("VDIM"); print(vdim(G));\n'
                 'print("LEAD1"); print(lead(G[1]));\nquit;\n' % str(target))
res.update(path=None, line=A.line, wlin=A.wlin, variables=order, n=len(polys),
           max_terms=max(len(f) for f in polys), degrees=sorted(int(f.total_degree()) for f in polys),
           target=str(target)[:200], seconds=round(time.time() - t0, 1))
if A.json:
    assert LINE, '--json needs --line'
    zg = ctx.gens()
    jet = [n for n in order if n != 'h0']
    import math
    def _terms(f, extra=0):
        cs = f.coeffs()
        den = math.lcm(*[int(c.q) for c in cs]); num = math.gcd(*[int(c.p * (den // int(c.q))) for c in cs])
        out = []
        for e, c in zip(f.monoms(), cs):
            v = int(c.p) * (den // int(c.q)) // num
            out.append([int(e[idx['h0']]), [int(e[idx[n]]) for n in jet] + [extra], str(v)])
        return out
    J = {'param': 't', 'vars': jet + ['zt'], 'polys': [], 'source': {'chart': A.chart, 'p': p, 'line': A.line, 'ratio': A.ratio,
         'core_sha256': __import__('hashlib').sha256(open(A.core, 'rb').read()).hexdigest(), 'stage': A.stage, 'generator': 'swarm/M82/prior/chartq82.py'}}
    for i, f in enumerate(polys):
        J['polys'].append({'label': labels[idxs[i]], 'terms': _terms(f)})
    # inverse row zt*target - 1
    tt = [[k, e[:-1] + [1], c] for k, e, c in _terms(target)]
    tt.append([0, [0] * (len(jet) + 1), '-1'])
    J['polys'].append({'label': 'inv', 'terms': tt})
    json.dump(J, open(A.json, 'w'))
    res.update(json=A.json, jet=jet)
print('CHART', json.dumps(res), flush=True)
