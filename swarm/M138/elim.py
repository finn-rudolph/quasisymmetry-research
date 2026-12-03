"""M138 (copy of brief/elim_probe.py with the exact linear algebra -l 2 named explicitly): the pure degree of a core60 pickle by ELIMINATION instead of a Macaulay probe.
Same object as X69's probe_core.py: the kappa-homogenised ideal I^h (each generator homogenised with kappa, weight 1,
to its top weighted degree; Kummer weights s1v 3, nr2 2, nr3 4, ni2 3, ni3 5, parameters and kappa 1).  Since I^h is
weighted-homogeneous, (I^h)_D is exactly the span of the degree-D monomial multiples of the generators (the Macaulay
space I_D of the probe), so the forms phi(params, kappa) in I_D are the degree-D part of J = I^h cap K[params, kappa].
J is computed here by msolve -e 5 (block DRL, the 5 unknowns first; --elim-drl given explicitly) on the Kummer image
(unknown v -> v^w), which is standard-homogeneous and has the same elimination ideal (flat extension; qslib/README.md,
Weighted inputs).  The smallest degree of an element of the reduced basis of J is the pure degree.
--sub a1:b1:a2:b2:a3:b3 (a two-parameter core with params t, u only): restrict I^h to the 2-dimensional subspace
W = {(t, u, kappa) = (a1 m + b1 l, a2 m + b2 l, a3 m + b3 l)} of (t, u, kappa)-space; J restricts into J_W, so for a
generic W the plane's pure degree is at least W's (a line through the origin is the special W with kappa = l).
usage: elim_probe.py CORE.pkl OUTDIR [--threads 4] [--timeout 1800] [--elim-drl 0] [--maxgb 1.8] [--sub ...] [--pairs M]
  [--w name=weight,...] (the h0 = 0 core: s1v=3,s2v=5,nr2=2,..,nr7=12,ni2=3,..,ni7=13); WRITE_ONLY=1 writes the input only
"""
import sys, os, pickle, argparse, re, time, json
from pathlib import Path
from collections import Counter
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('outdir')
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--timeout', type=float, default=1800)
ap.add_argument('--elim-drl', type=int, default=0); ap.add_argument('--maxgb', type=float, default=1.8)
ap.add_argument('--w', default='s1v=3,nr2=2,nr3=4,ni2=3,ni3=5')
ap.add_argument('--sub', default=None); ap.add_argument('--pairs', type=int, default=None)
ap.add_argument('--expect', default=None)   # M138: the input's sha256 must start with this, else exit 1
a = ap.parse_args()
t0 = time.time()
C = pickle.load(open(a.core, 'rb'))
P, names0, params = C['p'], list(C['names']), list(C['params'])
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
unk = [x for x in names0 if x not in params]
assert all(x in W for x in unk), (unk, W)
NE = len(unk)
w = [W.get(x, 1) for x in names0]
order = unk + params + ['k']                       # -e NE eliminates the unknowns
idx = [names0.index(x) for x in unk + params]
polys = []
for poly in C['polys']:
    ds = {e: sum(x * y for x, y in zip(e, w)) for e in poly}
    top = max(ds.values())
    d = {}
    for e, c in poly.items():
        if c % P == 0:
            continue
        # Kummer image: unknown exponent e_i -> e_i * w_i (standard degree = weighted degree); kappa fills to top
        ex = tuple(e[i] * (w[i] if names0[i] in unk else 1) for i in idx) + (top - ds[e],)
        d[ex] = c % P
    polys.append(d)
