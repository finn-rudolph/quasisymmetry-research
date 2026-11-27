"""I95 checker: a core60 plane core (h0 = 0, params t = g0, u = s0) at random points (g0, s0), g0 s0 != 0:
Last updated 2026-11-26 18:35 by the I95 checker (Claude Opus 5.5) (swarm/M88/review/I95_CHECK.md)
msolve -g 2 -l 2 (exact) and Singular std (dp) with dim and vdim.  Positive control for stage <= 8 rows (M64: jets of
dimension 6 over every point of h0 = 0); consistency for stage <= 9 and 11 rows (no jet over a generic point).
usage: point_ctl.py CORE.pkl OUTDIR NPOINTS SEED
"""
import sys, os, random
from flint import nmod_mpoly_ctx
from qslib import msolve, singular

core, outdir, npts, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
import pickle
D = pickle.load(open(core, 'rb'))
p = D['p']
assert D['params'] == ['t', 'u'] and sorted(D['guard_str']) == ['t', 'u']
unk = [n for n in D['names'] if n not in ('t', 'u')]
C = nmod_mpoly_ctx.get(D['names'], p, 'degrevlex')
C1 = nmod_mpoly_ctx.get(unk, p, 'degrevlex')
polys = [C.from_dict(f) for f in D['polys']]
rng = random.Random(seed)
tag0 = os.path.basename(core).replace('.pkl', '')
print('%s: %d polys in %s, stages %s' % (tag0, len(polys), unk, sorted(set(D['stages']))))
for k in range(npts):
    g0, s0 = rng.randrange(1, p), rng.randrange(1, p)
    img = list(C1.gens()) + [C1.constant(g0), C1.constant(s0)]
    sub = [f.compose(*img, ctx=C1) for f in polys]
    sub = [f for f in sub if not f.is_zero()]
    path = os.path.join(outdir, '%s_pt%d.ms' % (tag0, k))
    msolve.write_input(path, sub, p, unk, keep_unused=True)
    r = msolve.run_msolve(path, timeout=600, mode='g2', threads=1, linalg=2)
    a = r.answer
    ms = '%s%s' % (a.status, '' if not a.ok or a.is_unit else ' vdim %s, %d elements' % (a.vdim(), len(a.basis)))
    script = 'ring r = %d, (%s), dp;\nideal I =\n%s;\nideal G = std(I);\n' % (
        p, ','.join(unk), ',\n'.join(str(f).replace(' ', '') for f in sub))
    script += singular.emit('dim', 'dim(G)') + singular.emit('size', 'size(G)') + \
        singular.emit('vdim', 'vdim(G)')
    s = singular.run(script, timeout=600)
    sv = s.values if s.ok else ('FAILED ' + s.reason)
    print('point %d (h0, g0, s0) = (0, %d, %d): %d rows; msolve %s (%.1f s); Singular %s (%.1f s)' % (
        k, g0, s0, len(sub), ms, r.seconds, sv, s.seconds), flush=True)
