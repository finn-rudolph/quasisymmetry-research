"""M93 prior-art check: the boundary at infinity of M60's stage-11 core, modulo p, in a weighted compactification.

usage: swarm/sw run M93 swarm/M93/prior/binf.py CORE.pkl --w 3,2,4,3,5 [--at VALUES | --tsym] [--charts 0,1,..]
       [--kmax 40] [--minass 0|1] [--timeout S]
  CORE.pkl : a core of swarm/M60/core60.py or spec60.py (unknowns s1v nr2 nr3 ni2 ni3, parameters t[,u,v])
  --w      : weights of the unknowns (parameters weight 0): the weighted projective closure P(1, w) of the fibre
  --at     : comma-separated values of the parameters (t or t,u,v), integers or a/b, read modulo p
  --tsym   : keep the line parameter t as a ring variable (family over the t-line, weight 0); line cores only
What it computes (Singular, modulo p, fail-closed runner):
  1. the top forms T_i = top_w(f_i) and the dimension of V(T) in P(w) (the boundary of the closure of the generators'
     scheme, set-theoretically);
  2. per chart x_j = 1 of P(1, w): J = (f_i^h with x_j = 1), tau the homogenising variable (weight 1):
     dim J, dim (J + tau), the least k with tau^k in J (the order of K84's (T1) at every boundary point of that chart:
     tau^k in J_q for all q), vdim(J + tau^k) where finite (the length of the thick boundary), and optionally the
     minimal primes of J + tau (number, dimensions).
Since the affine system is the unit ideal modulo p (the line / point tested), V(J) lies in tau = 0, so such a k exists.
Every number is modulo p at the stated point (CLAIM level, one engine), a measurement for the prior-art check.
"""
import sys, os, pickle, argparse, time
from fractions import Fraction
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument('core')
ap.add_argument('--w', default='3,2,4,3,5')
ap.add_argument('--at', default='')
ap.add_argument('--tsym', type=int, default=0)
ap.add_argument('--charts', default='')
ap.add_argument('--kmax', type=int, default=40)
ap.add_argument('--minass', type=int, default=0)
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--cores', default='0-3')
ap.add_argument('--mem', type=float, default=2.5)
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params'])
unk = [n for n in names if n not in pars]
w = [int(x) for x in A.w.split(',')]
assert len(w) == len(unk), (unk, w)
W = dict(zip(unk, w))
vals = {}
if A.at:
    for q, s in zip(pars, A.at.split(',')):
        f = Fraction(s)
        vals[q] = f.numerator * pow(f.denominator, -1, p) % p
keep_t = bool(A.tsym)
assert not (keep_t and vals), 'either --at or --tsym'
assert keep_t or len(vals) == len(pars), 'give every parameter a value'
idx_u = [names.index(n) for n in unk]
idx_p = [names.index(q) for q in pars]


def specialise(P):
    """dict exps->coeff over (unk + pars) -> dict over (unk [+ t]) with parameter values substituted"""
    out = {}
    for m, c in P.items():
        c = int(c) % p
        if keep_t:
            key = tuple(m[i] for i in idx_u) + tuple(m[i] for i in idx_p)
        else:
            for q, i in zip(pars, idx_p):
                c = c * pow(vals[q], m[i], p) % p
            key = tuple(m[i] for i in idx_u)
        if c:
            out[key] = (out.get(key, 0) + c) % p
    return {k: v for k, v in out.items() if v}


polys = [specialise(P) for P in D['polys']]
polys = [P for P in polys if P]
nu = len(unk)
if keep_t:
    # guard: zg * h0(t) g0(t) s0(t) - 1 (the line's guard, as ms60.py writes it), zg weight 0
    import sympy
    ts = sympy.Symbol('t')
    G = sympy.Poly(sympy.prod([sympy.sympify(e, locals={'t': ts}) for e in D['meta']['exprs'] if e != '-']), ts)
    polys = [{k + (0,): v for k, v in P.items()} for P in polys]
    gd = {}
    for (e,), c in G.terms():
        c = sympy.Rational(c)
        gd[(0,) * nu + (e, 1)] = int(c.p) * pow(int(c.q), -1, p) % p
    gd[(0,) * nu + (0, 0)] = p - 1
    polys.append(gd)
    print('guard zg * (%s) - 1' % G.as_expr(), flush=True)


def wdeg(m):
    return sum(w[i] * m[i] for i in range(nu))


tops, homs = [], []
for P in polys:
    Dg = max(wdeg(m) for m in P)
    tops.append({m: c for m, c in P.items() if wdeg(m) == Dg})
    homs.append({(Dg - wdeg(m),) + m: c for m, c in P.items()})   # tau first
