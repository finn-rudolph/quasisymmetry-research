"""L2: sanity checks of tower.py, then staged solves N = 1..Nmax with Phi_{N+1} added.
usage: run_tower.py nf Nmax [eps] [c] [p2] [tag]
"""
import sys, json, time
import numpy as np
import jax, jax.numpy as jnp
from tower import Tower, fig8_guess, planar_guess, regroup, solve, report, zharm, sym_mask
import os
SYM = os.environ.get('L2_SYM', '0') == '1'
MU = float(os.environ.get('L2_MU', '1.0'))
MM = int(os.environ.get('L2_M', '2'))
MEQ = float(os.environ.get('L2_MEQ', '1'))   # residual th-modes = MEQ * nf

nf = int(sys.argv[1]); Nmax = int(sys.argv[2])
eps = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
c = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
p2 = float(sys.argv[5]) if len(sys.argv) > 5 else -0.5
tag = sys.argv[6] if len(sys.argv) > 6 else 'run'
BUD = json.loads(sys.argv[7]) if len(sys.argv) > 7 else {}
BUD = {int(k): v for k, v in BUD.items()}

# sanity 1: top harmonic of Phi_n vanishes identically (random X)
tw = Tower(4, 6, p2=p2)
rng = np.random.default_rng(0)
x = rng.normal(size=tw.nx) * 0.3
S = tw.series(jnp.array(x))
for n in ([] if SYM else range(2, 6)):
    ph = tw.phi(S, n)
    top = tw.proj(ph, 'all', [(n, 'c'), (n, 's')])
    low = tw.proj(ph, 'all', zharm(n, kmax=n - 2)) if n >= 2 else None
    print(f'sanity Phi_{n}: |top harmonic| = {float(jnp.linalg.norm(top)):.2e}, |lower| = {float(jnp.linalg.norm(low)):.2e}')

log = []
x = None
C_prev = None
N0 = 1
if os.environ.get('L2_START'):
    fn, Ns = os.environ['L2_START'].split(',')
    Ns = int(Ns); twp = Tower(Ns, nf, p2=p2)
    xp = np.load(fn); Cp, _ = twp.unpack(jnp.array(xp))
    C_prev = [np.asarray(c) for c in Cp]; lam_prev = np.asarray(xp[twp.offs[-1]:]); N0 = Ns + 1
for N in range(N0, Nmax + 1):
    jax.clear_caches()
    tw = Tower(N, nf, p2=p2, meq=int(round(MEQ * nf)))
    if C_prev is None:
        if os.environ.get('L2_FIG8'):
            C, info = fig8_guess(tw, h=eps, mu=MU)
        else:
            C, info = planar_guess(tw, eps=eps, c=c, mu=MU, m=MM)
        print('guess info', info)
        lams = np.zeros(tw.nlam)
    else:
        C = regroup(tw, C_prev)
        lams = np.concatenate([lam_prev, np.zeros(tw.nlam - len(lam_prev))])
    x0 = tw.pack(C, lams)
    n0, g0 = report(tw, jnp.array(x0))
    t0 = time.time()
    xs = x0; budget = int(BUD.get(N, 400)) if isinstance(BUD, dict) else 400
    used = 0
    while True:
        sol = solve(tw, xs, max_nfev=min(300, budget - used), mask=sym_mask(tw) if SYM else None)
        used += sol.nfev; xs = sol.x
        n1, g1 = report(tw, jnp.array(sol.x))
        print(f'   N={N} after {used} evals: |r| = {n1:.3e}, phi = {g1.get(f"phi{N+1}", 0):.2e}', flush=True)
        if n1 < 1e-13 or used >= budget or sol.status != 0:
            break
    Cn, lam = tw.unpack(jnp.array(sol.x))
    C_prev = [np.asarray(cn) for cn in Cn]
    lam_prev = np.asarray(sol.x[tw.offs[-1]:])
    big = {k: f'{v:.1e}' for k, v in g1.items() if v > 1e-10}
    print(f'N={N} nf={nf} nx={tw.nx} nres={sol.fun.size}: |r| {n0:.2e} -> {n1:.3e} '
          f'({sol.nfev} evals, {time.time()-t0:.0f}s, status {sol.status}); groups > 1e-10: {big}')
    # spectrum of the extra condition in th-modes
    log.append(dict(N=N, nf=nf, res0=n0, res=n1, groups=g1, nfev=sol.nfev, lam=lam_prev.tolist()))
    sys.stdout.flush()
    np.save(f'/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad/L2_{tag}_N{N}_nf{nf}.npy', sol.x)

json.dump(log, open(f'swarm/L2/run_tower_{tag}_nf{nf}.json', 'w'), indent=1)
