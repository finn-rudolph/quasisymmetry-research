r"""M128 referee: is V_sigma (K = 12, either chart) zero-dimensional?  A cheap probe before the cluster runs.

Reads a `_main.ms` input (chart (1) or (2)) of M128 (N_2..N_12, guard X*B*Z*zg0^4 - 1), substitutes rho = a X + b B + c Z + d
with random a, b, c, d mod p (a random affine hyperplane), writes the input in (X, B, Z, zg0) and runs msolve -g 1
-l 44. Answer [1]: the hyperplane misses V_sigma, so (except with probability <= #points/p) V_sigma has no component
of positive dimension: a non-[1] rab answer could then not come from a curve. Any other outcome: no conclusion.
Usage: python swarm/M128/review/hyperplane_probe.py MAIN.ms OUTDIR [--seed S] [--timeout T] [--threads N]
"""
import argparse, os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from flint import nmod_mpoly_ctx
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('main'); ap.add_argument('out')
ap.add_argument('--seed', type=int, default=99)
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--threads', type=int, default=6)
a = ap.parse_args()
P = msolve.parse_input(open(a.main).read(), a.main)
assert P.report.summary() == 'OK', P.report.summary()
p = P.char
names = P.variables
assert names[:4] in (('X', 'B', 'Z', 'rho'), ('k', 'gam', 'bet', 'rho')) and names[4:] == ('zg0',), names
S = nmod_mpoly_ctx.get(names, modulus=p)
T = nmod_mpoly_ctx.get(names[:3] + ('zg0',), modulus=p)
X, B, Z, zg = T.gens()
rng = random.Random(a.seed)
c = [rng.randrange(1, p) for _ in range(4)]
rho = c[0] * X + c[1] * B + c[2] * Z + c[3]
polys = []
for d in P.polys:
    f = S.from_dict({e: v % p for e, v in d.items()})
    polys.append(f.compose(X, B, Z, rho, zg, ctx=T))
os.makedirs(a.out, exist_ok=True)
path = os.path.join(a.out, Path(a.main).stem + '_hyp%d.ms' % a.seed)
w = msolve.write_input(path, polys, p, names[:3] + ('zg0',), keep_unused=True)
print('wrote', path, 'sha256', w.sha256, 'lint', msolve.lint_file(path).summary(), 'hyperplane coefficients', c,
      flush=True)
run = msolve.run_msolve(path, timeout=a.timeout, mode='g1', threads=a.threads, linalg=44,
                        verbose=2, log_path=os.path.join(a.out, Path(path).stem + '.msolve.txt'))
print(run.summary())
ans = run.answer
if not ans.ok:
    print('NO ANSWER:', ans.reason); sys.exit(3)
print('ANSWER:', '[1]: V_sigma is zero-dimensional (w.h.p.)' if ans.is_unit else
      'not [1] (under -l 44 not sound): %d leading monomials' % len(ans.leading_monomials()))
