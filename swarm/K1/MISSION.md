# K1: vacuum stage 10 on U, X13's saved Groebner models on a big-memory cluster node (MIT Engaging)

Cluster lane. You run on the MIT ORCD Engaging cluster with a clone of this repository (branch `swarm`), not on the
swarm's workstation. You do the one computation the workstation cannot: the exact F_p Groebner bases of X13's saved
stage-10 models, which crashed msolve there under a 6 GB memory cap. Work in `swarm/K1/` only.

## 1. What the computation decides (read before running anything)

Read, in this order: `swarm/ORCH/vacuum_U_background.md` (the question and what is known), `swarm/X13/result.md`,
`swarm/X13/NOTES.md`, `swarm/X13/reproduce.md`, `swarm/X13/theorem.md` (Lemmas 1-2: what the model's eliminations
preserve), `swarm/ORCH/referee_round3.md` section X13. Code: `swarm/X13/model.py` (builds the models),
`swarm/X13/solve.py` (exports and runs msolve / Singular), `swarm/X13/artifacts.py` (reads the compressed chunks).

The setting in two sentences. Vacuum quasisymmetric fields of class (b) are solutions of
Delta chi = 0, div u = 0, [u, grad chi] = 0, u . grad chi = 1; the open question is whether a solution whose low-order
jet is not Euclidean-symmetric exists at a point of U = {G != 0, dF ^ dG != 0} (F = |grad chi|^2,
G = grad chi . grad F). Jets of such solutions exist through stage 9; stage 10 adds 28 cubic conditions, overdetermined
by 5 by count, and nobody has decided it.

