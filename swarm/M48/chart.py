"""M48: X37-type charts on a stored core (cache/<tag>.out).

Last updated 2026-11-19 04:25 by M48 (Claude Fable 5.2)

The smallest equation of the core, E0, is linear in one unknown v:  E0 = c * mono(parameters) * Q * v + r0  with Q a
polynomial in the other unknowns and the parameters (found by factoring the coefficient of v).
  chart A (Q != 0): v = -r0 / (c mono Q) is substituted fraction-free into the other equations (parameter-monomial
                    content stripped); guard = (remaining parameters) * Q, one Rabinowitsch variable.
  chart B (Q = 0):  the equation Q = 0 is appended (then r0 = 0 follows); guard = remaining parameters.
  chart AN:         chart A without the substitution: the core as it is, guard = (remaining parameters) * Q.
  native:           the core as it is, guard = remaining parameters.
Together A and B cover the guarded parameter set.  Q may be a product of several irreducible factors: chart B is then
run per factor (--factor i), chart A guards all of them.

usage: swarm/sw run M48 swarm/M48/chart.py --core <tag> --chart A|B|native [--set s=1] [--timeout 600] [--verbose 2]
          [--eq 0] [--var k3v1] [--factor 0] [--elim N] [--last h] [--subst 1]
 --subst 1 (chart B): if Q is linear in a parameter with a constant coefficient, substitute that parameter (its
           non-vanishing is then guarded as a polynomial).
"""
import argparse, json, os, pickle, sys, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M48')
from flint import nmod_mpoly_ctx
from qslib import msolve
import j48

ap = argparse.ArgumentParser()
ap.add_argument('--core', required=True)
ap.add_argument('--chart', default='B')
ap.add_argument('--set', default='')
ap.add_argument('--eq', type=int, default=-1)
ap.add_argument('--var', default='')
ap.add_argument('--factor', type=int, default=-1)
ap.add_argument('--subst', type=int, default=0)
ap.add_argument('--elim', type=int, default=0)
ap.add_argument('--last', default='')
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--mode', default='g2')
ap.add_argument('--pairs', type=int, default=0)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--verbose', type=int, default=0)
ap.add_argument('--keep', type=int, default=0)
ap.add_argument('--show', type=int, default=0)
ap.add_argument('--tagout', default='')
ap.add_argument('--dry', type=int, default=0)
ap.add_argument('--guard', default=None)             # names whose product is the guard (default: all remaining parameters); '' = none
ap.add_argument('--singular', type=int, default=0)   # 1: solve with Singular std instead (input text written here from the
                                                     # flint polynomials, NOT through qslib: the independent solver leg, K40)
ap.add_argument('--linalg', type=int, default=0)     # msolve -l (44: probabilistic; only a unit at p > 2^15 is then sound)
ap.add_argument('--maxdeg', type=int, default=0)     # use only the core equations of total degree <= maxdeg (a subset: a unit is still sound)
A = ap.parse_args()
D = pickle.load(open('swarm/M48/cache/%s.out' % A.core, 'rb'))
p, order, pars = D['p'], list(D['order']), list(D['pars'])
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
gens = list(C.gens())


def modp(x):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p


vals = {}
for kv in [x for x in A.set.split(',') if x]:
    k, v = kv.split('=')
    vals[k] = modp(v)
if vals:
    sub = [C.constant(vals[n]) if n in vals else g for n, g in zip(order, gens)]
    F = [f.compose(*sub) for f in F]
    F = [f for f in F if f]
    pars = [n for n in pars if n not in vals]
pset = {order.index(n) for n in pars}
F = j48.dedupe([j48.strip_par_content(f, C, pset)[0] for f in F])
if A.maxdeg:
    F = [f for f in F if f.total_degree() <= A.maxdeg]
unk = [n for n in order if n not in pars and n not in vals]
res = dict(core=A.core, chart=A.chart, set=A.set, p=p, maxdeg=A.maxdeg)
guard = C.constant(1)
for n in (pars if A.guard is None else [x for x in A.guard.split(',') if x]):
    guard = guard * gens[order.index(n)]