tag_sub = ''
if a.sub:
    from flint import nmod_mpoly_ctx
    S = [int(x) for x in a.sub.split(':')]
    assert params == ['t', 'u'] and len(S) == 6
    R1 = nmod_mpoly_ctx.get(order, P, 'degrevlex'); new = unk + ['m', 'l']; R2 = nmod_mpoly_ctx.get(new, P, 'degrevlex')
    g = dict(zip(new, R2.gens()))
    img = [g[x] for x in unk] + [S[0] * g['m'] + S[1] * g['l'], S[2] * g['m'] + S[3] * g['l'], S[4] * g['m'] + S[5] * g['l']]
    polys = [{tuple(e): int(c) for e, c in R1.from_dict(d).compose(*img, ctx=R2).to_dict().items()} for d in polys]
    polys = [d for d in polys if d]
    order = new; params = ['m', 'l']; tag_sub = '_W' + a.sub.replace(':', '.').replace('-', 'm')
degs = Counter(sum(next(iter(p))) for p in polys)
assert all(len({sum(e) for e in p}) == 1 for p in polys), 'not homogeneous after the Kummer image'
out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
tag = Path(a.core).stem + tag_sub + '_e%d_drl%d' % (NE, a.elim_drl)
info = msolve.write_input(str(out / (tag + '.ms')), polys, P, variables=order, keep_unused=True)
print('input %s: %d generators in %s, degrees %s, sha256 %s' % (tag, info.n_polys, order, dict(sorted(degs.items())),
                                                                  info.sha256), flush=True)
if a.expect and not info.sha256.startswith(a.expect):
    print('INPUT HASH MISMATCH: expected %s' % a.expect); sys.exit(1)
if os.environ.get('WRITE_ONLY'):
    print('written %s' % info.path); sys.exit(0)
run = msolve.run_msolve(info.path, timeout=a.timeout, mode="g2", threads=a.threads, elim=NE, elim_drl=a.elim_drl, max_pairs=a.pairs, linalg=2,
                        max_rss_gb=a.maxgb)
print(run.summary(), flush=True)
ans = run.answer
if not ans.ok:
    print('NO ANSWER: %s' % ans.reason); sys.exit(3)
if ans.is_unit:
    print('RESULT unit ideal (no elimination ideal to read)'); sys.exit(0)
E = ans.elimination_ideal()
term = re.compile(r'([+-]?)\s*(\d*)\s*\*?\s*((?:[A-Za-z_][A-Za-z0-9_]*(?:\^\d+)?\*?)*)')
def parse(s):
    s = s.replace(' ', '')
    terms = re.findall(r'[+-]?[^+-]+', s)
    res = []
    for t in terms:
        sign = -1 if t.startswith('-') else 1
        t = t.lstrip('+-')
        parts = t.split('*')
        c, ex = 1, {}
        for p in parts:
            if re.fullmatch(r'\d+', p):
                c *= int(p)
            else:
                v, _, e = p.partition('^')
                ex[v] = ex.get(v, 0) + (int(e) if e else 1)
        res.append(((sign * c) % P, ex))
    return res
rows = []
for g in E:
    tt = parse(g)
    dset = {sum(ex.values()) for c, ex in tt}
    rows.append((min(dset), max(dset), len(tt), tt))
rows.sort(key=lambda r: (r[0], r[2]))
hom = all(r[0] == r[1] for r in rows)
print('RESULT %s: elimination ideal in %s has %d basis elements; homogeneous %s; degrees %s' % (
    tag, order[NE:], len(rows), hom, dict(sorted(Counter(r[0] for r in rows).items()))), flush=True)
if rows:
    D = rows[0][0]
    print('PURE DEGREE %d (smallest degree of a basis element); elements of that degree: %d' % (
        D, sum(1 for r in rows if r[0] == D)))
    for r in rows:
        if r[0] > D + 2:
            break
        mons = ['*'.join('%s^%d' % (v, e) for v, e in sorted(ex.items())) for c, ex in r[3]]
        print('  deg %d, %d terms: %s%s' % (r[0], r[2], ' + '.join(mons[:8]), ' ...' if len(mons) > 8 else ''))
json.dump({'tag': tag, 'sha256': info.sha256, 'summary': run.summary(), 'basis': list(E)},
          open(out / (tag + '.json'), 'w'))
print('[%.0f s] done' % (time.time() - t0))
