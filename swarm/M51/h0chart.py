"""M51: the h0 = 0 core (as h0core.py, M31 export) in the sign-symmetry charts: v in {g0, s0} non-zero, the other odd
variables divided by v, u = v^2. Prints the parity check and the total degrees before/after; with --write writes the
chart system (variables: unknowns, other parameter, u; guard u * other) for msolve.

usage: swarm/sw run M51 swarm/M51/h0chart.py [--p 65521] [--L 10] [--v g0] [--write tag] [--run 1 --timeout 900]
"""
import argparse, json, os, sys, time
sys.path.insert(0, 'swarm/M41')
import census
from qslib.engines.axis import lin_elim
from qslib import msolve
from flint import nmod_mpoly_ctx, Ordering

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--v', default='g0')
ap.add_argument('--write', default='')
ap.add_argument('--run', type=int, default=0)
ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--pairs', type=int, default=0)
A = ap.parse_args()
p = A.p
ctx, names, conds = census.load_export('swarm/M31/runs/i3_L10.json', p, A.L)
polys = [g for g in (f.subs({'h0': 0}) for st, f in conds) if not g.is_zero()]
core, subs, guards = lin_elim(polys, names, p, protect=('h0',), params=('g0', 's0'), parameter_pivots=True)
print('core', len(core), 'guards', [str(g) for g in guards])
used = sorted({names[i] for f in core for i, e in enumerate(f.degrees()) if e}, key=names.index)
odd = {n for n in used if n[0] in 'as' or n.startswith('ni') or n in ('g0', 's0')}   # a_n, s_j, ni_n, g0, s0 odd (K55)
iv = names.index(A.v)
out, bad = [], 0
for f in core:
    ks = []
    for m in f.monoms():
        ks.append(sum(e for i, e in enumerate(m) if e and names[i] in odd))
    if len({k % 2 for k in ks}) != 1:
        bad += 1
    kmin = min(ks)
    new = {}
    for m, c, k in zip(f.monoms(), f.coeffs(), ks):
        e = list(m)
        e[iv] = 0
        e.append((k - kmin) // 2)            # exponent of u
        new[tuple(e)] = int(c)
    out.append(new)
print('parity violations', bad)
CU = nmod_mpoly_ctx.get(names + ['u'], p, Ordering.degrevlex)
G = [CU.from_dict(d) for d in out]
print('old degrees', sorted(int(f.total_degree()) for f in core))
print('new degrees', sorted(int(g.total_degree()) for g in G))
print('old terms', sum(len(f) for f in core), 'new terms', sum(len(g) for g in G))
if A.write:
    other = 's0' if A.v == 'g0' else 'g0'
    gu = dict(zip(names + ['u'], CU.gens()))
    guard = gu['u'] * gu[other]
    usedn = sorted({(names + ['u'])[i] for g in G for i, e in enumerate(g.degrees()) if e}, key=(names + ['u']).index)
    vorder = [n for n in usedn if n not in ('g0', 's0', 'u')] + [n for n in (other, 'u') if n in usedn]
    allnames = names + ['u']
    pos = [allnames.index(n) for n in vorder]
    todict = lambda f: {tuple(m[j] for j in pos): int(c) for m, c in zip(f.monoms(), f.coeffs())}
    src = 'swarm/M51/work/%s.ms' % A.write
    wi = msolve.write_input(src, [todict(g) for g in G], p, variables=vorder, guards=[todict(guard)])
    info = dict(tag=A.write, chart=A.v, vars=list(wi.variables), n=wi.n_polys, bytes=wi.nbytes,
                lint=msolve.lint_file(src).summary())
    if A.run:
        run = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=4, linalg=44, verbose=2,
                                log_path='swarm/M51/work/%s.log' % A.write, max_pairs=A.pairs)
        a = run.answer
        info.update(seconds=round(run.seconds, 1), rss_mb=(run.max_rss_kb or 0) // 1024, rc=run.returncode,
                    answer=('UNIT' if a.ok and a.is_unit else ('NON-UNIT' if a.ok else 'NO ANSWER: %s' % a.reason)))
        with open('swarm/M51/runs/results.jsonl', 'a') as fh:
            fh.write(json.dumps(info) + '\n')
        os.remove(src)
    print('RES', json.dumps(info))
