"""M41: the (ii-a) line h0 = 0 in the chart of the sign symmetry (sign_symmetry.py): with t = g0, odd unknowns
x = t*y (a_n, s_j, ni_n), every condition becomes even or odd in t; odd ones are divided by t, and t^2 = u.  Then the
eliminant in u (msolve -P 1, u last, guard u != 0) gives the exceptional values g0^2 of the stage-L system with a
Rabinowitsch target (nr2: even, unchanged; ni2 = t*y_ni2: target y_ni2).
usage (repository root): python swarm/M41/even_line.py --p 101 --L 9 --target nr2 [--rur 1] [--append JSON]
  [--unit 1] [--timeout S] [--work DIR] [--json OUT] [--export PATH]
--append JSON: a previous record of this script (coeffs of a polynomial in u) appended as an equation, with --unit 1:
the stage-L system on h0 = 0 restricted to those u is [1] <=> no jet with the target != 0 there.
Evidence: mod p (CLAIM).  A root u0 of the eliminant gives the pair g0 = +-sqrt(u0)."""
import sys, os, time, json, argparse, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import nmod_mpoly_ctx, nmod_poly, Ordering
from qslib.engines.axis import lin_elim
from qslib import msolve as qm
import census

ODD = ('a', 's', 'ni')                      # prefixes of the odd unknowns (sign_symmetry.py)


def is_odd(name):
    return name.startswith('ni') or (name[0] in 'as' and name[1].isdigit())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--L', type=int, default=9)
    ap.add_argument('--target', default='nr2', choices=['nr2', 'ni2'])
    ap.add_argument('--rur', type=int, default=1)
    ap.add_argument('--unit', type=int, default=0)
    ap.add_argument('--append', default=None)
    ap.add_argument('--timeout', type=float, default=900)
    ap.add_argument('--threads', type=int, default=1)
    ap.add_argument('--work', default=None)
    ap.add_argument('--json', default=None)
    ap.add_argument('--export', default=None)
    a = ap.parse_args(argv)
    p, t0 = a.p, time.time()
    ctx, names, conds = census.load_export(a.export or os.path.join(census.ROOT, census.PARTS['iia'][0]), p, a.L)
    unk = [n for n in names if n not in ('h0', 'g0')]
    # ring: unknowns (odd ones renamed y_*), t, u
    new = [('y_' + n if is_odd(n) else n) for n in unk]
    ctx2 = nmod_mpoly_ctx.get(new + ['t', 'u'], p, Ordering.degrevlex)
    G = dict(zip(new + ['t', 'u'], ctx2.gens()))
    t = G['t']
    img = []
    for n in names:
        if n == 'h0':
            img.append(ctx2.from_dict({}))
        elif n == 'g0':
            img.append(t)
        elif is_odd(n):
            img.append(t * G['y_' + n])
        else:
            img.append(G[n])
    it, iu = (new + ['t', 'u']).index('t'), (new + ['t', 'u']).index('u')
    polys = []
    for st, f in conds:
        g = f.compose(*img, ctx=ctx2)
        if g.is_zero():
            continue
        # strip powers of t (t != 0), then check parity and replace t^2 by u
        d = {}
        par = None
        mins = min(e[it] for e in g.monoms())
        for e, c in zip(g.monoms(), g.coeffs()):
            k = e[it] - mins
            if par is None:
                par = k % 2
            elif k % 2 != par:
                raise SystemExit('condition not homogeneous under the sign symmetry: check sign_symmetry.py')
            e2 = list(e)
            e2[it] = 0
            e2[iu] = (k - par) // 2
            d[tuple(e2)] = int(c)
        h = ctx2.from_dict(d)
        if par:                                   # odd part: one factor t left over; t != 0, drop it
            pass
        polys.append(h)
    tgt = 'nr2' if a.target == 'nr2' else 'y_ni2'
    red, subs, pguards = lin_elim(polys, new + ['t', 'u'], p, protect=('u', tgt), params=('u',),
                                  parameter_pivots=True)    # pivots in u: guards (their roots are separate cases)
    used = [n for n in new + ['t', 'u'] if any(f.degrees()[(new + ['t', 'u']).index(n)] for f in red)]
    if 'u' not in used:
        used.append('u')
    if a.append:
        with open(a.append) as fh:
            rr = [json.loads(x) for x in fh if x.strip()]
        rr = [r for r in rr if r.get('coeffs') and r.get('p') == p][-1]
        e = sum((G['u'] ** k * (c % p) for k, c in enumerate(rr['coeffs']) if c % p), ctx2.from_dict({}))
        red = red + [e]
    print('even chart h0 = 0, stage %d, p %d: %d conditions -> %d after elimination, variables %s (%.1fs)' % (
        a.L, p, len(polys), len(red), used, time.time() - t0), flush=True)
    work = a.work or os.environ.get('TMPDIR', '/tmp')
    os.makedirs(work, exist_ok=True)
    path = os.path.join(work, 'even_h0_%d_L%d_%s%s.ms' % (p, a.L, tgt, '_app' if a.append else ''))
    variables = [n for n in used if n != 'u'] + ['u']
    guards = [G['u']] + [g for g in pguards if str(g) != 'u']
    qm.write_input(path, red, p, variables, target=G[tgt], guards=guards)
    if a.unit:
        r = qm.run_msolve(path, timeout=a.timeout, mode='g1', threads=a.threads)
    else:
        r = qm.run_msolve(path, timeout=a.timeout, mode='solve', param=1, threads=a.threads)
    ans = r.answer
    rec = dict(chart='even h0=0', p=p, L=a.L, target=a.target, appended=a.append, guards=[str(g) for g in guards],
               seconds=round(r.seconds, 1),
               rss_mb=(r.max_rss_kb or 0) // 1024)
    if not ans.ok:
        rec['status'] = 'NOANS: ' + ans.reason[:80]
    elif ans.is_unit:
        rec['status'] = 'unit'
    elif a.unit:
        rec['status'] = 'NOT unit'
    elif ans.dimension != 0:
        rec['status'] = 'positive-dimensional'
    else:
        txt = open(r.output_path).read().strip().rstrip(':')
        P = ast.literal_eval(txt.replace('\n', ''))
        lf, vs = P[1][4], P[1][3]
        rec['rur_degree'] = P[1][2]
        if list(lf) != [0] * (len(lf) - 1) + [1] or vs[-1] != 'u':
            rec['status'] = 'RUR: u does not separate (linear form %s)' % (lf,)
        else:
            E = nmod_poly([int(c) % p for c in P[1][5][1][0][1]], p)
            rec.update(status='eliminant in u = g0^2', degree=E.degree(), coeffs=[int(c) for c in E.coeffs()])
            fac = E.factor()[1]
            rec['factor_degrees'] = sorted([(q.degree(), e) for q, e in fac])
            rec['roots_u'] = sorted(int(-q[0] * pow(int(q[1]), -1, p) % p) for q, e in fac if q.degree() == 1)
            rec['roots_g0'] = sorted(x for x in range(1, p) if x * x % p in rec['roots_u'])
    print(json.dumps(rec), flush=True)
    if a.json:
        with open(a.json, 'a') as fh:
            fh.write(json.dumps(rec) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
