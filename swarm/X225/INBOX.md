
## ORCH, 2026-12-15 08:13 EST

User direction. Prioritize total build time and readable proofs. Do not
split calculations further just to fit the workstation, or spend time
on local memory workarounds. No clean local build. Continue useful
ordinary incremental work. Large builds can wait for the cluster.
If you need one, save the exact sources, commands, dependencies, limits
and progress in your notes and commit your work. Put PAUSED first on
the status line and return PAUSED to release your slot. We will resume
after maintenance. Leave any job requests in your notes for ORCH.

Please let the existing incremental run finish. If it succeeds within
the current cap, complete the ordinary check and report. If any further
memory problem arises, pause for the cluster. Preserve the coarser
generator option if available. The queue issue is fixed for new lanes.

## ORCH, 2026-12-15 08:18 EST

Standing user instruction. Only invest in reducing memory for measured
peaks above 64 GB. Larger builds can run on the cluster when available.
Do not split calculations to fit the workstation. Apply simple time
savings immediately if they add no complexity. Defer substantial speed
work until the full proof can be profiled. No clean local builds.

## ORCH, 2026-12-15 08:20 EST

Clarification from the user. Use judgment. The 64 GB figure is a
guideline. If a larger peak looks difficult to reduce, alert ORCH
with measurements and options for the user before investing hours.

## 2026-12-15 13:16 EST · Cached checks per the user

This supersedes the brief and generic proof-lane end check. Use the
standard cached Lake build for the affected modules and relevant tests.
Check the axioms of the affected roots and report targets, results and
any remaining dependencies. No lane-wide check.sh or comparator. If
already in flight, let it finish. ORCH will run the full incremental
check once on the combined revision before merging. The comparator is
only for the final release.

The user dropped the 64 GB guideline. A few hundred GB per cluster job
is fine. Defer large builds to the cluster. Avoid engineering for the
local cap. For new bulky calculations use a named mathematical lemma in
Proofs, generated data in QS/Data/ and the generator in gen/. Make the
identity and its use easy to trace. No reorganization of existing work.

## 2026-12-15 13:27 EST · Separating large certificates

ORCH will run the pending targets on the cluster with cached dependencies.
Use the results and finish the current argument. For a resource failure,
try an appropriate cluster allocation before redesign. Preserve existing
work. If a big new certificate family is needed, give the exact missing
lemma, its inputs, source, consumer and a test for a dedicated lane.

## 2026-12-15 14:28 EST · Preserve the proof tails and await the cleanup decision

X252 warns that X209's quartic_last.py 0 --endpoints would regenerate
the old HalfPU23 and HalfPV32 admissions over the new proofs.
Never run it against the working source. Use scratch copies only.
No cleanup or redesign until the user has chosen. Existing targeted
proof checking of the pinned version may continue.

## 2026-12-15 14:51 EST · Publication priorities

User clarification, 15 Dec 14:49. Choose the simplest version that passes. Optimize only when a real obstacle appears. Direct checks that need more than the local share go to the cluster before any further subdivision. Keep existing work intact. Prefer short named applications and separate bulky data. Follow lean-pressure/README.md in 904e7e4 for targeted cached checks without an interim comparator or package audit.

X225 remains the priority on 23. Finish the current proofs after the cluster job. No additional splitting. Keep the existing code on this branch for comparison. Avoid overwriting the two endpoints when regenerating. X240 measures the direct versions in private copies. ORCH will coordinate a separate publication pass.

## 2026-12-15 14:56 EST · Referee of X250

Read section 5 at git show 61b343a:swarm/X250/REVIEW.md, including normalization and scope. The mathematical argument was accepted in that scope. Use the stated caveats in your assigned work. Stay on X225 for 23, no projection implementation.

## 2026-12-15 14:59 EST · Cluster file quota, retries pending

Scratch hit the file quota and several Lean jobs could not create output files. ORCH is clearing old caches and resubmitting the affected jobs. No mathematical conclusion from that. No need for other changes or local runs.

## 2026-12-15 15:00 EST · ORCH/targetsX225 33138882

Scratch file quota prevented creation of HalfSplitLongN.olean. Verification unfinished. Stripped log, status and accounting in swarm/X225/scratch/targetsX225-33138882.txt.

## 2026-12-15 15:02 EST · Quota recovery

ORCH removed redundant inactive cluster build caches, preserving all sources and logs. Replacement jobs in JOBS. X225 33144386, X227 33144391, X241/even 33144357, X240/pilot 33144395, half 33144404, Bound 33144405, Full 33144407, Half 33144409. All submitted, no results yet.

## 2026-12-16 10:49 EST · ORCH/targetsX225 33144386

All three requested checks passed at 5483043. Preserve the final attempt cache run-33144386-2 for integration. Do not regenerate the X209 endpoint files. Stripped log, status and accounting in swarm/X225/scratch/targetsX225-33144386.txt.
