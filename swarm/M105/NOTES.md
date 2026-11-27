Last updated 2026-11-26 20:27 by lane M105 (Claude Opus 5.5)

# M105 notes

**Status:** started 20:2x. Reading done (rules, MISSION, PRIOR_ART, prior/, cal104/prof104/f4prof, qslib.msolve,
K70/K60/K82/K90, M104 REVIEW 8). Next: qslib/weights.py (deliverable 1).

## Plan
1. `qslib/weights.py` (stdlib only): read_weights, guard_variables, median_unknown_weight, lambda_star, kummer,
   reweight, restrict (any number of parameters), random_line; `format_input/write_input(guard_weight=1)` in
   `qslib/msolve.py`; CLI `python -m qslib.msolve weights|reweight|profile`.
2. `f4_profile(log)` in `qslib/msolve.py` (segments, markers anywhere, largest matrix).
3. `qslib/calibrate.py` (`python -m qslib.calibrate`): g = 1 vs g = 4 on a generic line in the run's mode; verdict;
   `--grid`, `--write`, `--print-cluster`; CPU from rusage of the child (not whole seconds).
4. Tests (`qslib/tests/test_weights.py`, `test_calibrate.py`), README section.
5. Rule drafts in result.md.
6. Line checks: M93 s0 k8, nr2 k3, ni3 k8 (local, inputs from M88's core3_65521.pkl, sha256 vs
   swarm/M93/prior/runs/cluster_gate_inputs.txt); CALX43 cluster request; Q2L's answer.

## Facts gathered at the start (JOBS.md, 20:25)
- M93 gate: nr2 k3 (plain) COMPLETED in 74 s on 16 threads (30631646). g0 k3: plain 128G OOM, plain 380G 30636367
  running, zg4 twin 128G OOM at 52 min (30641769). s0 k8 and ni3 k8: plain 128G OOM -> plain 380G (30644422,
  30644425) and zg4 twins at 192G (30644430, 30644431).
- X43: a2vwt cancelled (retired by X43), Bs g4 OOM at 128G -> 380G (30646653), utP g4 OOM at 128G -> 380G (30648316),
  Z2 g4 COMPLETED 451 s / 43.5 GB, utT g4 31 s, vtT g4 done.
