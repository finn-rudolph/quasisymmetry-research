"""M107 prior-art check: the parameter edges of (AX0)(i)'s model-J core (M48) at finite core coordinates, mod p.
Last updated 2026-11-26 22:30 by the prior-art check of M107 (Claude Opus 5.5)

Adapted from swarm/M93/prior/pedge.py (M93's prior-art check) to the parameters (h, s, g1) of core107.py's pickle.

usage: swarm/sw run M107 swarm/M107/prior/edge107.py CORE.pkl --dir h|s|g1 --end zero|inf --at v1,v2 [--wk 3,2,4]
  The line through a random point along one parameter: --dir = a (end zero) or 1/a (end inf; every row multiplied by
  a^(its degree in that parameter)); the other two parameters fixed at --at (in the order h, s, g1 without --dir).
  For a != 0 (and the fixed values non-zero) the line lies in h s g1 != 0, where the core is the unit ideal mod 65521
  and 65519 (ec049f39, 43c16443; Lemma S), so V(I) lies in {a = 0} and a^k lies in I for some k.
  Measured, modulo p:
    k        : the least k with a^k in I (K84's (T1) order with theta = a at every point of the edge over this point,
               at finite core coordinates; k = 0: the line ideal is (1), nothing reduces there at finite coordinates);
    boundary : V(I + a): dimension, vdim if finite (on the Kummer cover x -> x^wk, which keeps dimensions and
               multiplies lengths by prod(wk) only at points off the coordinate planes).
A measurement for the prior-art check (CLAIM level, one prime, one engine pair, one point of the edge).
"""
import sys, os, pickle, argparse, time
from fractions import Fraction
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--dir', required=True); ap.add_argument('--end', required=True)
ap.add_argument('--at', required=True); ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--cores', default='4-7'); ap.add_argument('--mem', type=float, default=2.0)
ap.add_argument('--out', default='swarm/M107/scratch/edge')
ap.add_argument('--wk', default='1,1,1'); ap.add_argument('--kmax', type=int, default=80)
ap.add_argument('--minass', type=int, default=0)
A = ap.parse_args()
t0 = time.time()
os.makedirs(A.out, exist_ok=True)
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params'])
assert pars == ['h', 's', 'g1'], pars
unk = [n for n in names if n not in pars]
iu = [names.index(n) for n in unk]
others = [q for q in pars if q != A.dir]
vals = dict(zip(others, [Fraction(s).numerator * pow(Fraction(s).denominator, -1, p) % p for s in A.at.split(',')]))
ia = names.index(A.dir)
polys = []
for P in D['polys']:
    out = {}
    for m, c in P.items():
        c = int(c) % p
        for q, v in vals.items():
            c = c * pow(v, m[names.index(q)], p) % p
        key = tuple(m[i] for i in iu) + (m[ia],)
        out[key] = (out.get(key, 0) + c) % p
    out = {k_: v for k_, v in out.items() if v}
    if not out:
        continue
    if A.end == 'inf':
        da = max(k_[-1] for k_ in out)
        out = {k_[:-1] + (da - k_[-1],): v for k_, v in out.items()}
    polys.append(out)
V = unk + ['a']
wk = [int(x) for x in A.wk.split(',')]
kpolys = [{tuple(m[i] * wk[i] for i in range(len(unk))) + tuple(m[len(unk):]): c for m, c in P.items()} for P in polys]
tag = 'edge_%s_%s_%s_w%s' % (A.dir, A.end, A.at.replace(',', '_'), A.wk.replace(',', ''))
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, kpolys, p, V, keep_unused=True)
print('line %s = %s through %s = %s (p = %d): %d polys in %s; Kummer weights %s; input sha256 %s' % (
    A.dir, 'a' if A.end == 'zero' else '1/a', others, A.at, p, len(polys), V, wk, info.sha256[:16]), flush=True)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
ans = run.answer
print('DRL basis of the line ideal (Kummer form): %s' % run.summary(), flush=True)
try:
    unit = ans.is_unit
except msolve.NoAnswerError as e:
    print('  NO ANSWER (%s): unfinished, not a result' % e, flush=True)
    sys.exit(3)
if unit:
    print('  the line ideal is (1): the edge carries nothing at finite core coordinates (k = 0)', flush=True)
    sys.exit(0)
G = list(ans.basis)
print('  %d basis elements' % len(G), flush=True)
sc = ['ring r = %d, (%s), dp; short = 0;' % (p, ','.join(V)),
      'ideal G = ' + ',\n'.join(G) + ';', 'attrib(G, "isSB", 1);',
      'int k = 0; int kk;',
      'for (kk = 1; kk <= %d; kk++) { if (reduce(a^kk, G) == 0) { k = kk; break; } }' % A.kmax,
      singular.emit('k', 'k'),
      'ideal B = std(G + a);', singular.emit('dimB', 'dim(B)'),
      'int vB = -2; if (dim(B) == 0) { vB = vdim(B); }', singular.emit('vB', 'vB')]
if A.minass:
    sc += ['LIB "primdec.lib";', 'list M = minAssGTZ(B);', 'int i; string s = "";',
           'for (i = 1; i <= size(M); i++) { s = s + string(dim(std(M[i]))) + "/" + string(M[i]) + " | "; }',
           singular.emit('minB', 's'), singular.emit('nminB', 'size(M)')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if r.ok:
    v = r.values
    print('least k with a^k in I: %s; boundary V(I + a) at finite core coordinates: dim %s%s (Kummer cover)%s; %s' % (
        v['k'] if v['k'] != '0' else '> %d' % A.kmax, v['dimB'],
        (', vdim %s' % v['vB']) if v['vB'] != '-2' else '',
        ('; minimal primes %s: %s' % (v['nminB'], v['minB'][:600])) if A.minass else '', r.summary()), flush=True)
else:
    print('Singular: NOT OK (%s) %s' % (r.reason, r.summary()), flush=True)
    sys.exit(3)
print('done in %.1f s' % (time.time() - t0), flush=True)
