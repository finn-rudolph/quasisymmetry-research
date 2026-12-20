"""M293. Is the local system of local.py (ratio -1, divergent spin, third harmonic, shear) consistent?
For a rational g: series through order L, linear unknowns eliminated with unit pivots, then a Groebner basis of the
rest over Q (Singular, variables S with S^2+1, nu with inverse ni), saturated by the guards H != 0, nu != 0.
usage: elim.py <g> <L> [keep=<comma list of equation labels>]
Prints UNIT (no solution with H != 0 on this slice) or the basis.
"""
import sys
sys.path.insert(0, "swarm/M293")
from local import *
from qslib import singular


def to_dict(loc, f, names):
    a = loc.a
    ix = [a.idx[v] for v in names]
    out = {}
    for mon, c in f.to_dict().items():
        assert all(e == 0 for j, e in enumerate(mon) if j not in ix), (mon,)
        out[tuple(int(mon[j]) for j in ix)] = c
    return out


def groebner(loc, labels=None, extra=(), timeout=600, order='dp', show=True):
    a = loc.a
    eqs = [(k, f) for k, f in loc.eqs if labels is None or k in labels]
    names = ['S', 'nu', 'ni']
    for k, f in eqs + [('H', loc.Hval)] + list(extra):
        for v in loc.used(f):
            if v not in names:
                names.append(v)
    sn = {'S': 'Si', 'nu': 'nu', 'ni': 'ni'}
    vs = [sn.get(v, 'v' + v) for v in names] + ['zh']
    polys = [singular.poly(to_dict(loc, f, names), vs[:-1]) for k, f in eqs + list(extra)]
    polys += ['Si^2+1', 'nu*ni-1', '(' + singular.poly(to_dict(loc, loc.Hval, names), vs[:-1]) + ')*zh-1']
    script = singular.ring(0, vs, order) + '\nideal I = ' + ',\n'.join(polys) + ';\noption(redSB);\nideal G = std(I);\n'
    script += singular.emit('dim', 'dim(G)') + singular.emit('size', 'size(G)') + singular.emit('G', 'G')
    run = singular.run(script, timeout=timeout, max_rss_gb=2.5)
    if not run.ok:
        print('Singular NOT OK:', run.summary(), flush=True)
        return None
    G = run.values['G']
    if show:
        print('variables', vs, '| equations', [k for k, _ in eqs], flush=True)
        print('dim', run.values['dim'], 'size', run.values['size'], flush=True)
        print('UNIT' if G.strip() == '1' else 'BASIS ' + (G if len(G) < 3000 else G[:3000] + ' ...'), flush=True)
    return G


if __name__ == '__main__':
    G = sys.argv[1]
    Lmax = int(sys.argv[2])
    labels = None
    for s in sys.argv[3:]:
        if s.startswith('keep='):
            labels = s[5:].split(',')
    loc = Loc(G, depth=Lmax)
    free = {2: {'X': 'A'}, 3: {'U': 'R', 'V': 'R'}}
    for i in range(2, Lmax + 1):
        out = loc.step(free.get(i, {}))
    loc.linear_units()
    print('g =', G, 'H =', loc.a.show(loc.Hval), ' N_1 =', loc.a.show(loc.N1))
    loc.report(0)
    groebner(loc, labels)
