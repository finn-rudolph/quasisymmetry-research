"""M293. Driver for place.py: series with symbolic g through order L, elimination of linear unknowns, Groebner test.
usage: gelim.py <L> <real|complex> [keep=<labels>] [nogb] [order=<singular ordering>] [timeout=<s>]
"""
import sys, time
sys.path.insert(0, "swarm/M293")
from place import *
from qslib import singular


def to_dict(a, f, names):
    ix = [a.idx[v] for v in names]
    out = {}
    for mon, c in f.to_dict().items():
        assert all(e == 0 for j, e in enumerate(mon) if j not in ix), (mon,)
        out[tuple(int(mon[j]) for j in ix)] = c
    return out


def dump(loc, path):
    """numerators of the leftover equations, H and the product of the inverted g-factors, as Singular text."""
    import json
    a = loc.a
    eqs = [(k, a.numer(f)) for k, f in loc.eqs]
    Hn = a.numer(loc.Hval)
    lam = a.one
    for q, nm, qr in a.invq:
        lam = lam*qr
    lam = a.red(lam)
    names = ['S', 'nu', 'ni', 'g']
    for k, f in eqs + [('H', Hn)]:
        for v in loc.used(f):
            if v not in names:
                names.append(v)
    vs = [{'S': 'Si'}.get(v, 'v' + v) for v in names]
    data = dict(variables=vs, names=names,
                eqs={k: singular.poly(to_dict(a, f, names), vs) for k, f in eqs},
                H=singular.poly(to_dict(a, Hn, names), vs), lam=singular.poly(to_dict(a, lam, names), vs),
                inverted=[str(sp.factor(q)) for q, nm, qr in a.invq],
                solved=[(v, k) for v, k, val in loc.sol], real=loc.real, order=loc.order,
                free=loc.params[:loc.nfree])
    with open(path, 'w') as fh:
        json.dump(data, fh, indent=0)
    print('wrote', path, {k: len(v) for k, v in data['eqs'].items()}, flush=True)


def groebnerG(loc, labels=None, timeout=600, order='dp', show=True, extra_rel=(), guard=True, char=0):
    a = loc.a
    eqs = [(k, f) for k, f in loc.eqs if labels is None or k in labels]
    # numerators only: every inverse symbol is a unit off the exceptional set, which the guard zg removes
    eqs = [(k, a.numer(f)) for k, f in eqs]
    Hn = a.numer(loc.Hval)
    names = ['S', 'nu', 'ni', 'g']
    for k, f in eqs + [('H', Hn)]:
        for v in loc.used(f):
            if v not in names:
                names.append(v)
    sn = {'S': 'Si'}
    vs = [sn.get(v, 'v' + v) for v in names] + ['zh', 'zg']
    rel = [a.g['S']**2 + 1, a.g['nu']*a.g['ni'] - 1]
    lam = a.one
    for q, nm, qr in a.invq:
        lam = lam*qr
    polys = [singular.poly(to_dict(a, f, names), vs[:-2]) for f in [f for _, f in eqs] + rel + list(extra_rel)]
    polys += ['(' + singular.poly(to_dict(a, a.red(lam), names), vs[:-2]) + ')*zg-1']
    if guard:
        polys += ['(' + singular.poly(to_dict(a, Hn, names), vs[:-2]) + ')*zh-1']
    script = singular.ring(char, vs, order) + '\nideal I = ' + ',\n'.join(polys) + ';\noption(redSB);\nideal G = std(I);\n'
    script += singular.emit('dim', 'dim(G)') + singular.emit('size', 'size(G)') + singular.emit('G', 'G')
    t0 = time.time()
    run = singular.run(script, timeout=timeout, max_rss_gb=2.5)
    if not run.ok:
        print('Singular NOT OK:', run.summary(), flush=True)
        return None
    G = run.values['G']
    if show:
        print('variables', vs, '| equations', [k for k, _ in eqs], '| %.1f s' % (time.time() - t0), flush=True)
        print('dim', run.values['dim'], 'size', run.values['size'], flush=True)
        print('UNIT' if G.strip() == '1' else 'BASIS ' + (G if len(G) < 3000 else G[:3000] + ' ...'), flush=True)
    return G


if __name__ == '__main__':
    Lmax = int(sys.argv[1])
    real = sys.argv[2] == 'real'
    labels, gb, order, timeout = None, True, 'dp', 600
    for s in sys.argv[3:]:
        if s.startswith('keep='):
            labels = s[5:].split(',')
        if s == 'nogb':
            gb = False
        if s.startswith('order='):
            order = s[6:]
        if s.startswith('timeout='):
            timeout = int(s[8:])
    loc = LocG(Lmax, real=real)
    for i in range(2, Lmax + 1):
        t0 = time.time()
        out = loc.step()
        print('order', i, 'residuals:', {k: len(f) for k, f in out.items() if f}, '%.1f s' % (time.time() - t0), flush=True)
    loc.linear_units()
    a = loc.a
    print('H =', a.show(loc.Hval), ' N_1 =', a.show(loc.N1))
    print('inverted factors of g (exceptional values):')
    for q, nm, qr in a.invq:
        print('   ', nm, sp.factor(q), ' roots', sp.roots(sp.Poly(q, gS)) if sp.degree(q, gS) <= 2 else sp.Poly(q, gS).nroots(n=8))
    loc.report(0)
    dump(loc, 'swarm/M293/out/sym_%s_%d.json' % ('real' if real else 'complex', Lmax))
    if gb:
        groebnerG(loc, labels, timeout=timeout, order=order)
