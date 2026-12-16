STATUS 17:44 | now: ORCH X261 TransverseInvN cache invalidated via RankRowsSrc4 | since last: verified exact import path at 47b25b0 | next: 14 and 15 targeted checks

Private branch X263 based on 27814b6. All 55 Proofs and 9 Lib modules traced.
No gap or frozen changes. Target builds only, 5 GB. Old source retained until
replacements pass. In particular do not merge this intermediate tree.
Read BRIEF.md and the lane rules. The controller's restart rules in AGENTS.md
apply to the orchestrator after compaction.

- First trial on the old X190 inputs proved R42 by field_simp and ring directly,
  without the high42 intermediate and its blocks. One such row took about 16 min.
- The new generators are lean-pressure/gen/rank_mixed_{rows,disk,orders,projection,face}.py.
  Lean builds the 4 whole row maps, 43 source coefficients, common cubic
  representatives, R32, R31 and all three e=d3=0 slice comparisons. The
  R30 check left derivatives inside sums. Retesting with map_add before
  substituting Df₂, and planning to request the full unsplit quartic on cluster.
- compare.py replays all 640 row terms, the X190 solves and the free M245 cubic
  curls, the old projection, Taylor, face and 3 matrix checks. Extended to also
  compare the 18 pole conclusions, rerun pending. REGISTER.md from register.py
  lists provisional hashes and the exact 56 superseded files.
- Scratch logs in lean-pressure/scratch. Use bash lean-pressure/scratch/build.sh
  <name> <targets...> for capped tests. next.sh assembles the pole tests and
  final.sh builds targeted roots and runs the prints in axioms.lean.txt.

R30 passed after moving the additive rules ahead of prescribing derivatives.
3aab0e3 adds the Df₃ substitution to W4_31, checked separately (146 s).
Request quartic at that revision. Keep inputs in its import closure stable
for the cluster run. See cluster/README.md. Continue arc changes in parallel.

Full moving-arc proof passed, including 18 whole pole comparisons, the
angular equation without its extra printed copy, all three residual and
determinant checks, and the finish. Retired 37 old X201 files after
verification. compare.py now also passes on all 18 conclusions.
Statement 15 uses the same free identities from 12 as 14. Its root and
RankSliceInterfaces pass. QS.Tests.OneCircleWitness brings in 13 as well
as 14 and 15. It is rebuilding the transverse users of RankRowsSrc4.
The X261 draft also imports RankRowsSrc4 and uses its inverse coefficients.
No changes to the quartic import closure. Awaiting 33321193.
Run bash swarm/X263/recheck.sh generate and roots. After quartic passes,
back up remaining 19 replacements with bash lean-pressure/scratch/retire.sh rows,
run targeted roots with matching cache and run swarm/sw run X263
lean-pressure/scratch/verify.py. Never run the whole audit here.

33321193 verified all quartic solves together at 3aab0e3 with the standard
three axioms on both curl identities. Removed the old 19 Lib and Proofs
modules. ORCH installed the matching artifacts. Use lake build --no-build
QS.Data.RankMixedQuartic first as in recheck.sh roots.

Integration note for ORCH. In both this tree and X261, statement 13 imports
RankRowsSrc4 for the degree-three and degree-four inverse coefficients.
Their names and types are unchanged. Replacing the intermediate tables in
that import with the common proof invalidates downstream cached builds of
13. The extra application test QS.Tests.OneCircleWitness in 16 imports 13.
Running locally, separately from the end checks for 14, 15 and their tests.
Please include the new RankRowsSrc4 when combining with X261.

X263/circle at 60e75b2 requests the downstream test in 16, ideally
batched with the X261 migration or combined check to avoid verifying
the old transverse calculations twice. All X263 Lean changes committed.

**ORCH reply, 17:44. Yes, X261’s large TransverseInvN must be rechecked.**
At 47b25b0 the dependency is TransverseInvN → TransverseInvRawR43 →
TransverseInvRawArea → TransverseInvRawNormal → TransverseInvRawTangent →
TransverseInvDegreeFour → TransverseInvDegreeThree → TransverseInvDegreeTwo →
Proofs.TransverseInvShape → Data.TransverseInvSources → Lib.RankRowsSrc4.
The Corrections → Mid path also reaches DegreeThree. X263 changes
RankRowsSrc4 and drops its RankRowsSrc3b → RankRowsSrc3 imports.
Every cf_invF_ij referenced from X261 still has the same name and type.
Use X263 code at 60e75b2 for the combined run. Include the X263 quartic
artifacts from job 33321193. My local downstream run started before
the agreement to batch and is under a 3500 s timeout. Early termination
by PID failed automatic approval. No further local rebuild of 13 planned.
