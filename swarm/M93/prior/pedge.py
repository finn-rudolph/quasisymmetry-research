"""M93 prior-art check: the parameter edges of M60's three-parameter stage-11 core (core coordinates), modulo p.

usage: swarm/sw run M93 swarm/M93/prior/pedge.py CORE3.pkl --dir h0|g0|s0 --end zero|inf --at r1,r2 [--timeout S]
  The line through the random point: the parameter --dir runs along the line as a (zero: param = a; inf: param = 1/a,
  each core polynomial multiplied by a^(its degree in the parameter)); the other two parameters are fixed at --at
  (in the order h0, g0, s0 with --dir left out). For a != 0 the line lies in h0 g0 s0 != 0, where M88/W11ALL is the
  unit ideal mod 65521 (CLAIM), so the zero set V(I) of the line's ideal I lies in {a = 0} and I n F_p[a] = (a^k).
  Measured, modulo p:
    k        : the least k with a^k in I (msolve's DRL basis of the Kummer-substituted line, weights --wk, then
               Singular's reduce): the order of K84's (T1) with theta = a at every boundary point over this point of
               the edge, at finite core coordinates (k = 0: the line ideal is (1), the edge carries nothing there);
    boundary : V(I + a) (Singular std of basis + a): dimension, and vdim if finite (on the Kummer cover, which has
               the same dimension).
  A line core of spec60.py (parameter t only) instead: the edge is t = t0 + a at a root t0 = --at of the line's
  guard (g0 = 0 or s0 = 0 on the line), or t = 1/a with --at inf (--dir and --end are then only labels).
A measurement for the prior-art check (CLAIM level, one prime, one engine pair, one point of the edge).
"""
import sys, os, pickle, argparse, time
from fractions import Fraction
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--dir', required=True); ap.add_argument('--end', required=True)
ap.add_argument('--at', required=True); ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--cores', default='0-3'); ap.add_argument('--mem', type=float, default=2.5)
ap.add_argument('--out', default=os.environ.get('M93_SCR', '/tmp'))
ap.add_argument('--wk', default='3,2,4,3,5'); ap.add_argument('--kmax', type=int, default=60)
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params'])
unk = [n for n in names if n not in pars]
iu = [names.index(n) for n in unk]
polys = []
if pars == ['t']:
    # a line core (spec60.py): the edge is the root t0 = --at of the line's guard (t = t0 + a), or t = 1/a (--at inf)
    from flint import nmod_mpoly_ctx
    C = nmod_mpoly_ctx.get(unk + ['a'], p, 'degrevlex'); g = C.gens()
    if A.at != 'inf':
        f0 = Fraction(A.at); t0v = f0.numerator * pow(f0.denominator, -1, p) % p
        timg = g[-1] + t0v
    it = names.index('t')
    for P in D['polys']:
        if A.at == 'inf':
            dt = max(m[it] for m in P)
            out = {}
            for m, c in P.items():
                k_ = tuple(m[i] for i in iu) + (dt - m[it],)
                out[k_] = (out.get(k_, 0) + int(c)) % p
            out = {k_: v for k_, v in out.items() if v}
        else:
            acc = C.from_dict({})
            for m, c in P.items():
                mon = C.constant(int(c))
                for i, n in zip(iu, unk):
                    if m[i]:
                        mon = mon * g[unk.index(n)] ** m[i]
                acc += mon * timg ** m[it]
            out = {tuple(m): int(c) for m, c in zip(acc.monoms(), acc.coeffs())}
        if out:
            polys.append(out)
    A.dir = 't'
    # localise at the edge: the other factors of the line's guard h0(t) g0(t) s0(t) are inverted (variable zg)
    import sympy
    ts, as_ = sympy.Symbol('t'), sympy.Symbol('a')
    Gt = sympy.prod([sympy.sympify(e, locals={'t': ts}) for e in D['meta']['exprs'] if e != '-'])
    if A.at == 'inf':
        Ga = sympy.expand(Gt.subs(ts, 1 / as_) * as_ ** sympy.degree(Gt, ts))
    else:
        Ga = sympy.cancel(Gt.subs(ts, sympy.Rational(A.at) + as_) / as_)
    Gp = sympy.Poly(Ga, as_)
    LINE_GUARD = Gp
    gd = {}
    for (e,), c in Gp.terms():
        c = sympy.Rational(c)
        gd[(0,) * len(unk) + (1, e)] = int(c.p) * pow(int(c.q), -1, p) % p
    gd[(0,) * len(unk) + (0, 0)] = p - 1
    polys = [{k_[:-1] + (0, k_[-1]): v for k_, v in P.items()} for P in polys] + [gd]
    print('line edge: t = %s; guard zg * (%s) - 1' % ('1/a' if A.at == 'inf' else '%s + a' % A.at, Ga), flush=True)
else:
    assert pars == ['t', 'u', 'v']
    pname = {'h0': 't', 'g0': 'u', 's0': 'v'}[A.dir]
    others = [q for q in pars if q != pname]
    vals = dict(zip(others, [Fraction(s).numerator * pow(Fraction(s).denominator, -1, p) % p for s in A.at.split(',')]))
    ia = names.index(pname)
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
del D
import gc; gc.collect()
V = unk + (['zg'] if pars == ['t'] else []) + ['a']
# Kummer substitution x_i -> x_i^(w_i) (K70; 7ec0b7a5): F_p[x] -> F_p[x] is free, so membership of a^k and the
# dimension of V(I + a) are the same for the substituted ideal; it only makes the DRL basis cheap.
wk = [int(x) for x in A.wk.split(',')]
kpolys = [{tuple(m[i] * wk[i] for i in range(len(unk))) + tuple(m[len(unk):]): c for m, c in P.items()} for P in polys]
tag = 'pedge_%s_%s_%s' % (A.dir, A.end, A.at.replace(',', '_').replace('/', 'o'))
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, kpolys, p, V, keep_unused=True)
print('core %s, line %s = %s through %s = %s (p = %d): %d polys in %s; Kummer weights %s; input sha256 %s' % (
    os.path.basename(A.core), A.dir, 'a' if A.end == 'zero' else '1/a', [q for q in ('h0', 'g0', 's0') if q != A.dir],
    A.at, p, len(polys), V, wk, info.sha256[:16]), flush=True)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
ans = run.answer
print('DRL basis of the line ideal (Kummer form): %s' % run.summary(), flush=True)
try:
    unit = ans.is_unit
except msolve.NoAnswerError as e:
    print('  NO ANSWER (%s): unfinished, not a result' % e, flush=True)
    sys.exit(3)
if unit:
    print('  the line ideal is (1) already: the edge carries nothing at finite core coordinates (k = 0)', flush=True)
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
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if r.ok:
    v = r.values
    print('least k with a^k in I: %s; boundary V(I + a) at finite core coordinates: dim %s%s (Kummer cover); %s' % (
        v['k'] if v['k'] != '0' else '> %d' % A.kmax, v['dimB'],
        (', vdim %s' % v['vB']) if v['vB'] != '-2' else '', r.summary()), flush=True)
else:
    print('Singular: NOT OK (%s) %s' % (r.reason, r.summary()), flush=True)
print('done in %.1f s' % (time.time() - t0), flush=True)