extra = ['t', 'zg'] if keep_t else []
vars_T = unk + extra
vars_H = ['tau'] + unk + extra


def ptxt(P, vs, drop=None):
    """polynomial text; drop = index (in vs) of a variable set to 1"""
    terms = []
    for m, c in P.items():
        mon = []
        for i, e in enumerate(m):
            if e and i != drop:
                mon.append('%s^%d' % (vs[i], e) if e > 1 else vs[i])
        cc = c if c <= p // 2 else c - p
        terms.append(('%d' % cc) + ('*' + '*'.join(mon) if mon else ''))
    s = '+'.join(terms).replace('+-', '-')
    return s if s else '0'


def run(script, tag):
    r = singular.run(script, timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
    if not r.ok:
        print('  %s: NOT OK (%s) %s' % (tag, r.reason, r.summary()), flush=True)
        return None
    return r


print('core %s: %d polys in %s, params %s, p = %d; w = %s; %s' % (
    os.path.basename(A.core), len(polys), unk, pars, p, w,
    ('t symbolic' if keep_t else 'at ' + A.at)), flush=True)
# 1. top forms
sc = ['ring r = %d, (%s), dp; short = 0; option(redSB);' % (p, ','.join(vars_T)),
      'ideal T = ' + ',\n'.join(ptxt(P, vars_T) for P in tops) + ';',
      'ideal G = std(T);']
sc += [singular.emit('dimT', 'dim(G)'), singular.emit('nT', 'size(G)')]
if A.minass:
    sc += ['LIB "primdec.lib";', 'list M = minAssGTZ(T);', 'int i; string s = "";',
           'for (i = 1; i <= size(M); i++) { s = s + string(dim(std(M[i]))) + "/" + string(size(M[i])) + " "; }',
           singular.emit('minT', 's'), singular.emit('nminT', 'size(M)')]
r = run('\n'.join(sc), 'top forms')
if r is not None:
    v = r.values
    print('top forms: affine dim of V(T) = %s (P(w) dim %s), std size %s%s; %s' % (
        v['dimT'], int(v['dimT']) - 1 - (1 if keep_t else 0) if v['dimT'] not in ('-1',) else '-1', v['nT'],
        ('; minimal primes %s: dim/size %s' % (v['nminT'], v['minT'])) if A.minass else '', r.summary()), flush=True)
# 2. charts
charts = [int(x) for x in A.charts.split(',')] if A.charts else list(range(nu))
for j in charts:
    vs = [x for i, x in enumerate(vars_H) if i != j + 1]
    sc = ['ring r = %d, (%s), dp; short = 0; option(redSB);' % (p, ','.join(vs)),
          'ideal J = ' + ',\n'.join(ptxt(P, vars_H, drop=j + 1) for P in homs) + ';',
          'ideal G = std(J);', 'ideal B = std(G + tau);',
          'int k = 0; int kk;',
          'for (kk = 1; kk <= %d; kk++) { if (reduce(tau^kk, G) == 0) { k = kk; break; } }' % A.kmax,
          singular.emit('dimJ', 'dim(G)'), singular.emit('dimB', 'dim(B)'), singular.emit('k', 'k'),
          'int vB = -2; if (dim(B) == 0) { vB = vdim(B); }', singular.emit('vB', 'vB'),
          'int vK = -2; if (k > 0) { if (dim(B) == 0) { vK = vdim(std(G + tau^k)); } }', singular.emit('vK', 'vK')]
    if A.minass:
        sc += ['LIB "primdec.lib";', 'list M = minAssGTZ(G + tau);', 'int i; string s = "";',
               'for (i = 1; i <= size(M); i++) { s = s + string(dim(std(M[i]))) + "/" + string(vdim(std(M[i]))) + " "; }',
               singular.emit('minB', 's'), singular.emit('nminB', 'size(M)')]
    r = run('\n'.join(sc), 'chart %s' % unk[j])
    if r is not None:
        v = r.values
        print('chart %s = 1 (weight %d): dim J = %s, dim boundary (J + tau) = %s, least k with tau^k in J: %s%s%s%s; %s' % (
            unk[j], w[j], v['dimJ'], v['dimB'], v['k'] if v['k'] != '0' else '> %d' % A.kmax,
            ('; vdim(J + tau) = %s' % v['vB']) if v['vB'] != '-2' else '',
            ('; vdim(J + tau^k) = %s' % v['vK']) if v['vK'] != '-2' else '',
            ('; minimal primes of J + tau: %s (dim/vdim %s)' % (v['nminB'], v['minB'])) if A.minass else '',
            r.summary()), flush=True)
print('done in %.1f s' % (time.time() - t0), flush=True)
