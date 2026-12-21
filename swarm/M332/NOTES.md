STATUS 14:41 | now: waiting for M332/axioms job 33961583 (submitted 14:08 at 37eaa6b, limit 30 min) | since last: INBOX read (ORCH 14:08 submission, 14:12 clock note: fixed since 13:56) | next: rerun result into result.md, finish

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
