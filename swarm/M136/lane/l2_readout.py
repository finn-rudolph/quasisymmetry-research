"""M136: exact read-out of L2's non-unit answer (the brief's W_n system on M132's 2-plane, seed 7, target
T = sum ci KC_i), at one prime.

L2's non-Killing set Z: by S1R2 ([1], target KC1, the same plane and equations) KC1 = 0 on Z. On KC1 = 0,
W_n = +-E1 * mu_n (lane/degenerate.py) and mu_n = det of the coefficient parts of rows 0, n; mu_2 = KC2 * unit there.
So Z = V(N_2, N_4, N_6, KC1, E1) minus {T gam bet = 0}, plus points with KC1 = KC2 = 0 (where all mu_n can vanish).
Here, on the plane cut by KC1 = 0 (t2 solved; unknowns gam, bet, rho, t1), exact linear algebra (-l 2):
 (A)  {N_2, N_4, N_6, E1}, target T: the spurious set, its number of points (vdim of the leading ideal);
 (A2) (A) + KC2, target T: are there points with KC2 = 0 as well?
 (B)  (A) + D_3..D_7 of stratum 2, target KC2: is any of them a point of V5 (stratum 2)?
Usage: l2_readout.py TOPDUMP OUTDIR  (TOPDUMP of build_l5.py --top --dump at the prime)"""
import pickle, random, subprocess, sys, tempfile
from pathlib import Path
from flint import nmod_mpoly_ctx
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from qslib import msolve
top, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
eqf = out / ('eq_S2_%s' % Path(top).name)
subprocess.run([sys.executable, '-B', str(HERE / 'stratum.py'), top, '2', str(out), '--kinds', 'kill',
                '--dumpeqs', str(eqf)], check=True, stdout=subprocess.DEVNULL)
eq = pickle.load(open(eqf, 'rb')); dd = pickle.load(open(top, 'rb'))
names = eq['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
EQ = {lb: ctx.from_dict(f) for lb, f in zip(eq['labels'], eq['eqs'])}
KC = [ctx.from_dict(f) for f in dd['KC']]
# L2's plane: build_l5.py --d 2 --seed 7 (rng order: a, bs, ci)
rng = random.Random(7)
a = [rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(5)]
bs = [[rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(5)] for _ in range(2)]
ci = [rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(4)]
V = ('gam', 'bet', 'rho', 't1')
c2 = nmod_mpoly_ctx.get(V, modulus=p)
gam, bet, rho, t1 = c2.gens()
inv = pow(bs[1][0] % p, -1, p)
t2 = (4 * bet * gam - gam * gam - a[0] - t1 * bs[0][0]) * inv      # from hF = a0 + t1 b1 + t2 b2 = 4 bet gam - gam^2
cons = [a[i] + t1 * bs[0][i] + t2 * bs[1][i] for i in range(5)]   # hF, hFF, omF, lFF, lGG
mp = {'gam': gam, 'bet': bet, 'rho': rho, 'hF': cons[0], 'hFF': cons[1], 'omF': cons[2], 'lFF': cons[3], 'lGG': cons[4]}
M = lambda f: f.compose(*[mp[n] for n in names], ctx=c2)
KCp = [M(f) for f in KC]
assert KCp[0].is_zero(), 'KC1 does not vanish on the cut plane'
T = sum((f * (c % p) for f, c in zip(KCp, ci)), c2.constant(0))
A = [M(EQ[l]) for l in ('N2', 'N4', 'N6', 'E1')]
B = A + [M(EQ['D%d' % n]) for n in range(3, 8)]
print('p = %d; plane a = %s; cut by KC1 = 0 (t2 solved); unknowns %s' % (p, a, V), flush=True)
for tag, polys, tgt in (('A', A, T), ('A2', A + [KCp[1]], T), ('B', B, KCp[1])):
    path = out / ('l2ro_%s_p%d.ms' % (tag, p))
    w = msolve.write_input(str(path), polys, p, V, guards=[gam * bet], target=tgt, guard_weight=4, target_weight=4,
                           keep_unused=True, aux_last=True)
    r = msolve.run_msolve(str(path), timeout=800, mode='g1', threads=4, linalg=2, max_rss_gb=2.6)
    ans = r.answer
    extra = ''
    if ans.ok and not ans.is_unit:
        extra = '; vdim (points with gam bet T != 0, with multiplicity) = %s' % ans.vdim()
    print('%s: %s%s' % (tag, r.summary(), extra), flush=True)
