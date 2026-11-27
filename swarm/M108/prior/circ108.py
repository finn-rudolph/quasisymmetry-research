"""M108 prior-art check: Cramer circuits of the model-J core on a line h = c, their minimal common denominators mod
one 31-bit prime, and gcds between circuits.
Last updated 2026-11-27 10:20 by the prior-art check of M108 (Claude Opus 5.5)

Subcommands (run from the repository root through `swarm/sw run M108`):
  supp  CORE.pkl OUT.json --power k [--at a] [--perm 0123] [--ord dp] [--hline 3]
        cofactor support of g1^k at the point (h, s) = (hline, a) mod 2147483629 from one Singular `lift`
        (X47's supp.py with a variable permutation and ordering; perm '0123' = (x, z, w, g) as X47); --p prime
  union OUT.json SUPP1.json SUPP2.json ...   row-wise union of supports
  line  CORE.pkl SUPP.json DIR --power k [--order degasc_rev] [--hline 3] [--gen a,b,c,d]
        the K65 line system over Q[s] (M55's cert_line) and its square pivot system (struct); --gen: the line
        h = a + b t, s = c + d t instead (its degree in t is the total degree of the curve, for a generic line)
  den   DIR --N n [--pi 0] [--P prime]
        series of the canonical solution of the square system at PRIMES[pi] (cert_line.series), then the minimal
        common denominator in s by Pade of two independent random projections (lcm), written to DIR/den_<P>.json
  gcd   DEN1.json DEN2.json ...
        pairwise gcds mod P and the degree profile of each gcd's factorisation (small factors in full)
"""
import json, os, random, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M55'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'X47'))
import numpy as np
from fractions import Fraction
from flint import nmod_poly
import cert_line as cl


def data_line(core, power, hline, gen=None):
    """rows over Q[t]: on the line h = hline, s = t; or, with gen = (a, b, c, d), on h = a + b t, s = c + d t"""
    import pickle
    from math import comb
    ds = pickle.loads(open(core, 'rb').read())
    assert ds['names'] == ['k3v1', 'k3v3', 'k4v4', 'h', 's', 'g1']
    def pw(a, b, e):                                   # (a + b t)^e as {k: coefficient}
        return {k: comb(e, k) * a ** (e - k) * b ** k for k in range(e + 1)}
    rows = []
    for d in ds['polys']:
        poly = {}
        for m, c in d.items():
            x, y, w, h, s, g = map(int, m)
            if gen is None:
                key = (s, (x, y, w, g))
                poly[key] = poly.get(key, 0) + Fraction(*c) * hline ** h
                continue
            ph, ps = pw(gen[0], gen[1], h), pw(gen[2], gen[3], s)
            for i, u in ph.items():
                for j, v in ps.items():
                    key = (i + j, (x, y, w, g))
                    poly[key] = poly.get(key, 0) + Fraction(*c) * u * v
        rows.append({k: v for k, v in poly.items() if v})
    return ['x', 'y', 'w', 'g'], rows, (0, 0, 0, power)


def cmd_supp(a):
    from qslib import singular
    from qslib.msolve import parse_polynomial
    from flint import fmpq_mpoly_ctx
    names, rows, target = data_line(a.core, a.power, a.hline)
    perm = [int(ch) for ch in a.perm]
    pn = [names[i] for i in perm]
    p = a.p
    ctx = fmpq_mpoly_ctx.get(tuple(pn), ordering='degrevlex')
    point = []
    for row in rows:
        d = {}
        for (k, m), c in row.items():
            mm = tuple(m[i] for i in perm)
            d[mm] = (d.get(mm, 0) + int(c.numerator) * pow(int(c.denominator), -1, p) * pow(a.at, k, p)) % p
        point.append(ctx.from_dict({m: v for m, v in d.items() if v}))
    goal = ctx.from_dict({tuple(target[i] for i in perm): 1})
    sc = [singular.ring(p, pn, a.ord), singular.ideal(point, char=p), 'poly goal=' + singular.poly(goal) + ';',
          'matrix L=lift(I,ideal(goal));', 'int i; poly acc=0; for(i=1;i<=nrows(L);i++){acc=acc+L[i,1]*I[i];}',
          singular.emit('valid', 'acc==goal')]
    for i in range(len(rows)):
        sc.append(singular.emit('L%d' % i, 'string(L[%d,1])' % (i + 1)))
    t = time.time()
    ans = singular.run('\n'.join(sc), timeout=a.timeout, max_rss_gb=2.7)
    print('supp power %d at s = %d (h = %d) perm %s ord %s: %s' % (a.power, a.at, a.hline, a.perm, a.ord,
                                                                   ans.summary()), flush=True)
    if not ans.ok or ans.values.get('valid') != '1':
        print('UNFINISHED', ans.reason, flush=True)
        raise SystemExit(3)
    supp = []
    inv = {v: i for i, v in enumerate(perm)}
    for i in range(len(rows)):
        e = ans.values['L%d' % i]
        d = {} if e == '0' else parse_polynomial(e, pn)
        supp.append(sorted(tuple(int(m[inv[j]]) for j in range(4)) for m, v in d.items() if v))
    json.dump(supp, open(a.out, 'w'))
    print('terms %d per row %s (%.1f s)' % (sum(map(len, supp)), list(map(len, supp)), time.time() - t), flush=True)


def cmd_union(a):
    us = [json.load(open(f)) for f in a.supps]
    out = [sorted({tuple(m) for u in us for m in u[i]}) for i in range(len(us[0]))]
    json.dump(out, open(a.out, 'w'))
    print('union: terms %d per row %s' % (sum(map(len, out)), list(map(len, out))), flush=True)


