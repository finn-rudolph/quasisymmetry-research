"""M107 prior-art check: exact check over Q of Lemma G'' (2e47fe33) for one reconstructed unit basis.
Last updated 2026-11-26 23:05 by the prior-art check of M107 (Claude Opus 5.5)

usage: swarm/sw run M107 swarm/M107/prior/verify107.py COREQ.pkl G.pkl [--p 65521]
  G.pkl: recon107.py --save (an --xinf unit: chart rows of the exact core in P(1; w), Kummer weights, guard
  zg^gw h s g1 - 1, tau^(k+1)). Rebuilds the unit's generators J over Q from COREQ.pkl (independently of the
  reconstruction, which used only residues), then in Singular (exact arithmetic over Q, degrevlex on the same
  variables):
   (G'0) every element of G is monic (leading coefficient 1) and no denominator is divisible by p;
   (G'1) G is a Groebner basis: std(G) has the same leading ideal as G and G reduces to 0 modulo std(G) and
         std(G) reduces to 0 modulo G (so (G) = (std(G)) and LM(G) generates LM((G)));
   (G'2) every generator of J reduces to 0 modulo G over Q;
   (G'3) modulo p: std(J mod p) has the leading ideal <LM(G)>.
  (T1f) again, by Singular: theta^k reduces to 0 modulo std(J mod p) (a second engine for unit107's msolve check).
  With all four, M85's Lemma G'' gives (T2f) for this unit at every maximal ideal above p; with (T1f) D = 1 (unit107)
  M85's Proposition P closes the unit's boundary at p. A check of the prior-art test, not refereed.
"""
import sys, os, pickle, argparse, time
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('G'); ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--timeout', type=float, default=900); ap.add_argument('--cores', default='4-7')
ap.add_argument('--mem', type=float, default=2.0)
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb')); S = pickle.load(open(A.G, 'rb'))
V = S['vars']; G = S['basis']; a = S['args']
names = list(D['names']); pars = list(D['params']); unk = [n for n in names if n not in pars]; nu = len(unk)
iu = [names.index(n) for n in unk]; ip = [names.index(q) for q in pars]
wk = [int(x) for x in a['wk'].split(',')]
from fractions import Fraction
J = []
if a['edge']:                                # as recon107.unit_polys (edge): theta = that parameter
    th = a['edge']; oth = [q for q in pars if q != th]
    assert V == unk + oth + ['zg', th]
    io = [names.index(q) for q in oth]; it = names.index(th)
    for P in D['polys']:
        out = {}
        for m, (num, den) in P.items():
            key = tuple(m[i] * wk[j] for j, i in enumerate(iu)) + tuple(m[i] for i in io) + (0, m[it])
            out[key] = out.get(key, Fraction(0)) + Fraction(num, den)
        out = {k_: v for k_, v in out.items() if v}
        if out:
            J.append(out)
    z = (0,) * nu
    J.append({z + (1, 1, a['gw'], 0): Fraction(1), z + (0, 0, 0, 0): Fraction(-1)})
    J.append({z + (0, 0, 0, a['k'] + 1): Fraction(1)})
    D['polys'] = []
else:
    W = [int(x) for x in a['xinf'].split(',')]; cc = a['chart']
    others = [j for j in range(nu) if j != cc]
    assert V == ['tau'] + ['y_' + unk[j] for j in others] + pars + ['zg']
for P in D['polys']:
    Dg = max(sum(W[j] * m[iu[j]] for j in range(nu)) for m in P)
    out = {}
    for m, (num, den) in P.items():
        wd = sum(W[j] * m[iu[j]] for j in range(nu))
        key = (Dg - wd,) + tuple(m[iu[j]] * wk[j] for j in others) + tuple(m[i] for i in ip) + (0,)
        out[key] = out.get(key, Fraction(0)) + Fraction(num, den)
    out = {k_: v for k_, v in out.items() if v}
    if out:
        J.append(out)
