"""I95 checker: a core60 plane core (params t = g0, u = s0, h0 = 0) restricted to the line g0 = a + b T, s0 = c + d T.
Last updated 2026-11-26 18:35 by the I95 checker (Claude Opus 5.5) (swarm/M88/review/I95_CHECK.md)
Writes an msolve input (optionally Kummer-weighted, as ms60 --wsub) and/or a Singular script, with the guard row
zg0 * (g0 s0)^2 - 1 (the core's expressions g0 s0 times its pivot guards t u, exactly as ms60 builds it).

usage: line_sys.py CORE.pkl OUTBASE a b c d [--wsub W] [--sing ORDER] [--ms 1]
  --sing dp   : Singular script on the (possibly Kummer-substituted) polynomials, ordering dp
  --sing wp   : Singular script on the UNSUBSTITUTED polynomials, ordering wp(weights of W; T and zg0 weight 1)
"""
import sys, pickle, argparse
from flint import nmod_mpoly_ctx
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('out')
ap.add_argument('a', type=int); ap.add_argument('b', type=int); ap.add_argument('c', type=int); ap.add_argument('d', type=int)
ap.add_argument('--wsub', default=''); ap.add_argument('--sing', default=''); ap.add_argument('--ms', type=int, default=1)
A = ap.parse_args()
D = pickle.load(open(A.core, 'rb'))
p = D['p']
assert D['params'] == ['t', 'u'] and D['meta']['exprs'] == ('-', 't', 'u'), (D['params'], D['meta']['exprs'])
assert sorted(D['guard_str']) == ['t', 'u'], D['guard_str']
unk = [n for n in D['names'] if n not in ('t', 'u')]
C = nmod_mpoly_ctx.get(D['names'], p, 'degrevlex')
N2 = unk + ['T']
C2 = nmod_mpoly_ctx.get(N2, p, 'degrevlex')
g2 = dict(zip(N2, C2.gens()))
G0 = C2.constant(A.a) + C2.constant(A.b) * g2['T']
S0 = C2.constant(A.c) + C2.constant(A.d) * g2['T']
img = [g2[n] for n in unk] + [G0, S0]
polys = [C.from_dict(f).compose(*img, ctx=C2) for f in D['polys']]
nz = [f for f in polys if not f.is_zero()]
print('core %s: %d polys -> %d non-zero on the line g0 = %d + %d T, s0 = %d + %d T (p %d)' % (
    A.core.split('/')[-1], len(polys), len(nz), A.a, A.b, A.c, A.d, p))
gd = (G0 * S0) * (G0 * S0)          # expressions g0 s0 (ms60) times the pivot guards t u
W = {}
if A.wsub:
    for item in A.wsub.split(','):
        v, w = item.split('=')
        if v in unk:
            W[v] = int(w)
work = nz
if A.wsub and A.sing != 'wp':
    wimg = list(C2.gens())
    for v, w in W.items():
        wimg[N2.index(v)] = g2[v] ** w
    work = [f.compose(*wimg, ctx=C2) for f in nz]
if A.ms:
    path = A.out + '.ms'
    msolve.write_input(path, work, p, N2, guards=[gd])
    print('wrote', path)
if A.sing:
    def ptxt(f):
        return str(f).replace(' ', '') if not f.is_zero() else '0'
    if A.sing == 'wp':
        wts = [1] + [W.get(n, 1) for n in unk] + [1]   # zg0, unknowns, T
        order = 'wp(%s)' % ','.join(map(str, wts))
    else:
        order = 'dp'
    lines = ['ring r = %d, (%s), %s;' % (p, ','.join(['zg0'] + N2), order), 'option(redSB);', 'ideal I =']
    rows = [ptxt(f) for f in work] + ['zg0*(%s)-1' % ptxt(gd)]
    lines.append(',\n'.join(rows) + ';')
    from qslib import singular
    lines += ['ideal G = std(I);', 'int isunit = (size(G) == 1) && (deg(G[1]) == 0);',
              singular.emit('unit', 'isunit'), singular.emit('size', 'size(G)'), singular.emit('dim', 'dim(G)')]
    open(A.out + '.sing', 'w').write('\n'.join(lines) + '\n')
    print('wrote', A.out + '.sing', 'order', order, 'rows', len(rows))
