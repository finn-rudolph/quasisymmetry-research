Last updated 2026-11-26 19:43 by the prior-art check of M105 (Claude Opus 5.5)

# M105: guard weights by default: Kummer weighting in qslib, a two-weight line check, the rule (infrastructure)

You are lane M105 (Claude Opus, effort xhigh). Rules: `rules/COMMON.md`, `rules/LANE.md`. Cores 12-15
(`swarm/.state/M105.cores`), 3 GB per process, `SW_MEM_GB` up to 5 for one run at a time when `free -g` allows; at
most two heavy processes at once (the workstation is shared). Kind: **target lane** (library and measurement, like M90
and M91; proposed by the prior-art check, the user chooses). No time limit; the stop criterion is below. About one
agent-day is expected.

Read `PRIOR_ART.md` first. Its first test changed the question (Sec. 0, 5): do not redo it.

## Why

The user (26 Nov) wants cluster runs to be more efficient through the guard weights. Weighting the Rabinowitsch
variables (z -> z^g, Kummer substitution) made three planes 2-20x cheaper (K70, M104). The gain reaches only the runs
whose lane knows it. Lanes and the orchestrator weight inputs by hand with M104's lane scripts (`prof104.py
--rekummer`, `cal104.py`), read-only from M104's directory.

The prior-art check found:
- The median-unknown-weight rule of K70 fails in both directions on today's units: on M93's g0-edge line g = 1 was
  best; on X43's DRL units g = 4 was 2x better than the median's g = 1.
- g = 4 was within 1.7x of the best on all 19 objects where it ran; g = 1 was out of memory or 1.9-20x slower on ten.
- A g = 1 / g = 4 check on one generic line costs minutes and gave a clear sign wherever the line fit in 3 GB.

So the default is "g = 4, overruled by a line check", not "calibration optional".

## What is known (pointers)

- Soundness: a Kummer substitution keeps `[1]` (fact 7ec0b7a5). It also keeps membership, colon ideals and
  contractions of polynomials free of the substituted variables: K[z'] is free, hence flat, over K[z]
  (`PRIOR_ART.md` Sec. 2). Bases, leading ideals and points are the weighted ideal's; vdim is multiplied by prod w
  (K70, Controls). Never weight solve mode.
- The tools and their review: `swarm/M104/cal104.py`, `prof104.py` (fact f254848b, ACCEPTED as a tool). Their
  hazards: `swarm/M104/REVIEW.md` verdict 8 and `PRIOR_ART.md` Sec. 2:
  - two parameters only;
  - a false NON-UNIT alarm under `-l 2`;
  - CPU in whole seconds;
  - paths into lane directories.
- The data: `PRIOR_ART.md` Sec. 4-5 (all systems, both modes), K70, `swarm/X43/PRIOR_ART.md` Sec. 4.
- The F4 log parser `swarm/M88/cluster/f4prof.py`; the segment-marker patch `prior/segment_marker.patch`. The
  orchestrator applies the patch; your parser must read both the old and the new log form.

## What is wanted (deliverables)

1. **Weighted inputs in qslib.** A small module (e.g. `qslib/weights.py`) or functions in `qslib/msolve.py`; you
   decide. `import qslib.msolve` stays standard-library only. It needs:
   - `read_weights(parsed)`: each variable's weight, the gcd of its exponents.
   - `guard_variables(parsed)`: the Rabinowitsch shape. A variable that occurs in exactly one row, always with the
     same exponent d, in a row z^d G - c with c != 0 and no other z-free term. See `prior/wmed105.py`.
   - The median unknown weight; `lambda_star(parsed, params, guards)` as in cal104.
   - `kummer(polys, {var: k})` and a file-level `reweight(src, dst, weights)` returning a WrittenInput (lint,
     sha256). It must be byte-identical to `prof104.py --rekummer` on the same input and weights.
   - `restrict_to_line(parsed, params, a, b)` for any number of parameters, (P_i) = (a_i + b_i t), with random
     generic lines by seed. It refuses a line on which a row becomes a non-zero constant.
   - `format_input` / `write_input(..., guard_weight=1)`: guard rows written as g z^w - 1. At the default the output
     is byte-identical to today's.
   - CLI: `python -m qslib.msolve weights IN --par ...` (weights, guards, median, lambda*) and `python -m
     qslib.msolve reweight IN OUT --w v=k,...` (also `--guards k` for the detected guards), printing both sha256.
2. **The F4 profile in qslib**: `f4_profile(log)` from `f4prof.py`. It needs:
   - totals per segment, so that a fresh-start segment is not added to the one before;
   - markers anywhere in a line;
   - the largest matrix.
   Test it on synthetic logs in both driver forms (see `prior/marker_test.sh`).
3. **The line check (calibrator)**: `cal104.py` promoted, e.g. `python -m qslib.calibrate`.
   - Default: two weights, g = 1 and g = 4, at the input's own unknown weights. Run them on one random generic line
     (two with `--lines 2`) in the run's own mode: `-g 1` or `-g 2`, `-l`, `-m`, threads. `--grid` gives cal104's
     full grid: scales 1 and ceil(lambda*), g = 1, 2, 4, 8, doubled while the heaviest wins.
   - Per run: answer, wall, CPU, peak GB, closing degree, zero reductions, rounds, the largest matrix. Keep cal104's
     slack: a stopped variant is unfinished, never ranked. Warn about a non-unit answer only under `-l 44`.
   - A verdict line by the rule of item 5: weighted, plain, both as twins, or undecided (the line did not finish).
     `--write` writes the full input at the chosen weight(s), with sha256 and lint.
   - `--print-cluster`: the `shell_job.sbatch` command that runs the same check on the cluster, for lines above the
     workstation's limits.
   - No paths into lane directories and no printing in library functions (the CLI prints). The output directory is
     given or temporary.
4. **Tests and docs.**
   - Weights: tests against an independent substitution (python-flint or sympy on small inputs). A restriction
     agrees with evaluating the plane at points of the line.
   - Fault injection: a wrong weight, a dropped term, a line through a guard locus.
   - Guard detection on the shapes of M104's and X43's inputs (synthetic copies).
   - Live tests on tiny systems: `[1]` unchanged under g = 4; vdim multiplied by prod w at two primes; membership
     of a guard-free polynomial unchanged (`qslib.singular`).
   - The calibrator: its slack, pick and verdict logic against a stub msolve.
   - README: a section "Weighted inputs (Kummer substitution)". It holds the invariance table, usage, and the cluster
     pattern: a gen step reweights and prints both hashes, and `msolve_ckpt.sbatch` or `gen_solve.sh` takes the
     weighted file. Update the test table and the run times.
   - The full suite passes: `MALLOC_ARENA_MAX=2 swarm/sw run M105 -m pytest -q qslib/tests`.
5. **The rule, drafted in `result.md`** (the orchestrator and the user decide; do not edit `rules/`). Start from the
   check's draft and change it as your data say:
   > *rules/CLUSTER.md, Submitting:* **Weights of plane-sized and multi-parameter msolve runs** (K70). A request
   > for an msolve run with two or more symbolic parameters, or one expected above 32 GB, names its weights: the
   > unknowns' vector and scale, and the guard weight g (each Rabinowitsch variable z -> z^g; `python -m
   > qslib.msolve reweight`). The default is g = 4. Before a run requested at 128G or more, the line check
   > (`python -m qslib.calibrate`: g = 1 against g = 4 on one generic line in the run's own mode; minutes; on the
   > cluster when the line exceeds the workstation) decides:
   > - g = 1 when it is faster by more than 1.2x, with the g = 4 form as a twin when the run is likely
   >   memory-bound;
   > - both forms when the line does not finish;
   > - g = 4 alone otherwise.
   > Keep the previous weighting as a twin only when the run decides a statement and the per-user memory allows.
   > Never weight solve mode; read bases, leading ideals and vdim of a weighted run as the weighted ideal's
   > (`qslib/README.md`, Weighted inputs).
   >
   > *rules/LANE.md, Cluster requests, item 1:* for an msolve run with two or more parameters, state the weights
   > and the line check's table, or why it was skipped.
6. **Measurements** (calibration only; no fact changes):
   - The line check with the new tool on the units of today's jobs not yet checked:
     - M93's gate units edge s0 k = 8, chart nr2 k = 3 and vertex ni3 k = 8. The two chart units have three
       parameters (t, u, v): restrict them to a line. Write the inputs with `swarm/M93/prior/unit3.py` or
       `unitedge.py --write-only 1` from `swarm/M88/scratch/gen3/core3_65521.pkl` and check the sha256 against
       `swarm/M93/prior/runs/cluster_gate_inputs.txt`.
     - X43's Z2P, vtP, nr2wt and nr3wt. Their lines exceed 3 GB, and Z2 and a2vwt did not finish here either. Make
       one cluster request (below).
   - Q2PLANE: read Q2L's answer (30628081, M104's request). If a weighted variant closes the generic line, write
     the weighted Q2PLANE input with the new tool (its sha256 equal to `cal104.py --write`'s) and its request.
   - A table in `result.md` of the plane outcomes that arrive while you work, against their line's sign. Do not
     wait for them beyond the other deliverables:
     - M93's g0 edge, plain 30636367 against the g = 4 twin 30641769. It is the first plane whose line says g = 1;
       its largest matrix was 2.8x smaller at g = 4.
     - X43's PLANEBOUND g = 4 jobs.
   - The price table of `PRIOR_ART.md` Sec. 7, updated.

**Not wanted:**
- Edits to drivers (`qslib/cluster/`, `swarm/ORCH/cluster/`, `swarm/M84/cluster/`). Reweighting happens in the
  generator step; the segment-marker patch is the orchestrator's.
- A predictor of g (R11 U41).
- Plane A/B runs beyond item 6's line checks. The orchestrator decides I94 or further twins.

**Stop** when:
- items 1-5 are done and the full qslib suite passes;
- item 6's checks of M93's units are done;
- the X43 request has been made. Pause for its answer (`rules/LANE.md`, Cluster requests 4), or finish without it
  and list it as pending.

## What we learn

- **If it works:** any input becomes a weighted form in one command, with a line check in minutes before a run of
  128G or more. Requests name their weights. Twins are sent only where the check is negative or impossible, which
  saves the per-user memory that twins cost today (X43's request was 8 TB with them).
- **If the check proves unreliable** (planes arriving against their line's sign, e.g. M93's twin winning where the
  line said g = 1), the rule becomes "send both forms for runs of 128G or more". The library still gains a tested
  reweighting, the line restriction, the profile parser and the invariance table, which stops lanes from reading a
  weighted basis or vdim as the plain one.

## Standards

- qslib's rules (`qslib/README.md`, Policy and "Adding to the library"):
  - a docstring for every public function, saying its inputs, outputs, evidence level and what it does not check;
  - a test against independent code;
  - backward compatibility for every existing public API.
- Every run through `swarm/sw run M105`; lint every input. Every `[1]` here is calibration (a CLAIM mod p in another
  formulation). A run stopped at a local limit is unfinished, never a ranking. Costs are single runs; name the
  threads and the machine.

## Special rules for this lane

- You may write in `qslib/` (new modules, tests, data under 100 KB, README) besides `swarm/M105/`. `swarm/sw sync`
  commits only `swarm/M105/`: leave the `qslib/` changes uncommitted. The referee reviews the diff, and the
  orchestrator commits.
- Do not edit `rules/`, `knowledge/`, `rounds/`, the drivers, or other lanes' directories. M104's scripts stay as
  they are: fact f254848b and M104's review cite them.

## Cluster requests (write them into `cluster/README.md`, then `swarm/sw ask`)

- **CALX43**: the line check (g = 1, 4; exact `-g 2 -l 2`, no pair cap) on one random line of each of X43's Z2,
  Z2P, vtP, nr2wt, nr3wt and a2vwt.
  - Inputs: regenerate them in the job with X43's own code, read-only. `swarm/X43/cluster/job.py` builds `plane.ms`
    with `swarm/M72/prior/chart72.py` and the unit with `inputs.make`. Check each sha256 against
    `swarm/X43/cluster/hashes.txt`.
  - Resources: 16 cores, 128G, 6 h, `mit_preemptable`, through `shell_job.sbatch`.
  - Answer: per unit, the sign. It decides whether the held g = 1 companions of the 380G units are ever worth
    submitting.

## Required reading

`PRIOR_ART.md` (all) and its Sec. 9.

## Overlaps (running now; do not edit their files)

- Lane X43 (Astra, cores 8-11) and its PLANEBOUND jobs: read its inputs and scripts only.
- M93's gate jobs (the orchestrator's).
- Q2PLANE and Q2L; the I95 confirmation check (cores 4-7).

Do not cancel or resubmit jobs. Requests go through `swarm/sw ask`.
