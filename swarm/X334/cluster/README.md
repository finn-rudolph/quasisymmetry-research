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
