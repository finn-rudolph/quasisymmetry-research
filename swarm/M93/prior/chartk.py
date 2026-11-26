"""M93 prior-art check: the order of K84's (T1) at infinity over a whole line, in family form (t a ring variable).

usage: swarm/sw run M93 swarm/M93/prior/chartk.py LINECORE.pkl --w 2,1,3,2,2 --chart j [--wk 3,2,4,3,5] [--timeout S]
  LINECORE.pkl: a line core of spec60.py (unknowns s1v nr2 nr3 ni2 ni3, parameter t; meta exprs = h0, g0, s0 in t).
  Chart x_j = 1 of the weighted closure P(1, w) of the fibres, tau the homogenising variable, t a ring variable,
  guard zg * h0(t) g0(t) s0(t) - 1 (the line's UNIT holds there, so V(J) lies in tau = 0).
  Measured, modulo p: the least k with tau^k in J over the WHOLE line (msolve's DRL basis of J after the Kummer
  substitution x_i -> x_i^(wk_i) of the chart's unknowns, then Singular's reduce; the substitution is a free ring
  extension, so the membership is unchanged), and dim (J + tau) (the boundary over the line; the fibre dimension + 1
  if it is flat over the t-line).
A measurement for the prior-art check (CLAIM level, one prime, one engine pair).
"""
import sys, os, pickle, argparse, time
import sympy
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--w', default='2,1,3,2,2'); ap.add_argument('--chart', type=int, required=True)
ap.add_argument('--wk', default='3,2,4,3,5'); ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--kmax', type=int, default=60); ap.add_argument('--cores', default='0-3')
ap.add_argument('--mem', type=float, default=2.0)
ap.add_argument('--out', default=os.environ.get('M93_SCR', '/tmp'))
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); assert D['params'] == ['t']
unk = [n for n in names if n != 't']; nu = len(unk)
iu = [names.index(n) for n in unk]; it = names.index('t')
w = [int(x) for x in A.w.split(',')]; wk = [int(x) for x in A.wk.split(',')]
j = A.chart
rest = [i for i in range(nu) if i != j]
V = [unk[i] for i in rest] + ['t', 'zg', 'tau']           # tau last (smallest in DRL)
polys = []
for P in D['polys']:
    Dg = max(sum(w[i] * m[iu[i]] for i in range(nu)) for m in P)
    out = {}
    for m, c in P.items():
        x = [m[i] for i in iu]
        e = tuple(x[i] * wk[i] for i in rest) + (m[it], 0, Dg - sum(w[i] * x[i] for i in range(nu)))
        out[e] = (out.get(e, 0) + int(c)) % p
    out = {k_: v for k_, v in out.items() if v}
    if out:
        polys.append(out)
ts = sympy.Symbol('t')
G = sympy.Poly(sympy.prod([sympy.sympify(e, locals={'t': ts}) for e in D['meta']['exprs'] if e != '-']), ts)
gd = {}
for (e,), c in G.terms():
    c = sympy.Rational(c)
    gd[(0,) * len(rest) + (e, 1, 0)] = int(c.p) * pow(int(c.q), -1, p) % p
gd[(0,) * len(rest) + (0, 0, 0)] = p - 1
polys.append(gd)
del D
tag = 'chartk_%s_w%s_%s' % (os.path.basename(A.core).replace('.pkl', ''), A.w.replace(',', ''), unk[j])
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, polys, p, V, keep_unused=True)
print('line core %s (h0, g0, s0) = %s; P(1, w), w = %s; chart %s = 1; guard zg * (%s) - 1; Kummer %s; %d polys in %s; '
      'input sha256 %s' % (os.path.basename(A.core), '(3, 2t - 7, 2 + 11t)' if 'core3l' in A.core else '', w, unk[j],
                           G.as_expr(), wk, len(polys), V, info.sha256[:16]), flush=True)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
print('DRL basis: %s' % run.summary(), flush=True)
try:
    unit = run.answer.is_unit
except msolve.NoAnswerError as e:
    print('  NO ANSWER (%s): unfinished, not a result' % e, flush=True); sys.exit(3)
if unit:
    print('  J = (1): this chart carries no boundary over the line', flush=True); sys.exit(0)
B = list(run.answer.basis)
sc = ['ring r = %d, (%s), dp; short = 0;' % (p, ','.join(V)), 'ideal G = ' + ',\n'.join(B) + ';',
      'attrib(G, "isSB", 1);', 'int k = 0; int kk;',
      'for (kk = 1; kk <= %d; kk++) { if (reduce(tau^kk, G) == 0) { k = kk; break; } }' % A.kmax,
      singular.emit('k', 'k'), 'ideal Bd = std(G + tau);', singular.emit('dimB', 'dim(Bd)'),
      'ideal Bt = std(G + tau + t);', singular.emit('dimBt', 'dim(Bt)')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if r.ok:
    v = r.values
    print('  %d basis elements; least k with tau^k in J over the whole line: %s; dim(J + tau) = %s (over the line), '
          'dim(J + tau + t) = %s (over t = 0); %s' % (len(B), v['k'] if v['k'] != '0' else '> %d' % A.kmax,
                                                       v['dimB'], v['dimBt'], r.summary()), flush=True)
else:
    print('  Singular NOT OK (%s) %s' % (r.reason, r.summary()), flush=True)
print('done in %.1f s' % (time.time() - t0), flush=True)