if A.chart != 'native':
    # the pivot equation: smallest equation that is linear in an unknown
    best = None
    for i, f in enumerate(F):
        if A.eq >= 0 and i != A.eq:
            continue
        dg = f.degrees()
        for n in unk:
            if A.var and n != A.var:
                continue
            j = order.index(n)
            if dg[j] == 1 and (best is None or len(f) < best[0]):
                best = (len(f), i, j)
    assert best, 'no equation linear in an unknown'
    _, i0, j0 = best
    E0 = F[i0]
    cf = E0.derivative(j0)
    r0 = E0 - cf * gens[j0]
    c, fs = cf.factor()
    Qs = [q for q, e in fs if not j48.par_only(q, pset) or len(q) > 1]
    mono = [(str(q), int(e)) for q, e in fs if j48.par_only(q, pset) and len(q) == 1]
    res.update(pivot_eq=i0, pivot_var=order[j0], pivot_terms=len(E0), monomial_part=mono,
               Q=[str(q)[:400] for q in Qs], Qdegs=[dict(zip(order, [int(x) for x in q.degrees()])) for q in Qs])
    rest = [f for k, f in enumerate(F) if k != i0]
    if A.chart == 'A':
        new = []
        for g in rest:
            d = g.degrees()[j0]
            if d == 0:
                new.append(g); continue
            parts = j48.split_var(g, j0, C)
            pw_r = [C.constant(1)]; pw_c = [C.constant(1)]
            for _ in range(d):
                pw_r.append(pw_r[-1] * (-r0)); pw_c.append(pw_c[-1] * cf)
            acc = C.constant(0)
            for k, gk in parts.items():
                acc += gk * pw_r[k] * pw_c[d - k]
            acc = j48.strip_par_content(acc, C, pset)[0]
            # divide out powers of the Q factors (legitimate on Q != 0)
            for q in Qs:
                while True:
                    quo, rem = divmod(acc, q)
                    if rem:
                        break
                    acc = quo
            if acc:
                new.append(acc)
        F = j48.dedupe(new)
        for q in Qs:
            guard = guard * q
    elif A.chart == 'AN':                       # chart A without substitution: the core as it is, guard includes Q
        for q in Qs:
            guard = guard * q
    elif A.chart == 'B':
        k = A.factor if A.factor >= 0 else 0
        assert len(Qs) > k, 'no such factor'
        if A.factor < 0 and len(Qs) > 1:
            res['note'] = 'Q has %d factors: chart B run for factor 0 only' % len(Qs)
        Q = Qs[k]
        done = False
        if A.subst:
            for n in pars:
                j = order.index(n)
                if Q.degrees()[j] == 1 and Q.derivative(j).is_constant():
                    a = int(Q.derivative(j).leading_coefficient())
                    expr = -(Q - a * gens[j]) * pow(a, -1, p)        # parameter n = expr on Q = 0
                    sub = list(gens); sub[j] = expr
                    F = [f.compose(*sub) for f in rest + [r0]]
                    F = j48.dedupe([j48.strip_par_content(f, C, pset - {j})[0] for f in F if f])
                    guard = guard.compose(*sub)
                    res['substituted'] = '%s = %s' % (n, str(expr)[:300])
                    done = True
                    break
        if not done:
            F = rest + [r0, Q]
res.update(n=len(F), degrees=sorted(int(f.total_degree()) for f in F), terms=sorted(len(f) for f in F),
           guard=str(guard)[:300])
used = j48.active(F + [guard], order)
vorder = [n for n in used if n not in pars] + [n for n in pars if n in used]
if A.last:
    vorder = [n for n in vorder if n != A.last] + [A.last]
res['variables'] = vorder
tagout = A.tagout or '%s__%s_%s' % (A.core, A.chart, (A.set.replace('=', '').replace(',', '_').replace('/', 'o') or 'sym'))
src = 'swarm/M48/runs/%s.ms' % tagout
if A.singular:
    import subprocess, time as _t
    sing = 'swarm/M48/runs/%s.sing' % tagout
    with open(sing, 'w') as fh:
        fh.write('ring R = %d, (zg0,%s), dp;\noption(redSB);\nideal I =\n' % (p, ','.join(vorder)))
        fh.write(',\n'.join(str(f) for f in F))
        fh.write(',\nzg0*(%s)-1;\n' % str(guard))
        fh.write('ideal G = std(I);\nprint("SIZE"); print(size(G));\nprint("VDIM"); print(vdim(G));\nprint("LEAD"); print(lead(G));\nquit;\n')
    t1 = _t.time()
    try:
        r = subprocess.run(['timeout', str(int(A.timeout)), 'Singular', '-q'], stdin=open(sing), capture_output=True, text=True)
        out = r.stdout
    except Exception as e:      # noqa
        out = 'ERROR %s' % e
    res.update(singular=True, seconds=round(_t.time() - t1, 1), output=out[-600:], unit=('SIZE\n1\nVDIM\n0\nLEAD\n1' in out.replace(' ', '')),
               error=('error' in out.lower() or '?' in out))
    print('CHART', json.dumps(res), flush=True)
    if not A.keep:
        os.remove(sing)
    sys.exit(0)
info = msolve.write_input(src, j48.to_dicts(F, order, vorder), p, variables=vorder,
                          guards=[] if guard.is_constant() else j48.to_dicts([guard], order, vorder))
res['written'] = dict(variables=info.variables, n=info.n_polys, bytes=info.nbytes, sha256=info.sha256[:16])
if A.dry:
    print('CHART', json.dumps(res), flush=True); sys.exit(0)
run = msolve.run_msolve(src, timeout=A.timeout, mode=A.mode, threads=A.threads, elim=A.elim, max_pairs=A.pairs,
                        verbose=A.verbose, log_path=(src + '.log') if A.verbose else None, linalg=A.linalg or None,
                        executable='swarm/M48/msolve_lb.sh' if A.verbose else 'msolve')
ans = run.answer
res.update(linalg=A.linalg, seconds=round(run.seconds, 2), rss_mb=(run.max_rss_kb or 0) // 1024, returncode=run.returncode,
           timed_out=run.timed_out, elim=A.elim)
if not ans.ok:
    res.update(answer='NO ANSWER', reason=ans.reason)
elif ans.is_unit:
    res.update(answer='unit')
elif A.mode == 'solve':
    res.update(answer='solutions', dimension=ans.dimension, degree=ans.degree)
    os.replace(src + '.out', 'swarm/M48/cache/%s.sol.out' % tagout)
else:
    res.update(answer='basis', nbasis=len(ans.basis) if ans.basis else None)
    try:
        res['vdim'] = ans.vdim()
    except Exception as e:      # noqa
        res['vdim'] = 'error %s' % e
    if A.elim:
        res['eliminant'] = [str(b)[:2000] for b in ans.elimination_ideal()[:3]]
    if A.show:
        res['basis_head'] = [str(b)[:300] for b in (ans.basis or [])[:A.show]]
print('CHART', json.dumps(res), flush=True)
if not A.keep or os.path.getsize(src) > 1500000:
    os.remove(src)
if os.path.exists(src + '.out') and (not A.keep or os.path.getsize(src + '.out') > 1500000):
    os.remove(src + '.out')
