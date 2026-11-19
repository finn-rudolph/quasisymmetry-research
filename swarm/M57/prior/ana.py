"""Analyse the bivariate D's mod P: guard content, pairwise gcd, optional resultant of a pair.
usage: ana.py basic D1.npz D2.npz ...  |  ana.py res D1.npz D2.npz OUT.npz"""
import sys, time
import numpy as np
from flint import nmod_mpoly_ctx, nmod_poly
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def load(fn):
    Z = np.load(fn)
    P = int(Z['P']); D = Z['D']
    ctx = nmod_mpoly_ctx.get(('h', 'g'), P, 'lex')
    d = {(int(a), int(b)): int(D[a, b]) for a, b in np.argwhere(D != 0)}
    return P, ctx, ctx.from_dict(d)


def strip(F, ctx, P):
    h, g = ctx.gens()
    c = F.term_content()
    F = F // c                              # exact: c is a monomial dividing every term
    info = [('monomial', str(c))]
    for name, L in [('16h+g', 16 * h + g), ('8h+g', 8 * h + g), ('2h-g', 2*h - g), ('h+g', h + g)]:
        e = 0
        while True:
            q, r = divmod(F, L)
            if not r.is_zero():
                break
            F = q; e += 1
        info.append((name, e))
    return F, info


mode = sys.argv[1]
if mode == 'basic':
    Fs = {}
    for fn in sys.argv[2:]:
        P, ctx, F = load(fn)
        Fs[fn] = None
        G, info = strip(F, ctx, P)
        Fs[fn] = (ctx, G)
        log(fn, 'degrees', F.degrees(), 'total', F.total_degree(), 'terms', len(F), 'guard content', info,
            'stripped degrees', G.degrees(), 'total', G.total_degree())
    names = list(Fs)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            g = Fs[names[i]][1].gcd(Fs[names[j]][1])
            log('gcd', names[i], names[j], 'total degree', g.total_degree(), str(g)[:80])
    for fn in names:
        ctx, G = Fs[fn]
        t = time.time()
        fac = G.factor_squarefree()
        log(fn, 'squarefree factorisation exponents/degrees', [(f.total_degree(), e) for f, e in fac[1]], '%.1f s' % (time.time() - t))
elif mode == 'res':
    P, ctx, F1 = load(sys.argv[2]); _, _, F2 = load(sys.argv[3])
    G1, _ = strip(F1, ctx, P); G2, _ = strip(F2, ctx, P)
    log('stripped', G1.degrees(), G1.total_degree(), G2.degrees(), G2.total_degree())
    R = G1.resultant(G2, 'g')
    log('resultant in h: degree', R.degrees(), 'terms', len(R))
    co = [0] * (R.degrees()[0] + 1)
    for (a, b), c in R.to_dict().items():
        co[a] = int(c)
    np.savez_compressed(sys.argv[4], P=P, R=np.array(co, dtype=np.int64))
    r = nmod_poly(co, P)
    log('saved; R(0) == 0:', co[0] == 0, 'squarefree parts', [(f.degree(), e) for f, e in r.factor_squarefree()[1]][:10])
