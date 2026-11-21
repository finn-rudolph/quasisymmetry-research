"""M64: instrumented replay of M43's CORE10 elimination (swarm/M43/cluster/core10_sym.py; same rule, same order).

For each of the 18 eliminations it records the raw row (label) that became the pivot row, the coefficient of the
eliminated unknown in that RAW row (M31's normalised export), the pivot at the moment of elimination, and their ratio
(factored).  For the first unknown of a block the ratio is the accumulated monomial (products of earlier pivots raised
to the degrees of the row in the eliminated unknowns, divided by the stripped guard content); for an unknown whose
column was changed by an earlier elimination of the same stage (ni after a) the pivot is compared with the 2 x 2
minor of the raw block.  Also logged per pivot row: every substitution it underwent (variable, degree d, so the factor
pivot^d) and every stripped guard factor.
usage (repository root): SW_MEM_GB=6 SW_TIMEOUT=1500 swarm/sw run M64 swarm/M64/piv18.py [L=10]
"""
import sys, os, json, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M31'))
import qexp
from flint import fmpq, fmpz

L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
P0 = [Fraction(v) for v in ('1', '-2', '3/2')]
PARS = ('h0', 'g0', 's0')


def prim(f):
    if f.is_zero():
        return f, fmpq(1)
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    c = fmpq(den, num)
    f = f * c
    if f.leading_coefficient() < 0:
        f = -f; c = -c
    return f, c


t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
ctx, names, gen, ix = E.ctx, E.names, E.gen, E.ix
print('raw conditions: %d, %.1fs' % (len(E.conditions), time.time() - t0), flush=True)
pidx = [ix[n] for n in PARS]
RAW = {lab: f for st, lab, f in E.conditions}


def at_p0(c):
    val = Fraction(0)
    for mon, co in c.to_dict().items():
        t = Fraction(int(co.p), int(co.q))
        for i, n in enumerate(PARS):
            t *= P0[i] ** int(mon[pidx[i]])
        val += t
    return val


def par_only(c):
    return all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg)


def fac(c):
    if c.is_zero():
        return '0'
    co, fs = c.factor()
    return ' * '.join([str(co)] + ['(%s)^%d' % (str(b), e) if e > 1 else '(%s)' % str(b) for b, e in fs])


guards = [gen['g0']]
polys = []
for st, lab, f in E.conditions:
    pf, c = prim(f)
    polys.append([st, pf, lab, []])            # stage, poly, raw label, history
vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
cand = sorted([n for n in names if n[0] in 'asn' and n != 's0'], key=vkey)
zero = ctx.from_dict({})


def dedupe(polys):
    seen = {}
    for p in polys:
        if p[1].is_zero():
            continue
        k = str(p[1])
        if k not in seen or p[0] < seen[k][0]:
            seen[k] = p
    return list(seen.values())


def strip_guards(f):
    removed = []
    for q in guards:
        n = 0
        while not f.is_zero():
            quo, rem = divmod(f, q)
            if not rem.is_zero():
                break
            f = quo; n += 1
        if n:
            removed.append((str(q), n))
    return f, removed


log = []
for w in range(9, L + 1):
    changed = True
    while changed:
        changed = False
        polys = dedupe(polys)
        for v in cand:
            iv = ix[v]
            best = None
            for p in polys:
                st, f = p[0], p[1]
                if st > w or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if not par_only(cf):
                    continue
                if at_p0(cf) == 0:
                    continue
                key = (0 if cf.is_constant() else 1, st, len(cf), len(f))
                if best is None or key < best[0]:
                    best = (key, p, cf)
            if best is None:
                continue
            _, prow, cf = best
            st0, f, lab0, hist0 = prow
            if not cf.is_constant():
                for q, _e in cf.factor()[1]:
                    q = prim(q)[0]
                    if all(str(q) != str(g_) for g_ in guards):
                        guards.append(q)
            # report
            rawf = RAW[lab0]
            rawc = rawf.derivative(iv) if rawf.degrees()[iv] >= 1 else zero
            rawdeg = int(rawf.degrees()[iv])
            entry = dict(var=v, pass_=w, stage=st0, row=lab0, pivot=fac(cf), raw_deg=rawdeg,
                         raw_coef=(fac(rawc) if par_only(rawc) else 'jet-dependent (%d terms)' % len(rawc)),
                         history=list(hist0))
            log.append(entry)
            print('pass %d: %-4s row %-9s (stage %d)  pivot %s | raw coefficient %s | history %s  [%.0fs]' % (
                w, v, lab0, st0, entry['pivot'], entry['raw_coef'],
                ' '.join('%s^%d%s' % (hv, hd, ('/' + '.'.join('%s^%d' % r for r in hr)) if hr else '') for hv, hd, hr in hist0),
                time.time() - t0), flush=True)
            mg = -(f - cf * gen[v])
            img0 = list(ctx.gens()); img0[iv] = zero
            new = []
            for p in polys:
                if p is prow:
                    continue
                st, f2, lab2, hist2 = p
                d = f2.degrees()[iv]
                if d == 0:
                    new.append(p)
                    continue
                acc, cur, fact = zero, f2, 1
                for k in range(d + 1):
                    hk = cur.compose(*img0) * fmpq(1, fact)
                    if not hk.is_zero():
                        acc = acc + hk * mg ** k * cf ** (d - k)
                    cur = cur.derivative(iv)
                    fact *= (k + 1)
                acc, removed = strip_guards(acc)
                acc, c = prim(acc)
                if not acc.is_zero():
                    new.append([max(st, st0), acc, lab2, hist2 + [(v, int(d), removed)]])
            polys = new
            cand.remove(v)
            changed = True
            break
    polys = dedupe(polys)
json.dump(log, open(os.path.join(HERE, 'runs', 'piv18_L%d.json' % L), 'w'), indent=0)
print('guards', [str(g) for g in guards])
print('remaining polys by raw label and stage:', sorted((p[0], p[2]) for p in polys))
print('done %.1fs' % (time.time() - t0))