def cmd_line(a):
    os.makedirs(a.dir, exist_ok=True)
    gen = tuple(int(v) for v in a.gen.split(',')) if a.gen else None
    names, rows, rhs = data_line(a.core, a.power, a.hline, gen)
    src = os.path.join(a.dir, 'system.json')
    sha = cl.write_system(src, 't' if gen else 's', names, rows, [str(i) for i in range(len(rows))],
                          {'core': cl.sha256_file(a.core), 'h': str(a.hline), 'gen': a.gen}, rhs={rhs: 1})
    sp = os.path.join(a.dir, 'support.json')
    json.dump({'system_sha256': sha, 'support': json.load(open(a.supp))}, open(sp, 'w'))
    print('exact system', sha, flush=True)
    cl.struct(src, sp, os.path.join(a.dir, 'struct.json'), order=a.order)


def ratrec(f, N, P, margin):
    m = nmod_poly([0] * N + [1], P)
    num, den = cl.ratrec_poly(f, m, P, (N - margin) // 2)
    ok = den.degree() >= 0 and num.degree() + den.degree() + margin <= N
    return num, den, ok


def cmd_den(a):
    sysf, stf = os.path.join(a.dir, 'system.json'), os.path.join(a.dir, 'struct.json')
    if a.P:
        cl.PRIMES[a.pi] = a.P
    P = cl.PRIMES[a.pi]
    prefix = os.path.join(a.dir, 'ser_N%d' % a.N)
    t = time.time()
    cl.series(sysf, stf, prefix, a.pi, a.pi + 1, a.N)
    Z = np.load('%s_%d.npz' % (prefix, P))
    X, t0 = Z['ser'].astype(np.int64), int(Z['t0'])
    print('series N = %d, n = %d, P = %d, t0 = %d: %.0f s' % (X.shape[0], X.shape[1], P, t0, time.time() - t),
          flush=True)
    dens = []
    for seed in (11, 23):
        rng = random.Random(seed)
        w = np.array([rng.randrange(1, P) for _ in range(X.shape[1])], dtype=np.int64)
        y = ((X @ (w >> 16)) % P * 65536 + (X @ (w & 0xFFFF))) % P
        num, den, ok = ratrec(nmod_poly([int(c) for c in y], P), X.shape[0], P, a.margin)
        print('projection %d: deg num %d, deg den %d, certain %s' % (seed, num.degree(), den.degree(), ok),
              flush=True)
        if not ok:
            print('UNFINISHED: N too small for this denominator', flush=True)
            raise SystemExit(3)
        dens.append(den)
    g = dens[0].gcd(dens[1])
    L = (dens[0] * dens[1]) // g
    shift = nmod_poly([(-t0) % P, 1], P)
    Dt = L.compose(shift)
    Dt = Dt * pow(int(Dt.coeffs()[-1]), -1, P)
    out = os.path.join(a.dir, 'den_%d.json' % P)
    json.dump({'P': P, 't0': t0, 'N': X.shape[0], 'deg': Dt.degree(), 'coeffs': [int(c) for c in Dt.coeffs()]},
              open(out, 'w'))
    print('common denominator (lcm of the two projections) degree %d in s; written %s (%.0f s)' % (
        Dt.degree(), out, time.time() - t), flush=True)
    fac = Dt.factor()
    prof = {}
    for f, e in fac[1]:
        prof.setdefault((f.degree(), e), []).append(f)
    print('factor profile (degree^mult x count):',
          ' '.join('%d^%d x%d' % (d, e, len(v)) for (d, e), v in sorted(prof.items())), flush=True)
    for (d, e), v in sorted(prof.items()):
        if d <= 2:
            print('  small factors deg %d ^%d: %s' % (d, e, [str(f) for f in v]), flush=True)
    os.remove('%s_%d.npz' % (prefix, P))


def cmd_gcd(a):
    ds = [json.load(open(f)) for f in a.dens]
    P = ds[0]['P']
    assert all(d['P'] == P for d in ds)
    polys = [nmod_poly(d['coeffs'], P) for d in ds]
    for i in range(len(polys)):
        for j in range(i + 1, len(polys)):
            g = polys[i].gcd(polys[j])
            fac = g.factor()[1] if g.degree() > 0 else []
            print('gcd(%s, %s): degree %d of %d, %d; factors %s' % (
                a.dens[i], a.dens[j], g.degree(), polys[i].degree(), polys[j].degree(),
                [(f.degree(), e, str(f) if f.degree() <= 2 else '') for f, e in fac]), flush=True)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('supp'); s.add_argument('core'); s.add_argument('out'); s.add_argument('--power', type=int)
    s.add_argument('--at', type=int, default=177); s.add_argument('--perm', default='0123')
    s.add_argument('--ord', default='dp'); s.add_argument('--hline', type=int, default=3)
    s.add_argument('--timeout', type=int, default=600); s.add_argument('--p', type=int, default=2147483629)
    s = sub.add_parser('line'); s.add_argument('core'); s.add_argument('supp'); s.add_argument('dir')
    s.add_argument('--power', type=int); s.add_argument('--order', default='degasc_rev')
    s.add_argument('--hline', type=int, default=3); s.add_argument('--gen', default='')
    s = sub.add_parser('den'); s.add_argument('dir'); s.add_argument('--N', type=int)
    s.add_argument('--pi', type=int, default=0); s.add_argument('--margin', type=int, default=12)
    s.add_argument('--P', type=int, default=0)
    s = sub.add_parser('gcd'); s.add_argument('dens', nargs='+')
    s = sub.add_parser('union'); s.add_argument('out'); s.add_argument('supps', nargs='+')
    a = ap.parse_args()
    {'supp': cmd_supp, 'union': cmd_union, 'line': cmd_line, 'den': cmd_den, 'gcd': cmd_gcd}[a.cmd](a)
