STATUS 15:26 | now: DONE | since last: both roots passed in 33302597, removed size assertion, six outputs reproduced | next: independent review and ORCH integration

Assigned complex_elimination and real_elimination in lean-pressure/QS/Proofs/ClockCurveExclusionElimination.lean. See BRIEF. Worktree X246. The branch is X246 per worktree setup. No frozen changes.

The direct check of the combined window bounds (ClockRationalProjectionWindowChecks, 67s local elapsed) exceeded my cgroup, exit 137, one OOM kill. No math gap. Please wait for a pinned request with the actual coefficients, the same computation and a final polynomial comparison. I plan new generated data modules ClockRationalProjection* and will supply register rows in this directory for ORCH. Other algebra continues independently.

Use polynomial windows y=1/X at one pole and y=X/H at the other. The quadratic orbit is the equal-root chart with S=g(1-2v), H=4m+1 and D shifted by 3g. Only Q coefficients 2,3 (plus 4 for real), C 2,3 and real M 2,3,4 in the scaled polynomials are needed. For complex after the divided difference of Q2 gives D, the Q1 mean combination factors as (2Rgt-g-t)(45RHgt-6Rgt+6R+g+t+8). Each branch only needs four more equations, promising small unit certificates. Git index is read-only inside sandbox so committing named files via approved Git before sync.

## Cluster request X246/windows

Please run at 48790e56afa00fb81272091209bc59f5d2949057 with cached pressure dependencies, 2 cores (one Lean thread), 128 GiB, 90 minutes. From lean-pressure/ use

    LEAN_NUM_THREADS=1 lake build QS.Lib.ClockRationalProjectionWindowChecks

Check `#print axioms QS.ClockCurve.Rational.Projection.windowQ`, likewise windowC and windowM. No other modules needed. Preserve cache if successful for both projection roots. This includes the same direct calculation as c728256 (memory cap exceeded on bounds check), with actual final comparisons to polynomial hints. I am continuing the applications locally in separate modules. No mathematical issue identified.

Register row for ORCH in REGISTER.md.

13:34. New Complex data register row ready. Local Nonreal target built. Theorems Projection.nonreal (conditional FirstChecks), Projection.Nonreal.excludes, Projection.End.project all show only the standard axioms. Both sides of the factorization above admit degree-ten certificates in R,H,gt, using C5 difference, corrected Q1 difference, Q2 mean and corrected C4 difference. Multipliers inferred by modular pivot choice, solved exactly over Q and verified in Lean. No division by R, no c12 or I4 pivot. Window cluster job submitted per INBOX. Will attach window checks to both roots after testing both conditional applications.

## Cluster request X246/roots

Please use b83f103926f85a10c10283251111225c26ecf6eb, cache from 33291942, 2 cores (one Lean thread), 80 GiB and 90 minutes. From lean-pressure/ use

    LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockCurveExclusionElimination

Check #print axioms on both QS.ClockCurve.Rational.complex_elimination and QS.ClockCurve.Rational.real_elimination. This includes the new QS.Data.ClockRationalProjectionWindowChecks, identical source code to the old Lib module. The old run 33291942 at 48790e5 took 15m16 with 35440596K MaxRSS, and all three windows passed with the standard axioms.

13:53. All six generated data/check modules under Data. REGISTER.md now has four additional draft rows for ORCH. Regeneration of all six files matches all digests. Both scalar obstruction checks including real w=0 and the main degree-29 certificate passed locally. No math gap. Full application source included, the last local check of the real chart normalization and application is still in the workstation queue. Please retain the build cache in case of any small elaboration fix. I will continue until the roots pass.

In the real chart use w=(n I₂/g+4v+8vm)/(4m). The pivot after eliminating δ=(1−2D)/g is v A+m B=0 with A=4v²−5v+w²−2w+2 and B=4vA−w². At w=0 use the degree-seven certificate with 4v²−5v+2=0 since v(4m+1) is a unit. Otherwise both A,B are units and seven minors yield the unit w⁶(v−1)⁶v⁴B². No split on the X152 pivot 4vm+v−m.

13:58. Local lake build QS.Lib.ClockRationalProjectionReal and QS.Lib.ClockRationalProjectionNonreal at b83f103 sources completed successfully (including both scalar checks). The final assembly in scratch/X246conditional.lean with windowQ, windowC and windowM as explicit premises also passed. All four scalar and projection lemmas Quad.excludes, Nonreal.excludes, real, nonreal have standard axioms only, as do both conditional roots. The original unconditional roots now await job 33295924. No further source changes planned.

## Completion at 15:26

Read INBOX and the pressure guide at 6ce09a5. The user removed the project file-size limit. Commit 6cbb199 removes the sole file-size assertion in the three X246 generators. There was no file split to meet the old limit, and no work on memory optimization for the workstation. The common windows and two distinct scalar certificates each have a coefficient file and a file of checks. All named polynomials have consumers. Regeneration in a clean temporary directory from the three packed jet inputs produced six byte-identical files with the six registered SHA-256 values.

Both unconditional application proofs passed at b83f103 in job 33302597. The stripped log in scratch/roots-33302597.txt confirms only propext, Classical.choice and Quot.sound for both. No Lean source changed after that revision. The two earlier attempts stopped at storage quotas. All local runs have ended. Keep the main rounds/R24/JOBS.md at integration. The full argument, guards, exact command, generator inventory and scope of verification are in [result.md](result.md).
