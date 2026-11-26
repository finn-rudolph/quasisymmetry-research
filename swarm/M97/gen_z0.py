"""M97: generator of the Z_0 msolve inputs (for gen_solve.sh / msolve_ckpt.sbatch on the cluster, and locally).

Z_0 (R11 I82): M63's F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M40's stage-9 model at
g = 0; kappa_6 = 30 g'(x0)).  Builds M40's model at g = 0 with (h, s) symbolic (prior/z0_build.py, about 35 s), the
6-equation core of prior/z0lib.py (e3_1, e3_2, e3_3, e4_2, e4_4, hh, ss; valid on h s kappa_6 != 0), and writes
  L     core + a random line a hh + b ss = c   (random.Random(97), as prior/z0_ideal.py)   control: finite, non-empty
  Fi    core + F_i                                                                          finite (S_i = C n {F_i = 0})
  V     core + e3_3   (q + 4hs = 0, M96's N1)                                                finite
  Z0    core + F1 + F2 + F3 + F4                                                            Z_0: [1] expected
  FiFj  core + F_i + F_j                                                                    [1] expected (F1F2 gives Z_0)
  A     core alone                                                                          the curve (dimension 1)
with guards h s and kappa_6 (Rabinowitsch variables zg0, zg1 first; qslib.msolve.write_input), as
<out>/z0_<p>_<name>[_<ktag>].ms.  --kummer 'v=k,...' substitutes v -> v^k first (weighted F4, K70: sound for [1]; it
multiplies point counts).  --hashes FILE: every written file whose name FILE lists must have the listed sha256, else
exit 2 (the cluster input is then the one checked locally).
usage: python swarm/M97/gen_z0.py --p P --out DIR --tests Z0,F1F2 [--kummer e3_1=2,...] [--ktag w2] [--hashes FILE]
       [--pkl PATH]   (reuse a pickle of prior/z0_build.py instead of building it)
       [--h0 H]       (the h-line h = H instead of the plane: calibration; the L test is then meaningless)
Last updated 2026-11-26 11:33 by M97 (Claude Opus 5.5)
"""
import argparse, hashlib, os, random, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(HERE, 'prior'))

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--tests', default='Z0,F1F2')
ap.add_argument('--kummer', default='')
ap.add_argument('--ktag', default='')
ap.add_argument('--hashes', default='')
ap.add_argument('--pkl', default='')
ap.add_argument('--h0', type=int, default=None)
A = ap.parse_args()
os.makedirs(A.out, exist_ok=True)
t0 = time.time()
pkl = A.pkl or os.path.join(A.out, 'z0_%d.pkl' % A.p)
if not A.pkl:
    r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'prior', 'z0_build.py'), str(A.p), pkl],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-2000:])
        print('gen_z0: z0_build.py failed (exit %d)' % r.returncode)
        sys.exit(2)
    print('gen_z0: built %s (%.1fs)' % (pkl, time.time() - t0), flush=True)
import z0lib
from qslib import msolve

C = z0lib.load(pkl, verbose=False)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
assert p == A.p
G = dict(zip(names, ctx.gens()))
hh, ss = G['hh'], G['ss']
F, kap, e33 = FUN[:4], FUN[4], FUN[5]
rnd = random.Random(97)
a_, b_, c_ = [rnd.randrange(1, p) for _ in range(3)]
GU = [hh * ss, kap]
if A.h0 is not None:                       # an h-line h = h0 (calibration): hh := h0 everywhere, guard s kappa_6
    sub = list(ctx.gens())
    sub[names.index('hh')] = ctx.from_dict({(0,) * len(names): A.h0 % p})
    core, F, kap, e33 = [f.compose(*sub) for f in core], [f.compose(*sub) for f in F], kap.compose(*sub), e33.compose(*sub)
    GU = [ss, kap]
T = {'L': core + [a_ * hh + b_ * ss - c_], 'V': core + [e33], 'Z0': core + F, 'VF': core + [e33] + F, 'A': core}
for i in range(4):
    T['F%d' % (i + 1)] = core + [F[i]]
    for j in range(i + 1, 4):
        T['F%dF%d' % (i + 1, j + 1)] = core + [F[i], F[j]]
KUM = {}
for item in filter(None, A.kummer.split(',')):
    v, k = item.split('=')
    KUM[v] = int(k)
if KUM:
    imgs = [g ** KUM.get(n, 1) for n, g in zip(names, ctx.gens())]
    kum = lambda fs: [f.compose(*imgs) for f in fs]
else:
    kum = lambda fs: fs
want = {}
for ln in (open(A.hashes) if A.hashes else []):
    w = ln.split()
    if len(w) == 2 and not ln.startswith('#'):
        want[w[1]] = w[0]
bad = 0
for name in A.tests.split(','):
    polys, guards = kum(T[name]), kum(GU)
    vs = sorted({names[j] for f in polys + guards for j, d in enumerate(f.degrees()) if d}, key=names.index)
    base = 'z0_%d_%s%s%s.ms' % (p, name, '' if A.h0 is None else '_h%d' % A.h0, ('_' + A.ktag) if A.ktag else '')
    info = msolve.write_input(os.path.join(A.out, base), polys, p, variables=vs, guards=guards)
    h = hashlib.sha256(open(info.path, 'rb').read()).hexdigest()
    ok = '' if base not in want else (' hash OK' if want[base] == h else ' HASH MISMATCH (expected %s)' % want[base])
    bad += 'MISMATCH' in ok
    print('gen_z0: %s: %d equations in %d variables (%d guards), %d bytes, sha256 %s%s'
          % (base, len(polys), len(vs), len(guards), info.nbytes, h, ok), flush=True)
print('gen_z0: done (%.1fs)' % (time.time() - t0), flush=True)
sys.exit(2 if bad else 0)
