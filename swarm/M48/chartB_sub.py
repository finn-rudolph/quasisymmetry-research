"""M48: chart B (Q = 0) of a stored core with g1 ELIMINATED through Q = 0 (Q = a*s*g1 + Q0, a constant, s a parameter or a
non-zero constant):  g1 = -Q0 / (a s).  Every core equation f = sum_i f_i g1^i (degree d in g1) is replaced by
    sum_i f_i (-Q0)^i (a s)^(d - i)      (= (a s)^d f(g1 = -Q0/(a s)))
and its parameter-monomial content (h, s) is stripped (units where h s != 0).  The pivot equation E0 = c m Q k3v1 + r0
is replaced by r0 (on Q = 0 E0 = r0), substituted the same way.  Guard: h s Q0 (g1 != 0 <=> Q0 != 0 when s != 0).
Equivalent to chart B of chart.py on {h s g1 != 0}.  One variable fewer than chart.py's chart B.

usage: swarm/sw run M48 swarm/M48/chartB_sub.py --core <tag> [--set s=1] [--maxdeg N] [--timeout 900] [--dry 1]
Last updated 2026-11-19 05:25 by M48 (Claude Opus 5.5)
"""
import argparse, json, os, pickle, sys
from fractions import Fraction
sys.path.insert(0, 'swarm/M48')
from flint import nmod_mpoly_ctx
from qslib import msolve
import j48

ap = argparse.ArgumentParser()
ap.add_argument('--core', required=True)
ap.add_argument('--set', default='')
ap.add_argument('--maxdeg', type=int, default=0)
ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--pairs', type=int, default=300)
ap.add_argument('--linalg', type=int, default=44)
ap.add_argument('--dry', type=int, default=0)
ap.add_argument('--keep', type=int, default=0)
ap.add_argument('--tagout', default='')
ap.add_argument('--verbose', type=int, default=2)
A = ap.parse_args()
D = pickle.load(open('swarm/M48/cache/%s.out' % A.core, 'rb'))
p, order, pars = D['p'], list(D['order']), list(D['pars'])
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
G = dict(zip(order, C.gens()))
vals = {}
for kv in [x for x in A.set.split(',') if x]:
    k, v = kv.split('='); x = Fraction(v); vals[k] = x.numerator * pow(x.denominator, -1, p) % p
if vals:
    sub = [C.constant(vals[n]) if n in vals else G[n] for n in order]
    F = [f.compose(*sub) for f in F]
    pars = [n for n in pars if n not in vals]
pset = {order.index(n) for n in pars}
F = j48.dedupe([j48.strip_par_content(f, C, pset)[0] for f in F if f])
ig = order.index('g1'); iv = order.index('k3v1')
# pivot equation: the smallest equation linear in k3v1
E0 = min([f for f in F if f.degrees()[iv] == 1], key=len)
cf = E0.derivative(iv); r0 = E0 - cf * G['k3v1']
c, fs = cf.factor()
Qs = [q for q, e in fs if not j48.par_only(q, pset) or len(q) > 1]
assert len(Qs) == 1, 'Q must be irreducible here'
Q = Qs[0]
assert Q.degrees()[ig] == 1
lin = Q.derivative(ig)                  # a*s (or a constant on a line s = const)
assert len(lin) == 1 and j48.par_only(lin, pset), 'g1-coefficient of Q must be a parameter monomial'
Q0 = Q - lin * G['g1']
rest = [f for f in F if f is not E0] + [r0]
out = []
for f in rest:
    d = f.degrees()[ig]
    if d == 0:
        out.append(f); continue
    parts = j48.split_var(f, ig, C)
    pw_n = [C.constant(1)]; pw_d = [C.constant(1)]
    for _ in range(d):
        pw_n.append(pw_n[-1] * (-Q0)); pw_d.append(pw_d[-1] * lin)
    acc = C.constant(0)
    for i, fi in parts.items():
        acc += fi * pw_n[i] * pw_d[d - i]
    acc = j48.strip_par_content(acc, C, pset - {ig})[0]
    if acc:
        out.append(acc)
out = j48.dedupe(out)
if A.maxdeg:
    out = [f for f in out if f.total_degree() <= A.maxdeg]
guard = Q0
for n in pars:
    if n != 'g1':
        guard = guard * G[n]
used = j48.active(out + [guard], order)
vorder = [n for n in used if n not in pars] + [n for n in pars if n in used]
assert 'g1' not in vorder
res = dict(core=A.core, set=A.set, p=p, Q=str(Q)[:300], g1coef=str(lin), n=len(out),
           degrees=sorted(int(f.total_degree()) for f in out), terms=sorted(len(f) for f in out), guard=str(guard)[:300],
           variables=vorder, maxdeg=A.maxdeg)
tagout = A.tagout or '%s__Bsub_%s' % (A.core, A.set.replace('=', '').replace(',', '_') or 'sym')
src = 'swarm/M48/runs/%s.ms' % tagout
info = msolve.write_input(src, j48.to_dicts(out, order, vorder), p, variables=vorder,
                          guards=j48.to_dicts([guard], order, vorder))
res['written'] = dict(variables=info.variables, n=info.n_polys, bytes=info.nbytes, sha256=info.sha256[:16])
if A.dry:
    print('BSUB', json.dumps(res), flush=True); sys.exit(0)
run = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=A.threads, max_pairs=A.pairs, linalg=A.linalg or None,
                        verbose=A.verbose, log_path=(src + '.log') if A.verbose else None,
                        executable='swarm/M48/msolve_lb.sh' if A.verbose else 'msolve')
ans = run.answer
res.update(linalg=A.linalg, pairs=A.pairs, seconds=round(run.seconds, 2), rss_mb=(run.max_rss_kb or 0) // 1024,
           returncode=run.returncode, timed_out=run.timed_out)
if not ans.ok:
    res.update(answer='NO ANSWER', reason=ans.reason)
elif ans.is_unit:
    res.update(answer='unit')
else:
    res.update(answer='basis', nbasis=len(ans.basis or []))
    try:
        res['vdim'] = ans.vdim()
    except Exception as e:      # noqa
        res['vdim'] = 'error %s' % e
print('BSUB', json.dumps(res), flush=True)
for f in (src, src + '.out'):
    if os.path.exists(f) and (not A.keep or os.path.getsize(f) > 1500000):
        os.remove(f)