X13's model fixes the second jet in its normal form: B0 = e_z, u0 = (a, 0, 1), H13 = 1 and
(a, H11, H12, H23, s, t, w) = (1, 0, 0, 0, 1, 0, 0), so the base-point strain (s, t) = (1, 0) is non-zero (the jet is
not symmetric at low order, so X15's "tail" effect does not arise) and G0 = -2 != 0. Every higher coefficient is free;
the affine high levels are eliminated exactly, leaving polynomial equations over F_32003 in the free variables. The
rank-two condition is W = B0 . (grad F x grad G) != 0, a polynomial in the variables (field `ranktwo` of the model JSON).

| File (in `swarm/X13/runs/`) | Model | Size |
|---|---|---|
| `full2_p32003_L10.json` (+ `.equations_*.json.gz`, `.long_*.json.gz`) | stage 10, fixed second jet | 59 equations, 17 variables, degree <= 12 |
| same, exported with `--saturate` | plus `sat*W - 1` | 60 equations, 18 variables |
| `full2_rank_p32003.json` (+ `.eq_*.json.gz`, `.long_*`) | W-localised, exactly equivalent on W != 0 | 51 equations, 14 variables (incl. W^-1), degree <= 13 |

The decision for this second jet:
- **Unit ideal** (Groebner basis {1}) for the saturated / localised model: no stage-10 jet on U with this second jet
  exists over F_32003. Repeat at two more primes (the model must be rebuilt per prime, see Phase 2). That is a strong
  restricted exclusion (CLAIM, exact mod p at three primes); a characteristic-zero proof needs a certificate (X13's
  Bezout identity is the model) or a rational computation, if feasible.
- **Not the unit ideal**: record the dimension and degree (from the leading ideal) and find F_p points; then this is
  potentially the first non-symmetric stage-10 jet on U. Do not claim anything real from F_p points: export candidate
  points / the basis so the swarm can lift and certify them, and say so prominently in `result.md`.
- **Neither within the time limit**: record how far F4 got (degree, matrix sizes per round, peak memory). That is a
  result too: it tells the swarm whether this route is feasible at all.

It is a restricted case (one second jet). The full question ranges over the 7-parameter second jet (Phase 3).

## 2. Environment on Engaging

Create a conda environment in your own space (installing is allowed here; nowhere else in the swarm):

    module load miniforge
    conda create -n qs -c conda-forge python=3.12 msolve singular numpy sympy mpmath
    conda activate qs && pip install python-flint==0.9.0

The workstation used Python 3.12, python-flint 0.9.0 (its mpoly API is used by `model.py`; other versions may break
it), numpy 2.5, sympy 1.14, mpmath 1.3, msolve 0.11.0, Singular 4.4.1. If conda-forge has no `msolve`, build it from
source (github.com/algebraic-solving/msolve) against conda-forge's flint, gmp and mpfr. Print `msolve -h | head -3`
and the versions into `swarm/K1/NOTES.md`.

Do NOT use `swarm/sw run` here: it caps virtual memory at 6 GB (`ulimit -v`), pins workstation cores and uses
`.venv`. Run Python directly from the repository root (`python swarm/X13/...`), inside SLURM jobs. Note that X13's
`solve.py` also limits output files to 1.9 MB (RLIMIT_FSIZE) and pipes large inputs through a memory file; do not use
it for the big runs. Write `swarm/K1/export.py` that produces EXACTLY the msolve input `solve.py` would build (same
variable order: the model's variable list reversed, with `sat` first when saturating; the characteristic on line 2;
equations comma-separated) and writes it to scratch storage. Check: the exported saturated file must have 18 variables
and 60 equations and its first F4 rounds must match X13's log
`swarm/X13/runs/full2_p32003_L10_msolve_p32003_slice0_sat.txt`.

Big files (inputs, Groebner bases, logs) go to the cluster's scratch storage, never into git. Commit only small
summaries (each file < 2 MB) in `swarm/K1/`.

## 3. Runs

**Phase 0, checks (partition `mit_quicktest`, 15 min).**

    python swarm/X13/audit.py                                     # expect ALL CHECKS PASSED
    python swarm/X13/bezout.py swarm/X13/runs/point3_span_L9.json --verify-only   # X13's exact Q certificate

(These may write into `swarm/X13/runs/`; do not commit changes outside `swarm/K1/`, restore them with
`git restore swarm/X13`.) Then export the two big models and run each for 10 minutes with `-t 32` to see that the
degree / matrix-size progression matches X13's logs
(`full2_rank_p32003_msolve_p32003_slice0_pairs256_long.txt` reached degree 12, matrices 144355 x 858516, then died
with SIGSEGV after 506 s at 8 threads under the 6 GB cap: most likely a failed allocation, not a solver bug).

**Phase 1, the main runs (partition `mit_normal`, one whole big-memory node per run).**

    #SBATCH -p mit_normal
    #SBATCH -N 1
    #SBATCH -c 96
    #SBATCH --mem=1400G          # selects the 2x96-core AMD EPYC 9654 nodes with 1510 GB
    #SBATCH -t 12:00:00
    module load miniforge; conda activate qs
    /usr/bin/time -v msolve -f $SCR/full2_rank.ms -o $SCR/full2_rank.gb -g 2 -t 96 -v 2 > $SCR/full2_rank.log 2>&1

Run (1a) the localised 14-variable model and (1b) the saturated 18-variable model, as separate jobs (mit_normal's
base limit is 96 cores, so they may queue one after the other; or put the second on `mit_preemptable`, below). Keep the default exact linear algebra (`-l 2`): the probabilistic variants 42 / 44 may be used only to explore,
and their answers do not count. If the pair list explodes, a second attempt with `-m 1024` (pairs per matrix) is
worth one job. Watch the log (`-v 2` prints one line per F4 round) and record peak memory (`time -v`, or `sacct -j <id>
--format=MaxRSS,Elapsed`).

If 12 hours are not enough: `mit_preemptable` has nodes with 1502-2006 GB and a 48-hour limit, but jobs there can be
preempted, and msolve cannot checkpoint, so a preemption loses the run. Use it for a second attempt or for the second
model, with `--requeue` only if a restart from scratch is acceptable. GPU partitions are of no use: msolve and Singular
are CPU-only.

**Alternative inputs for the same question (M21, refereed).** `swarm/M21/core_export.md` describes exact
stage-10 models over the SAME fixed second jet as X13 (`x13`), in msolve format mod 32003 (also 65521), with the
rank-two guard W0 saturated: `swarm/M21/runs/core_x13_p32003_A63_sat.ms.xz` (63 variables, 75 equations, degree <= 4)
and the M33 variant (33 variables, 45 equations, degree <= 7). More variables than X13's 17 but much lower degree; F4
may behave very differently. If the X13 runs stall, run these (decompress to scratch; same msolve options); they must
give the same answer as X13's models.

**Phase 2, only if Phase 1 decides a model.** Rebuild the model at primes 32009 and 65521 (`python swarm/X13/model.py
--stage 10 --prime 32009 --span --tag K1_full2_p32009`; check `model.py` and `localize_model.py` for the exact
options X13 used, see `swarm/X13/NOTES.md` lines 100-160; these write into `swarm/X13/runs/` with your tag: copy the
results to scratch and do not commit them) and rerun. If the answer is not the unit ideal: dimension, degree, and F_p
points (add random linear forms to reach dimension zero; `msolve` then returns a parametrisation over F_p); write the
points or the parametrisation to scratch and their summary to `swarm/K1/`.

**Phase 3, only if Phases 1-2 finish well inside the allowance.** More second jets: a SLURM job array over random
rational second jets on U (a != 0, (s, t) != (0, 0), and off M18's complex quadric (a^2+2)^2 s^2 + 4(a^2+1) t^2 = 0;
`model.py --pars a,h,b,d,s,t,w`), one model per job, same pipeline. All unit ideals would say generic second jets do
not extend, but cannot exclude a special subvariety of second jets. For that, `model.py --free2` makes six of the
seven second-jet parameters variables (a stays fixed); freeing ONE parameter at a time (a line in second-jet space,
18-19 variables) and eliminating the others gives the second jets on that line that extend. Try it only if Phase 1
was fast.

**Phase 4, optional, after Phases 1-2: the MHS core of X24.** X24 (refereed, `swarm/ORCH/referee_round3.md` section
X24; read `swarm/X24/result.md`, `core_design.md`, `core_export.py`, `chart29_export.py`) reduced MHS stage 10 at a
generic rational second jet to 31 rational consistency conditions in the 29 parameters of a degree-2 chart of Z_5
(`swarm/X24/runs/chart29_generic.json`, `core_stage10_generic.json` and their compressed chunks), and stage 11 to 36
further equations affine in 26 tail variables (`core_stage11_generic.json`). Export with X24's scripts (copy them into
`swarm/K1/` and redirect outputs to scratch), clear denominators keeping the guards as saturation variables, and run
msolve over F_p as in Phase 1. Unit ideal = no MHS stage-10 (resp. 11) jet over this second jet on the guarded patch;
otherwise dimension and points. This model is larger than the vacuum one: try it only if Phase 1 finished.

## 4. Deliverables and rules

- `swarm/K1/NOTES.md` (status line at the top; setup, versions, every job: model, prime, command, node type, wall
  time, peak memory, last F4 degree, outcome), `swarm/K1/export.py`, the SLURM scripts, and `swarm/K1/result.md`:
  what was decided, at which primes, evidence level (exact mod p; never "proved" for a mod-p result), and what remains.
- Commit on a new branch `cluster-K1` with plain git, only paths under `swarm/K1/`. Do not edit other directories,
  `swarm/BULLETIN.md` or `reports/`. Do not push unless the user tells you to; the user brings the branch back (e.g. as
  a `git bundle`). Do not put personal data, cluster usernames or paths to home directories into committed files.
- A timeout, a crash or an incomplete basis is not a decision: say exactly what happened.
- If the outcome is a non-unit ideal with points, stop after Phase 2 and report: certifying a real jet is done by the
  swarm on the workstation.
