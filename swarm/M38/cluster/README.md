# M38 cluster jobs: multistart search for real stage-10 jets with strain at generic points of U, and its calibration

Needs: Python 3.12 with numpy and scipy only (conda env `qs` of K1 is enough). Code: `swarm/M38/{gen,solve,vp,search,
cover,ana,ana2,rho,ana_zero,refine10}.py`, `swarm/M38/cluster/*`, and `swarm/M36/jetsys.py` (imported by path). No
Singular / msolve. Memory: 150 MB per worker; `cover.py` needs about 2 GB for 2.5e5 rows. One BLAS thread per worker
(set inside `search.py`). Run everything from the repository root. `--n` is the number of starts PER WORKER; `--tmax`
(seconds) stops the workers from starting new runs. Each start takes 5..40 s on one core (about 9 s on average).

Why: on the workstation (two physical cores) 902 starts in U gave no stage-10 zero, 483 converged minima of which 473
are distinct modulo the stabiliser Z2 x Z2 of the normal form (Good-Turing unseen basin mass 0.96: no coverage), and an
isolated planted zero was not found in 86 starts (expected: it has the basin of one local minimum). The known zero
FAMILIES are found at 5..12 % of the starts. An isolated zero in U needs 1e5..1e6 starts and a measured hit rate.

## 1. Search jobs (MS10a is running as 29456727; MS10u, MS10w queued; MS10b was cancelled and is replaced by CAL)

    # MS10a: main search; walls W0, G0, a <= 4, relative strain >= 0.1; two-phase starts (stage 9 first)
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 101 --proc 64 --pre 1 --beta 0.75 --gamma 0.25 \
        --sig 0.1 --amax 4 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $OUT/MS10a.npz > $OUT/MS10a.txt
    # MS10u: restricted to UMBILIC second jets (the only real degeneracy locus inside U, M21)
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 103 --proc 64 --umb 100 --beta 0.75 --gamma 0.25 \
        --sig 0.1 --amax 4 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $OUT/MS10u.npz > $OUT/MS10u.txt
    # MS10w: weaker walls / larger region
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 104 --proc 64 --pre 1 --beta 0.4 --gamma 0.15 \
        --sig 0.05 --amax 10 --alog 1.0 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $OUT/MS10w.npz > $OUT/MS10w.txt

What to report for each search job:

1. Zeros: `grep -c ' zero ' $OUT/MS10a.txt` (with `--verbose 1`) or, from the chunks,
   `python swarm/M38/ana.py $OUT/MS10a*_w*_*.npz --top 20`. Status `zero` = normalised residual < 1e-11 AND the unnormalised
   check max |q_n| / max |X_(n-1)| < 1e-8. A `zero` with W0, G0 != 0 is a CANDIDATE for a real stage-10 jet with strain at a
   point of U: keep its chunk; verify with `python swarm/M38/ana_zero.py chunk.npz` (all 1045 equations of M36's JetSys,
   parity, local dimension, rho_11) and `python swarm/M38/refine10.py chunk.npz INDEX --dps 40 --rtol 1e-12`.
2. COVERAGE (asked for by the referee): `python swarm/M38/cover.py $OUT/MS10a*_w*_*.npz --match swarm/M38/cluster/plants.json`
   prints n_converged, the number of distinct minima modulo Z2 x Z2, f1 (minima seen once), f2 (seen twice), the
   Good-Turing estimate f1/n of the basin mass of the minima not yet seen, Chao1, and for each of the 20 plants of
   Sec. 2 the number of runs that converged to its orbit. It scales (KD-tree on a projection, exact check, union-find):
   250 000 rows take 7 s and about 2 GB. If f1/n is small (say < 0.05), the minima of the walled objective are enumerated
   and "no zero" becomes a statement about all of them but a basin mass f1/n.
3. Not counted by the running MS10a (old code): starts dropped because their stage-9 phase failed (locally about 10..20 %).
   From this commit on every worker prints `worker w: starts tried T, dropped ..., rows R` at its end.

