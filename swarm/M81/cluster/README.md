Last updated 2026-11-23 15:56 by M81 (Claude Opus 5.5)

# M81 cluster requests

## ARCS

What: the real arcs of E_T(R) through all 1127 certified real points of E_T over h = 1 (fact b86eef18; start file
`swarm/M81/starts.json`, made by `swarm/M81/make_starts.py` from the lane's certified run), followed in both
directions in M70's 11 x 11 kernel form (float64, numpy/scipy only; pseudo-arclength continuation, M79's evaluator
`swarm/M79/etfast.py` and corrector logic `swarm/M79/trk.py`), with CORE10's five informative stage-10 rows
(core[8], core[5], core[9], core[6], core[17]; `swarm/M81/c10f.py`, float64, checked against the lane's 400-bit
certified values) at every accepted point. Unlike the local run (which stops at the boundary of D_ell, as the brief
says), the cluster run does NOT stop at the D_ell boundary (M81_STOPDELL=0): it records the crossings and follows
each arc to its end (|X| > 1e8, g, s or h = 0, a step failure, MAXSTEPS, or a closed loop). Each start point is one
task; a start point already reached by another arc (h = 1 crossing within 1e-6) is skipped.

Why: the brief's item 2 (I56; route 2's real atlas): which of the five rows carries the exclusion along E_T(R), where
rows change sign, and how small the normalised five-row vector gets; the local run covers only the 434 points in
D_ell with at most 2000 steps per direction. The 693 points outside D_ell may lie on arcs that enter D_ell; those
parts of E_T(R) ∩ D_ell are not seen locally.

Commands (from the repository root of the cluster checkout; conda env `qs`):

    OUT=~/orcd/scratch/orch/out/M81/ARCS; mkdir -p $OUT
    sbatch -p mit_preemptable -c 64 --mem=64G -t 03:00:00 --requeue -J M81arcs -o $OUT/arcs.%j.log \
      swarm/ORCH/cluster/shell_job.sbatch M81 "bash swarm/M81/cluster/arcs_node.sh 62 20000 $OUT all 0"

(`arcs_node.sh WORKERS MAXSTEPS OUTROOT WHICH STOPDELL`: rebuilds M70's cores into `$OUT/tmp` (about 2 min, as M79's
ORBIT did), then `arcs.py` with 62 workers; a requeued job continues from its output file.)

Resources: 1 job x 64 cores, 64 GB (each worker holds the evaluator and CORE10, about 0.7 GB), 3 h, `mit_preemptable`.
Expected cost: about 15 ms per step, 1500-6000 steps per arc and direction: 1127 x 2 x 4000 x 15 ms = 38 core-h,
under 1 h on 62 workers (fewer with the skips).

Output to copy back (into `swarm/M81/scratch/cl/`): `$OUT/arcs_all_sd0.jsonl` (about 30 KB per start point, 30 MB in
all) and the log tail. Summary: `swarm/sw run M81 swarm/M81/summarize_arcs.py swarm/M81/scratch/cl/arcs_all_sd0.jsonl`.

Expected answers and meaning (all numerical, float64; the rows checked against 400-bit values to 0.01 in log10):
- Every half-arc keeps N = max_i |row_i| / f_abs_i above about 1e-12 away from g s = 0, h = 0 and |X| large: the
  exclusion is uniform along the sampled arcs; the minima sit at the guard loci (the local picture, extended).
- A point with N below about 1e-13 away from those loci: a candidate common zero of the five rows on E_T(R), i.e. a
  candidate failure of (i) if it lies in D_ell: refine at high precision locally (the lane's points.py pipeline).
- Arcs from outside D_ell that enter D_ell: new pieces of E_T(R) ∩ D_ell, with their rows.
- New real points over h = 1 (crossings not in M79's union): seeds for the next certification.
Priority: medium. Nothing in the lane waits on it.
