"""M77 prior-art check (I48): singular points of X41's constructed resonance surface {F = G = 0} in (h0, g0, a2, a3).

F, G from swarm/X41/runs/quadratic_elimination.json (X = a2, Y = a3). System: F, G, the six 2 x 2 minors of
d(F, G)/d(h0, g0, a2, a3), and a guard t * GUARD - 1 (GUARD = h0 g0 (g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0)(g0 + 6h0);
'cover' = g0 (g0 + 6h0)(2h0 - g0) only). msolve mod p. [1] = the surface is smooth over the guarded plane (mod p).
Also 'fibre': F, G, det d(F, G)/d(a2, a3) = 0 eliminated to (h0, g0) (the branch curve of the nine sheets).
usage: fgsing.py p chart|cover
"""
import sys, os, json, time
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

p, which = int(sys.argv[1]), sys.argv[2]
qe = json.load(open(os.path.join(ROOT, 'swarm', 'X41', 'runs', 'quadratic_elimination.json')))
names = ['h0', 'g0', 'a2v', 'a3v', 't']
Q = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
h, g, a2, a3, t = Q.gens()
env = {'h0': h, 'g0': g, 'a2v': a2, 'a3v': a3}
F = eval(qe['F'].replace('^', '**'), {}, env)
G = eval(qe['G'].replace('^', '**'), {}, env)
guard = g * (g + 6 * h) * (2 * h - g)
if which == 'chart':
    guard = guard * h * (g + 8 * h) * (g + 16 * h) * (g - 8 * h)
polys = [F, G]
var = [0, 1, 2, 3]
dF = [F.derivative(i) for i in var]
dG = [G.derivative(i) for i in var]
for i in range(4):
    for j in range(i + 1, 4):
        polys.append(dF[i] * dG[j] - dF[j] * dG[i])
polys.append(t * guard - 1)


def todict(f):
    d = {}
    for m, c in f.to_dict().items():
        c = (int(c.p) * pow(int(c.q), -1, p)) % p
        if c:
            d[tuple(m)] = c
    return d


path = os.path.join(ROOT, 'swarm', 'M77', 'scratch', 'fgsing_%s_p%d.ms' % (which, p))
info = msolve.write_input(path, [todict(f) for f in polys], p, names)
run = msolve.run_msolve(path, timeout=1200, mode='g2', threads=4)
ans = run.answer
res = 'NO ANSWER (%s)' % ans.reason if not ans.ok else ('[1]' if ans.is_unit else 'not unit: %d elements, vdim %s' % (
    len(ans.basis), ans.vdim()))
print('singular locus of {F = G = 0}, guard %s, mod %d: sha256 %s; %.1fs, maxrss %s kB: %s' % (
    which, p, info.sha256[:16], run.seconds, run.max_rss_kb, res))
if ans.ok and not ans.is_unit:
    print('  basis head:', [str(b)[:300] for b in ans.basis[:4]])
