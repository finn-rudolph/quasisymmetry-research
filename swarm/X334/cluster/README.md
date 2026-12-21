# X334, merge 1

Use the full commit 689a8743376a78f081f03f18c34b4561718b5323 on X334 for both stages.
From the cluster checkout root stage the lane's driver and a git archive of
`lean-pressure` as `../in/ORCH-X334-build-$rev.sh` and `../in/ORCH-X334-$rev.tar`.
The driver verifies the archive revision, the 33884030 PASS in scratch and its
toolchain, then populates a single resumable project in pool at
`$HOME/orcd/pool/orch/out/X334/merge1/project/lean-pressure`. Keep that project
for B and the P5 proofs. Stages must have exclusive access. Copy back the
job output and X334-*.log and X334-*.tsv from the merge1 directory, including
errors and partial results. A rerun after preemption resumes through Lake's
cache. Standard exclusions including node2008. Use mit_preemptable.

## light

    bash "../in/ORCH-X334-build-$rev.sh" "$rev" A

32 cores, 192 GiB, 3 h. Stage A builds the cheap descendants (572 in the
static scan after the X332 splits). This includes 28 of 33 edited modules.
Five edits are downstream of major checks and require B. The script runs
`#print axioms` on the level reduction, regularity, disk inputs and harmonic
filters. Exit 0 means these build and the listed roots have no sorryAx.
A build error needs the compiler messages, a resource failure needs job
accounting. A runner or axiom-report failure after Lake succeeds does not
invalidate the compiled modules. A workstation smoke version uses
`bash swarm/X334/cluster/build.sh --small`.

## full

    bash "../in/ORCH-X334-build-$rev.sh" "$rev" B

After successful light. 32 cores, 1400 GiB, 12 h per the brief (M329 review,
simultaneous peaks around 1.2 TB). Full cached `lake build` then check
the old proofs of 23, 25, 26, 29 with `#print axioms`. Return the same logs.
The TSV samples Lean worker CPU time and VmHWM every 2 s once past 30 s,
so its last line per PID is a near-final measurement, not an exact peak.
Use Lake wall times from the build log. A failure from memory pressure
can be retried by staging MatchedLast separately. Keep the results for the
orchestrator's integrated audit.

## p5

After successful full 33934476. Use the same private build in pool, staging
the new Lean sources and the new driver (both at
7dff787ce2defb5cebe93d7c6238189f02330283 on X334) as for A.

    bash "../in/ORCH-X334-p5-$rev.sh" "$rev"

2 cores, 24 GiB, 45 min. Local smoke test
`bash swarm/X334/cluster/p5.sh --small` passed. Builds 25E, 25C, 26′ and
helpers, then reports axioms. Exit 0 requires no sorryAx on 25E, 25C and
26′'s assembly theorem. The 26′ proof itself depends on 26C (X328),
still open on this branch. Those two can show sorryAx. Compare the reports
again at integration. Return the log and X334-P5-*.log and keep the build
as a donor. If full needs a source fix, use a fresh archive with that fix
for this job too.

## joint

After successful p5 33934870, run the final joint axiom check requested in
the 11:50 inbox message. Archive lean-pressure at
`d6b57eb5d003c0c47903930ee04f36e08d6d8bf2` (X334 merged with swarm 4f6e39f).
Stage the archive and joint.sh from X334 as for p5.

    bash "../in/ORCH-X334-joint-$rev.sh" "$rev"

2 cores, 160 GiB, 2 h on mit_preemptable, one Lean thread. Exclusive
access to the same X334/merge1 project in pool. Read-only access to
ORCH/int-end/project in pool. The eight changed 26C modules are copied
from that donor after comparing sources. Lake checks freshness. The
reservation covers a possible cache miss on ThirdSpeedLowerJets (99.8 GB,
810 s in ORCH/int-end 33938807). On a cache hit expect only the new 26′
wrapper to build. The local smoke test `bash swarm/X334/cluster/joint.sh --small`
passed. Exit 0 checks 25E, 25F, 25C, 26C and 26′ for absence of sorryAx.
Return job output and X334-joint-*.log. If an earlier stage needs a fix,
combine it with d6b57eb and update this request. Leave the project for ORCH.
