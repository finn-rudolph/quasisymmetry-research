STATUS 14:57 | now: waiting for M332/axioms job 33966991 (resubmitted 14:56, 1 h) | since last: 33961583 timed out on node1330 with no Lean output (file-system hang per ORCH 14:56) | next: rerun result into result.md, finish by 16:40

# M332 notes

Task: swarm/M332/BRIEF.md (cleanup of 26C, 23F, 23H, 19π). Local cache lacks the jets, shapes and 19π data,
so local checks are conditional (scratch modules that take checksN as hypotheses); the real build is a
cluster request (swarm/M332/cluster/README.md).

Tools: swarm/M332/tools/rdeps.py <Mod> (reverse import closure in lean-pressure/QS).

## State (12:20)

- Commits: add8982 (stage 1: 26C on p5Rows, seven pivots/solves, half shape, eval_unitPoint, ConicFifth
  imports), 1a2dc51 (stage 2: 19π cleanup, CALCULATIONS.md, register). Cluster request M332/build
  (swarm/M332/cluster/README.md) builds 1a2dc51 before/after on a copy of the int-end cache.
- The Jacobian cutoff (swarm/X328/cluster/jac.patch, applies cleanly; scratch copy of
  PressureInputShape checked: rep_bf, rep_row standard axioms) is held back and goes in as the LAST
  lean-pressure commit, after any fix the build requires. Rebuild list: swarm/M332/jac_rebuild.txt.
- Local checks: swarm/M332/tools/preflight.py third|half|full (conditional, checks3/checks4 open),
  local Lake build of the 27 affected 19π modules (scratch/M332local19.log), replay.sh (all generators
  byte for byte), tools/register_check.py, tools/cut.py imports (no cut module imported).
