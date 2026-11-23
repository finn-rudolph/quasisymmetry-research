# Last updated 2026-11-23 04:12 by the referee of M75 (Claude Opus 5.5)
"""Generator of M75's leaf systems (swarm/M75/leaves.py, theorem.md, result.md Sec. 1) as msolve targets, for
qslib/cluster/gen_solve.sh: writes the inputs only, solves nothing. Same system as leaves.py (perm 321, seed 0):
the scaled rows of stage <= Lrows of the v_s0 = 0 half on X41's chart, U1 = 1, the chart guard
w z r (r+8)(r+16)(r-2)(r-8) = 1 and phi_k = 0, phi_k the k-th non-unit content factor (sorted by degree, length, text)
of the stage-11 elimination macelim.run(11, '321', 0). Variables U1, U2, U3, A6..A2 (A7 too if Lrows = 11), z, r, w.
Meaning: [1] for leaf k = no kernel vector of J11 with v_s0 = 0 and v_s1 != 0 over phi_k = 0 (mod p, CLAIM); all 28
leaves [1] (with the charts U1 = 0, iiscaled.py chart=2,3) = no kernel with v_s0 = 0 on the whole chart (mod p).
k = 0 writes the whole chart with U1 = 1 (no phi): its [1] alone would replace all 28 leaves.
Run from the repository root.  usage: leaf_gen.py p outdir [Lrows=10] [k1,k2,..  default 18..28]
Writes outdir/m75_leaf_p<p>_L<Lrows>_<k>.ms and prints, per leaf, phi's degree and term count and the file's sha256."""
import sys, os, hashlib
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import m75lib, macelim
from qslib import msolve
import sympy as sp

p, outdir = int(sys.argv[1]), sys.argv[2]
Lrows = int(sys.argv[3]) if len(sys.argv) > 3 else 10
ks = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else list(range(18, 29))
os.makedirs(outdir, exist_ok=True)
R = macelim.run(11, '321', 0, verbose=False)
assert R['full'] and R['diag'][-1][0] == '1*U1' and R['diag'][-1][1] == [], R['diag']
phis = sorted(R['contents'].items(), key=lambda kv: (kv[1].total_degree(), len(kv[1]), kv[0]))
assert len(phis) == 28, len(phis)
S = m75lib.SNAMES
par, rows = m75lib.load(Lrows)
srows, seen, used = [], set(), set()
for st, lab, row in rows:
    W, sr = m75lib.scale_row(par, row)
    key = str(sorted((c, sorted(f.items())) for c, f in sr.items()))
    if key in seen:
        continue
    seen.add(key); srows.append(sr)
    for f in sr.values():
        for mon in f:
            used |= {S[i] for i, k in enumerate(mon) if k}
base = [n for n in ['A7', 'A6', 'A5', 'A4', 'A3', 'A2'] if n in used]
names = ['U1', 'U2', 'U3'] + base + ['z', 'r', 'w']
P0 = []
for sr in srows:
    poly = {}
    for j, c in enumerate(m75lib.UCOLS):
        for mon, co in sr.get(c, {}).items():
            ex = [0] * len(names)
            for i, k in enumerate(mon):
                if k:
                    ex[names.index(S[i])] += k
            ex[j] += 1
            poly[tuple(ex)] = poly.get(tuple(ex), 0) + co
    poly = {k: v for k, v in poly.items() if v != 0}
    if poly:
        P0.append(poly)
ex = [0] * len(names); ex[0] = 1
P0.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})          # U1 = 1
r, z = sp.symbols('r z')
G = sp.Poly(sp.expand(z * r * (r + 8) * (r + 16) * (r - 2) * (r - 8)), r, z)
guard = {tuple([0] * len(names)): Fraction(-1)}
for (er, ez), co in G.terms():
    ex = [0] * len(names); ex[names.index('r')] = er; ex[names.index('z')] = ez; ex[names.index('w')] = 1
    guard[tuple(ex)] = Fraction(int(co))
P0.append(guard)                                                                        # chart guard
print('stage-11 elimination 321/0: last row U1 = 0, %d content factors; rows of stage <= %d: %d distinct; variables %s'
      % (len(phis), Lrows, len(srows), names), flush=True)
for k in ks:
    if k == 0:
        path = os.path.join(outdir, 'm75_leaf_p%d_L%d_0.ms' % (p, Lrows))
        msolve.write_input(path, P0, p, names)
        print('leaf  0 (whole chart, U1 = 1, no phi) -> %s sha256 %s' % (path, hashlib.sha256(open(path, 'rb').read()).hexdigest()))
        continue
    s, phi = phis[k - 1]
    q = {}
    for mon, co in phi.to_dict().items():
        ex = [0] * len(names)
        for v, e in zip(['r', 'z', 'A2'], mon):
            if int(e):
                ex[names.index(v)] = int(e)
        q[tuple(ex)] = Fraction(int(co.p), int(co.q))
    path = os.path.join(outdir, 'm75_leaf_p%d_L%d_%d.ms' % (p, Lrows, k))
    msolve.write_input(path, P0 + [q], p, names)
    print('leaf %2d: phi deg %d, %d terms -> %s sha256 %s' % (k, phi.total_degree(), len(phi), path,
          hashlib.sha256(open(path, 'rb').read()).hexdigest()), flush=True)
