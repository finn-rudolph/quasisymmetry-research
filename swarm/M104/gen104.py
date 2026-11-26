"""M104 prior-art check: Z_0 inputs (M97's model, read-only use of swarm/M97/prior/z0lib.py) on a line of the
(h, s)-plane, in any Kummer weighting, plus the Newton-profile numbers of the rows in that weighting.
Last updated 2026-11-26 14:50 by the prior-art check of M104 (Claude Opus 5.5)

usage: gen104.py PKL OUT.ms [--test Z0|F1F2] [--line h0 | --line c0,c1] [--w v=k,...]
  PKL     the pickle of swarm/M97/prior/z0_build.py (built at 65521 into swarm/M104/scratch/)
  --line  h0: the coordinate line h = h0 (M97's calibration line for h0 = 3; parameter s);
          c0,c1: the generic line h = c0 + c1 s (parameter s)
  --w     Kummer exponents v -> v^k (unknowns e3_1, e3_2, e3_3, e4_2, e4_4; the parameter ss too): K70, sound for [1]
Prints: equations, variables, sha256, and per weighting the max (weighted) degree, the number of rows whose top form
has no unknown / has a pure parameter monomial, and the rows' (unknown degree, parameter degree) hull corners.
"""
import argparse, hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M97', 'prior'))
import z0lib
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('pkl'); ap.add_argument('out')
ap.add_argument('--test', default='Z0'); ap.add_argument('--line', default='3'); ap.add_argument('--w', default='')
A = ap.parse_args()
C = z0lib.load(A.pkl, verbose=False)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
G = dict(zip(names, ctx.gens()))
hh, ss = G['hh'], G['ss']
F, kap = FUN[:4], FUN[4]
sub = list(ctx.gens())
if ',' in A.line:
    c0, c1 = (int(x) for x in A.line.split(','))
    sub[names.index('hh')] = c0 + c1 * ss
    GU = [(c0 + c1 * ss) * ss, kap]
else:
    sub[names.index('hh')] = ctx.from_dict({(0,) * len(names): int(A.line) % p})
    GU = [ss, kap]
core, F, GU = ([f.compose(*sub) for f in L] for L in (core, F, GU))
T = {'Z0': core + F, 'F1F2': core + F[:2]}[A.test]
KUM = {}
for item in filter(None, A.w.split(',')):
    v, k = item.split('=')
    KUM[v] = int(k)
imgs = [g ** KUM.get(n, 1) for n, g in zip(names, ctx.gens())]
polys = [f.compose(*imgs) for f in T]
guards = [f.compose(*imgs) for f in GU]
vs = sorted({names[j] for f in polys + guards for j, d in enumerate(f.degrees()) if d}, key=names.index)
info = msolve.write_input(A.out, polys, p, variables=vs, guards=guards)
h = hashlib.sha256(open(info.path, 'rb').read()).hexdigest()
print('gen104: %s: %d equations in %d variables %s (%d guards), %d bytes, sha256 %s'
      % (os.path.basename(A.out), len(polys), len(vs), vs, len(guards), info.nbytes, h[:16]))

# Newton profile in the weighting (degrees after the substitution = weighted degrees)
par = [names.index('ss')]
unk = [j for j, n in enumerate(names) if n in vs and j not in par]
stats = []
for k, f in enumerate(polys):
    terms = list(f.to_dict().keys())
    deg = [sum(e) for e in terms]
    D = max(deg)
    top = [e for e, d in zip(terms, deg) if d == D]
    has_unk = any(e[j] for e in top for j in unk)
    pure_par = any(not any(e[j] for j in unk) for e in top)
    ud = max(sum(e[j] for j in unk) for e in terms)
    pd = max(sum(e[j] for j in par) for e in terms)
    stats.append((D, has_unk, pure_par, ud, pd))
print('gen104: max degree %d, sum of degrees %d; rows with no unknown in the top form %d / %d; with a pure parameter '
      'monomial in it %d; per row (deg, max unknown deg, max param deg): %s'
      % (max(s[0] for s in stats), sum(s[0] for s in stats), sum(not s[1] for s in stats), len(stats),
         sum(s[2] for s in stats), [(s[0], s[3], s[4]) for s in stats]))
