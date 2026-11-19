"""Variant of line_test.py: specialise the symbolic core mod p on a point/line, drop a variable that occurs in only one
polynomial (linearly; it is then determined off its coefficient: necessary subsystem), eliminate further unknowns whose
pivot is a unit on the chart nr2 != 0 off the guards (constant x monomial in nr2 and the guard factors), one joint
inverse nr2 * guards * zt - 1.  usage: line_chart.py CORE.json stage p spec timeout [drop1=1] [mode g1] [maxpairs 300]"""
import sys, os, json, time
sys.path.insert(0, '/home/d92/Code/mhd')
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve

core, stage, p, spec, tmo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5])
drop1 = int(sys.argv[6]) if len(sys.argv) > 6 else 1
mode = sys.argv[7] if len(sys.argv) > 7 else 'g1'
mp = int(sys.argv[8]) if len(sys.argv) > 8 else 300
d = json.load(open(core))
names = d['names']
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
gen = dict(zip(names, ctx.gens()))
idx = {n: i for i, n in enumerate(names)}
fix = {}
if spec != 'plane':
    for item in spec.split(','):
        k, v = item.split('=')
        fix[k] = int(v) % p


def conv(terms):
    dd = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        dd[tuple(m)] = int(num) * pow(int(den) if den else 1, -1, p) % p
    return ctx.from_dict(dd)


sub = lambda f: f.subs({idx[k]: v for k, v in fix.items()}) if fix else f
polys = [g for g in (sub(conv(t)) for t in d['stage%d' % stage]['polys']) if not g.is_zero()]
guards = []
for gs in d['guards']:
    g = sub(eval(gs.replace('^', '**'), {}, {n: gen[n] for n in ('h0', 'g0')}))
    if g.is_zero():
        raise SystemExit('on guard %s' % gs)
    if g.total_degree() > 0:
        guards.append(g)
units = guards + [gen['nr2']]
# dedupe up to scalar
seen, P = set(), []
for f in polys:
    f = f * pow(int(f.leading_coefficient()), -1, p)
    k = str(f)
    if k not in seen:
        seen.add(k); P.append(f)
polys = P
jet = [n for n in names if n not in ('h0', 'g0', 'nr2') and n not in fix]
# drop variables occurring in exactly one polynomial, linearly
dropped = []
if drop1:
    changed = True
    while changed:
        changed = False
        for v in jet:
            occ = [f for f in polys if f.degrees()[idx[v]] > 0]
            if len(occ) == 1 and occ[0].degrees()[idx[v]] == 1:
                polys = [f for f in polys if f is not occ[0]]
                dropped.append(v); changed = True


def unit_part(c):
    """True if c is constant x product of powers of the unit factors"""
    if c.is_zero():
        return False
    for u in units:
        while True:
            q, r = divmod(c, u)
            if not r.is_zero():
                break
            c = q
    return c.total_degree() == 0


elim = []
while True:
    best = None
    for f in polys:
        for v in jet:
            i = idx[v]
            if f.degrees()[i] != 1:
                continue
            c = f.derivative(i)
            if not unit_part(c):
                continue
            key = (len(c), len(f))
            if best is None or key < best[0]:
                best = (key, f, v, c)
    if best is None:
        break
    _, f, v, c = best
    i = idx[v]
    mg = -(f - c * gen[v])
    img0 = list(ctx.gens()); img0[i] = ctx.from_dict({})
    new = []
    for h in polys:
        if h is f:
            continue
        dd = h.degrees()[i]
        if dd == 0:
            new.append(h); continue
        acc, cur, fact = ctx.from_dict({}), h, 1
        for k in range(dd + 1):
            hk = cur.compose(*img0) * pow(fact, -1, p)
            if not hk.is_zero():
                acc = acc + hk * mg ** k * c ** (dd - k)
            cur = cur.derivative(i); fact *= (k + 1)
        for u in units:
            while not acc.is_zero():
                q, r = divmod(acc, u)
                if not r.is_zero():
                    break
                acc = q
        if not acc.is_zero():
            new.append(acc)
    polys = new
    elim.append((v, str(c)[:60]))
    jet.remove(v)
target = gen['nr2']
for g in guards:
    target = target * g
CH = os.environ.get('CHART')
if CH:
    ia, isv = idx['a3v'], idx['s1v']
    pick = None
    for f in sorted(polys, key=len):
        if f.degrees()[ia] != 1:
            continue
        c = f.derivative(ia)
        co, fac = c.factor()
        nonunit = [(q, e) for q, e in fac if not unit_part(q)]
        if len(nonunit) == 1 and nonunit[0][1] == 1:
            Lq = nonunit[0][0]
            if Lq.degrees()[isv] == 1 and unit_part(Lq.derivative(isv)):
                pick = (f, c, Lq); break
    assert pick, 'no smallest equation of the expected shape'
    f, c, Lq = pick
    print('smallest equation', len(f), 'terms; a3v coefficient', len(c), 'terms; L =', str(Lq)[:200], flush=True)
    def subst(polys, f, i, cpiv):
        mg = -(f - cpiv * ctx.gens()[i]); img0 = list(ctx.gens()); img0[i] = ctx.from_dict({})
        new = []
        for h in polys:
            if h is f: continue
            dd = h.degrees()[i]
            if dd == 0: new.append(h); continue
            acc, cur, fact = ctx.from_dict({}), h, 1
            for k in range(dd + 1):
                hk = cur.compose(*img0) * pow(fact, -1, p)
                if not hk.is_zero(): acc = acc + hk * mg ** k * cpiv ** (dd - k)
                cur = cur.derivative(i); fact *= (k + 1)
            for u in units + ([Lq] if CH == 'A' else []):
                while not acc.is_zero():
                    q, r = divmod(acc, u)
                    if not r.is_zero(): break
                    acc = q
            if not acc.is_zero(): new.append(acc)
        return new
    if CH == 'B':
        polys = subst(polys + [Lq], Lq, isv, Lq.derivative(isv))
    else:
        polys = subst(polys, f, ia, c)
        target = target * Lq
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys) or target.degrees()[i]]
tag = '%s_chart%s_L%d_p%d_%s_m%d' % (os.path.basename(core).replace('.json', ''), os.environ.get('CHART', ''), stage, p, spec.replace('=', '').replace(',', '_'), mp)
path = os.path.join(os.path.dirname(os.path.abspath(core)), tag + '.ms')
info = msolve.write_input(path, polys, p, used, target=target, aux_last=True)
print('dropped', dropped, 'eliminated', elim)
print('input', path, 'vars', info.variables, 'polys', len(polys), 'max terms', max(len(f) for f in polys),
      'max tdeg', max(f.total_degree() for f in polys), 'joint target', str(target)[:80], flush=True)
r = msolve.run_msolve(path, timeout=tmo, mode=mode, threads=1, max_pairs=mp, verbose=2, log_path=path + '.log')
print('answer', r.answer.status, 'seconds %.1f' % r.seconds, 'maxrss MB', (r.max_rss_kb or 0) // 1024, 'rc', r.returncode,
      flush=True)
if r.answer.ok:
    print('unit?', r.answer.is_unit, 'vdim', None if r.answer.is_unit else r.answer.vdim())
else:
    print('NO ANSWER', r.answer.reason)