## 2. Calibration job CAL (replaces MS10b): hit rate of the MS10a multistart on PLANTED zeros

`plants.json` (committed here; made by `make_plants.py` from the local runs A3, A6): 20 converged interior local minima
p* of the MS10a objective (f = 9e-7 .. 4e-4, a = 0.5 .. 3.4, both signs of G0 and W0), pairwise in different
Z2 x Z2-orbits; plants 0..7 are in the structural chart (a < 1.5).

- **iso**: the constant vector F^(p*) is subtracted from the residual, so p* is an exact regular ISOLATED zero of a
  landscape that differs from MS10a's by 1e-6..4e-4 in the residual. Its basin is (about) the basin of that one local
  minimum, of ONE of its four images.
- **plane**: F^(p) - F^(pi(p)), pi = projection of the 5-jet parameters onto a random affine 3-plane through p*: a
  planted 3-dimensional zero set (the dimension of the jets of one solution germ, the base point moving); a synthetic
  landscape. Only plants 0..7 (no re-charting in this mode).
- **near**: sanity check: starts next to p*; every start must be a hit (locally 80 of 80, planes 16 of 16).

Commands (each line one job of at most 11 h on 64 cores; `PYTHON` defaults to `python`; `$OUT` = the job's out dir):

    bash swarm/M38/cluster/cal_job.sh $OUT near  0 19 64          # CALn: 1 minute; must print 20 x "rate 1.00e+00"
    bash swarm/M38/cluster/cal_job.sh $OUT iso   0  9 64 3400     # CALa: plants 0..9,   10 x 57 min = 9.7 h
    bash swarm/M38/cluster/cal_job.sh $OUT iso  10 19 64 3400     # CALb: plants 10..19, 9.7 h
    bash swarm/M38/cluster/cal_job.sh $OUT plane 0  3 64 2400     # CALp: 4 planted 3-planes, 2.8 h
    python swarm/M38/cluster/cal_report.py $OUT                   # table: starts, dropped, hits, rate, 95 % interval

(CALn can be run on the login node with `... near 0 19 4`. The three long jobs may share one `$OUT`. If only one long
job is wanted: `iso 0 19 64 1850` gives 20 plants in 10.5 h with half the starts per plant.)

Sizing (rule of three). At 9 s per start, 64 cores and 3400 s give n ~ 2.4e4 starts per plant. With 0 hits the 95 %
bound on the hit rate of that plant is 3/n = 1.2e-4; pooled over 20 plants (4.8e5 starts) it is 6e-6 for the mean
rate. The rate to be measured: the local coverage estimate is ~1e4 minima modulo Z2 x Z2 (Chao1, f2 = 10), i.e. ~4e4
image points, so a typical basin has mass ~2e-5 per start: ~0.6 expected hits per plant, ~12 pooled, which gives the
mean rate within about 30 %. The plants were found in a sample of 480 starts, so they are size-biased towards large
basins and the hits should be MORE than that. The planes were found locally at 1/155 (0.02..3.5 %): ~1e2 hits each.

What to report: the output of `cal_report.py`; for comparison the `--match` lines of `cover.py` on the MS10a chunks
(runs of MS10a that converged to the orbit of each plant: about 4 x the iso hit rate x n_converged expected, the factor
4 for the four images). Reading: the iso rate is the detection probability per start of an isolated regular zero
sitting where a local minimum of typical (rather: above-average) basin sits. With N starts of MS10a without a zero,
isolated zeros of that kind are excluded only if N x rate >> 3.

ORCH note (17 Nov 21:50): the preemptable partition requeued MS10a three times and CALp once; each restart repeated the
same starts and overwrote the same files. Since then `search.py` gives a requeued job (SLURM_RESTART_COUNT > 0) new
starts (seed + 1000003 x count) and chunk names with `_r<count>` (hence the glob `MS10a*_w*_*.npz`), and `cal_job.sh`
skips finished plants and appends to the log of an unfinished one (cal_report.py counts finished runs only).