if not a['edge']:
    z = (0,) * (1 + len(others))
    J.append({z + (1, 1, 1, a['gw']): Fraction(1), z + (0, 0, 0, 0): Fraction(-1)})
    J.append({(a['k'] + 1,) + (0,) * (len(V) - 1): Fraction(1)})


def txt(P):
    out = []
    for m, c in P.items():
        c = Fraction(*c) if isinstance(c, tuple) else Fraction(c)
        mon = '*'.join(('%s^%d' % (V[i], e)) if e > 1 else V[i] for i, e in enumerate(m) if e)
        cs = ('(%d/%d)' % (c.numerator, c.denominator)) if c.denominator != 1 else ('(%d)' % c.numerator)
        out.append(cs + ('*' + mon if mon else ''))
    return '+'.join(out) if out else '0'


THV = a['edge'] if a['edge'] else 'tau'
bad = [i for i, P in enumerate(G) if any((Fraction(*c).denominator % A.p == 0) for c in P.values())]
print('G: %d elements, %d coefficients; denominators divisible by %d: %s' % (
    len(G), sum(len(P) for P in G), A.p, bad or 'none'), flush=True)
sc = ['ring r = 0, (%s), dp; option(redSB); option(redTail);' % ','.join(V),
      'ideal G = ' + ',\n'.join(txt(P) for P in G) + ';',
      'ideal J = ' + ',\n'.join(txt(P) for P in J) + ';',
      'int i; int monic = 1; for (i = 1; i <= ncols(G); i++) { if (leadcoef(G[i]) != 1) { monic = 0; } }',
      singular.emit('monic', 'monic'),
      'ideal S = std(G);',
      singular.emit('nS', 'size(S)'), singular.emit('nG', 'size(G)'),
      'int same = (size(reduce(lead(S), std(lead(G)))) == 0) && (size(reduce(lead(G), std(lead(S)))) == 0);',
      singular.emit('sameLM', 'same'),
      'attrib(G, "isSB", 1);',
      singular.emit('SinG', 'size(reduce(S, G)) == 0'),
      singular.emit('JinG', 'size(reduce(J, G)) == 0'),
      'ring rp = %d, (%s), dp;' % (A.p, ','.join(V)),
      'ideal Jp = imap(r, J); ideal Gp = imap(r, G);',
      'ideal SJ = std(Jp);',
      'int sameP = (size(reduce(lead(SJ), std(lead(Gp)))) == 0) && (size(reduce(lead(Gp), std(lead(SJ)))) == 0);',
      singular.emit('sameLMp', 'sameP'),
      singular.emit('T1p', 'reduce(%s^%d, SJ) == 0' % (THV, a['k']))]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if not r.ok:
    print('Singular NOT OK (%s) %s' % (r.reason, r.summary())); sys.exit(3)
v = r.values
print("(G'0) monic: %s; p-integral: %s" % (v['monic'] == '1', not bad))
print("(G'1) std(G) over Q: %s elements (G: %s); same leading ideal: %s; std(G) reduces to 0 mod G: %s" % (
    v['nS'], v['nG'], v['sameLM'] == '1', v['SinG'] == '1'))
print("(G'2) every generator of J reduces to 0 mod G over Q: %s" % (v['JinG'] == '1'))
print("(G'3) std(J mod %d) has the leading ideal <LM(G)>: %s" % (A.p, v['sameLMp'] == '1'))
print("(T1f) second engine: %s^%d reduces to 0 modulo Singular's std(J mod %d) (J contains %s^%d): %s" % (
    THV, a['k'], A.p, THV, a['k'] + 1, v['T1p'] == '1'))
ok = v['monic'] == '1' and not bad and v['sameLM'] == '1' and v['SinG'] == '1' and v['JinG'] == '1' and v['sameLMp'] == '1' \
    and v['T1p'] == '1'
print('ALL HYPOTHESES OF LEMMA G\'\' HOLD: %s; %s; %.1f s' % (ok, r.summary(), time.time() - t0))
sys.exit(0 if ok else 3)
