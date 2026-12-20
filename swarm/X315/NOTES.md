STATUS 09:59 | now: X315/weights requested for last 1715 s module | since last: 2df7ddd passed 17 axiom checks, 20 loses all 9 late imports, 8ba1846 types wC | next: analyze weights and finish
X315, base 9efd254 on the dedicated worktree branch. No GAP. Preserve all
frozen files. Deadlines use workstation time, 13:55 on resumption, cores 12-13 (shared) and 4 GB.
Read [BRIEF](BRIEF.md), rules/lean/PROOF_LANE.md, rules/COMMON.md,
rules/LANE.md (cluster), both Lean guides and carry AGENTS.md to every handoff.
ORCH follows its working memory on restart. No local clean build.
Use one thread under the shared pressure-slot-audit.lock for small Lean jobs.

## Work completed locally

* [Pilot](pilot.txt) on the first 89 terms of the real vW40 row with a
  minimal Profile and Mathlib imports. Typeclass counter 8.67 s → 0.265
  s with exponent types → 0.080 s with coefficient types too. rfl checked
  the two prefixes. The full 714 terms with both annotations cost 0.59 s
  of inference. Only the cluster can measure the real module.
* ca8c9d5 split. Only two TransverseLargeTiltRows files outside the
  derivations use Qd or diff_Q, and both are 13-only. This allowed moving
  all four equations together into InvEquations. InvConditions has Correct
  and its two fixed lemmas. The four 13 callers import InvCorrect privately.
  By [imports](audit.txt), 20 loses all nine late modules through Low and
  Mid. Its closure goes from 1224 to 1217. 13 keeps its entire old closure
  and gains two early modules. 44 goes from 3991 to 3993. Affected targets
  include TransverseEndFastGlobal and QS.Tests.OneCircleWitness. No 21,
  23 or 25 edits.
* 2df7ddd adds natural exponent types and full typed scalar coefficients
  in generated rows, pole tests and local ends. [terms.txt](terms.txt)
  checks the earlier split and that all 34 updated data files match after
  erasing the numeric ascriptions. The complete RawTangent has the exact
  same hash as bench's typed candidate. Mid types one extra final constant
  1. Baseline generator --check took 36.57 s. Full candidate --check passed
  all 116 outputs in 36.15 s (34.72 user, 1.34 system, 198432 KiB).
  Reproduce with `swarm/sw run X315 lean-pressure/gen/transverse.py --check`,
  `swarm/sw run X315 swarm/X315/terms.py` and
  `swarm/sw run X315 swarm/X315/audit.py`. After regeneration with --out,
  update the hashes via `swarm/sw run X315 swarm/X315/register.py`.
* The index in .git/worktrees/X315 is read-only under the sandbox.
  sw sync and sw ask cannot commit, even though sw ask writes the REQ.
  Approval for running sync outside the sandbox failed. Use the already
  approved git add and git commit with sandbox_permissions=require_escalated,
  named paths and the Codex coauthor trailer. Then run swarm/sw sync X315
  as required and check git status. ORCH has taken the bench request from
  this worktree.

## RESUME HERE

Paused at 05:18 on 20 Dec under rules/LANE.md (Cluster 3). The
orchestrator owns the three cluster submissions. No local processes
are running. ORCH reports bench 33812014 still queued at 05:18, build
33815017 and families 33815018 just submitted. No cluster output yet.
No result.md until the checks return. The prepared sources are on X315.
The main JOBS log contains the merged requests and submissions. Preserve
it when merging the lane, whose worktree JOBS log contains requests only.

See [requests](cluster/README.md) for all commands and output paths, and
[INBOX](INBOX.md) for job updates. 35e1c2e bench (33812014), 6df2518 build,
9a0ed4f families, both last requests use the same pinned tar of 2df7ddd.
Local driver rehearsals passed, including a real X235 export of 47 names
and a real axiom report on Nat.add_comm. The first --no-build rehearsal
named the whole library, so saw stale modules without building them. The
corrected command uses +QS:leanArts.

* Run `swarm/sw run X315 swarm/X315/results.py PATH_TO_RESULTS_DIR` on
  bench, and append `--families` for the six other pairs. Record the two
  text reports. Compare CPU, elapsed, import profile, raw counters and
  process peaks separately. Do not mix family figures with stage totals.
* Check the before and after constant logs for 20, and all 17 axiom reports.
  For errors, diagnose and repair in this worktree and request reuse of
  the private build with Lake checking freshness. Never write the donor.
  For successes check if another dependency split is worthwhile. The four
  normal solves use W values independently. N31→L22, N22→L13 and N13→L04.
  R43 also needs N04,N13,W04. Keep calculations together unless the new
  measurements justify the extra modules.
* Until the jobs finish there is no verdict on the candidate. At the end
  report the proof status for 13, 20 and downstream roots and any gaps in
  result.md. Only ORCH performs the integrated check.

## 09:48 resumed

Read the 09:50 inbox entry. All jobs finished. [bench](bench.txt) and
[families](families.txt) validate every paired source hash and complete
measurement. Use SW_CORES=12-13 SW_MEM_GB=4 for sw run here. All eight
paired whole modules got faster, including the six additional family
targets. EndSliceFour had a small peak increase. Only EndForceN in the
cached Lake check still took over 15 minutes. Check the raw traversal
files, validate the build results, examine that remaining cost and
write result.md. Keep the raw exports and build logs out of git.

## 09:59 weight follow-up

* [Measurements](measurements.md) analyzes all three returned jobs. The
  2df7ddd candidate passes. All 443 possible rebuilds covered, 422 actual
  Built lines. Axioms standard throughout the tested roots. Both
  compiled walks reach identical dependency records and no declarations
  in either the nine late or the two early modules. Only EndForceN took
  over 15 minutes (1715 s in Lake). Its long proof of a weight upper
  bound still has untyped arithmetic on real coefficients. EndForceElimination
  shows 671 s residual inference on several such bounds. The row split
  is done. Leave RawNormal together with the new measured time of 553 s.
* [Weight pilot](weight_pilot.txt). On 156 terms, 48 s inference drops
  to 0.202 s. Full 1248-term typed proof expression took 1.47 s inference.
  Simplified structures and imports. The untyped 312-term sample reached
  the default recursion limit, so no ratio for that size.
* 8ba1846 adds ascriptions on 3820 real coefficients and 3515 natural
  exponents inside wC proof terms. Six already edited EndForce modules.
  No dependency change, see [terms](terms.txt) vs [first](terms_first.txt).
  The cluster request [weights](cluster/README.md#weights) verifies the
  actual Lake build and 23 axiom reports and makes six matched comparisons
  against 2df7ddd in one job. All scripts passed their small rehearsal,
  including the real Nat.add_comm axiom report. The 2df7ddd project is
  read only. Only keep the extension with a successful build and gains.
