# Orchestrator working memory

R24 opened 13 Dec 2026 at 20:30. The branch is `swarm`. R23 and earlier rounds are frozen.

## First action after every context compaction or fresh start

User instruction, 15 Dec. Before making decisions or giving instructions,
reread the actual files below. Include this step at the top of every handoff.
Read in separate calls so no file is truncated.

1. Read `rules/ORCH.md`, `rules/COMMON.md`, `rules/CLUSTER.md` and the
   applicable role rules. For Lean read `rules/lean/*.md`,
   **all of `lean/README.md`**, and `lean-pressure/README.md`. Apply the
   user's latest instructions, including Decisions of the user below.
2. Check `git log --oneline -30`, this file, `rounds/R24/aim.md`,
   `rounds/R24/LANES.md` and the tail of `rounds/R24/JOBS.md`.
3. Check `swarm/ORCH/watch_round.sh status` and start it if inactive. See HOWTO.
   Check pending events, brief writers, lanes, referees and the comparator.
4. Check `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. Login was
   available at R24 opening.

## Round 24

- The agreed aim is to determine the restrictions imposed by exact QS on finitely
  many flux surfaces of a real-analytic MHD equilibrium. Spatial analyticity of B
  includes the axis. Smooth nested regular tori fill the punctured solid.
- All four Opus xhigh briefs passed the launch check. The repository lanes
  started 13 Dec 2026, each capped at 1 GB locally with cluster access.
  See rounds/R24/LANES.md. Each lane has an automatic Astra xhigh referee
  via launch_research.sh. Check swarm/.state/codex_referee_<ID>.log
  before any manual intervention. Leave further C⁶ work aside.
  - X169 reviewed 02:34. Use C1 for 8f47a28f, distinguish bare disk and
    spacing constraints for d63ddb2c. See REVIEW.md, Important. Both
    general versions of the analytic pair question remain open.
  - X170 reviewed 02:16. Close 0d9f7da2 negatively at merge, regular
    tube and fillings of B1 only. Partial restrictions on resonant bandwidth
    and 68692fe3. Preserve 4638890e and general 2.c, both open.
  - M187 ended 22:34. Analyticity of the four X144 and X148 physical examples accepted
    with corrections. Use M187/review/interior.md. The general form of Prop 6.1 fails.
    review/product.md needs another referee.
  - M189 finished and reviewed 14 Dec 00:50. Analytic shortcut accepted
    (circle to field and tori). One nonclosed line removes links 7–11.
    Keep particular P6. See REVIEW.md for qualifications to D and §5.5.
    Referee extensions need fresh checks.
  - M188 ended 23:39. Partial exclusions and conditional formal shear accepted. Keep 3c2a0e8c open. The two referee extensions need review.
- Survey complete, 14 Dec. See rounds/R24/related_problems/README.md.
  User narrowed it to the four unsolved Millennium problems. Hodge
  came closest but no credible path. Stopped early with no follow-up.
  Earlier CMC draft bmo.md passed independent Astra xhigh project review.
  The reviewed hash is in bmo_review.md. No claim about classification or
  priority. The user has not asked for further work on this subject.
- Separate Astra overview (user request, not a lane) in
  rounds/R24/Q1_proof_overview/Q1_proof_overview.tex. Six pages, including
  the reader's guide to methods, estimates (200–300 pages at current detail) and
  history of (N). Verified 82 source files and clean two-pass rebuild. PDF local,
  ignored by git.
- Last merge 7ed0637. Prior summary and corrections in rounds/R23/RESULTS.md
  and RESULTS_REVIEW.md. Record prospective lanes in R24 LANES.

- X186, requested directly by the user. Both smooth versions accepted
  14 Dec 12:33. See X186/REVIEW and result for paper wording. Close
  cb833b77 at round merge with the initial field and leaf rotation explicit.
  Extend 347df7d1 and 9bf982ee, qualify 8ecf4f4c and 5057053f. The two-ray
  argument excludes a shrinking isodynamic sequence in the filling.
  A local isodynamic shell without an axis remains possible. The referee
  proposal for one torus needs independent review. No change to the frozen
  Lean statements. X186 allows constant profiles on arbitrary sets and
  separate primitive phases on varying tori. No existence claim for such sets.

## Lean formalization of Question 1

- User, 15 Dec 14:40. Approved the staged X252 cleanup and index.
  See swarm/X252/result.md. X252's short calculation index is in
  lean-pressure/CALCULATIONS.md. Update its open checks, paths and
  target links as the three families change.
  After X225 finishes on 23, repair generation (the original X209
  endpoint script would replace two proofs with admissions) and move
  the bulky calculations to Data. Then 13 as one coordinated migration of
  X204, X226 and X227, then 14. Short applications stay in Proofs.
  Include generator links, imports, tests, register and scratch reproduction.
  Keep active work and X240 timing copies intact. User 14:41, finish
  X225. Defer X250's shortcut for 23 unless a real obstacle appears.
  See 08b56a1 for new band.py evidence.

- User, 15 Dec 13:25. Follow the four practices from R20. Separate
  large certificate work from the mathematics. First prove how a named
  identity is used and specify the inputs, guards, source and test.
  Assign bulk generation and kernel checks to a dedicated lane. Keep
  ordinary small arithmetic with the proof. See the X106/X112 example.
  Before expanding cases, consider a shorter mathematical argument.
  X250 surveys the existing proof. User, 13:30. Assign promising
  simplifications to Astra xhigh implementation agents as slots open.
  Act on early actionable findings, track in LANES and referee. Preserve
  the frozen statements and verify each replacement on the same target.
  Use the cluster for large ordinary builds with matching private caches
  and reuse verified outputs. Only optimize
  a measured bottleneck that matters for verification. See X134/result.
  Cluster login and Slurm restored by 14:20. All five jobs submitted
  in JOBS. X241/third 33138838, X241/waves 33138839, X227 33138840,
  X219 33138849 and X225 33138882. All five building as of 14:26.
  X241/even 33139890 at 951d220 submitted 14:28, 100 GiB, 90 min.
  X241/reverse 33141842 passed at 0ab2a7f. Awaiting X241/even after restart.
  X241/third FAILED at third_leading, testN = true. X241 finds the exact discrepancy is
  497664 n³ c₂₁ (1+i²). The right side also needs i² = −1.
  X241/third2 on dd89b11, job 33142566, confirmed the correction.
  Both roots passed the kernel and axiom checks. No mathematical GAP.
  Workstation suspension 13:46–14:17. Grant 31 minutes remaining if
  needed to X214, X241, X244, X250, X239 and X251. All notified.
  Use pressure_merged.sh <ID> <full revision> targets per HOWTO.
  Driver dispatch and manifest tested with fake Lake only.

- User, 15 Dec 14:45. In cleanup consider verifying in bigger steps.
  The 4–5 GiB caps triggered splits, e.g. X209 NOTES lines 29,45,50,52,
  X225 notes at 1695de9 and f7f04bf and X204 NOTES line 23.
  User 14:49 confirms the simplest version that passes. Optimize
  only when a real obstacle appears. A fresh rewrite of X209 is an
  option if simplest. Prefer retaining the geometry and the application
  lemmas. Check a replacement separately before retiring old calculations.
  File size and distinct mathematical steps are separate questions.
  Compare direct checks, coarser checks and existing ones before moving
  23. Do not assume that joining files means doing the check in one step.
- X254 reserved for 23 after X225 and the relevant X240 comparisons.
  Brief in swarm/X254. Allow a fresh replacement where it is simplest.
  Update the next briefs for 13 and 14 after learning from that step.
- X240 submitted 14:45. Lowercase half 33142747 (X225 actual and direct
  checks), Bound 33142749, Full 33142751, Half 33142753 (31 ranges).
  Driver 027ce04. Keep main JOBS. Give stripped stdout to X240.
  00578b6 driver at 14:53, columns 33143664, algebra 33143668,
  slices 33143670. X240 requests early 33142747 output to assess
  whether to try its direct checks on longer runs.
- X240 launched after maintenance, Astra xhigh,
  on the split versus unsplit time and peak memory of the X209
  certificates and other generated pressure files. See swarm/X240/BRIEF.md.
  Include the generated transverse arguments, X226 and X227. Measurement
  only. Follow the publication priorities under Decisions of the user.
  Defer X236 until complete-proof profiling. Choose the simple
  checks as the families settle, with X240 measurements.
  Keep the mathematical chain visible. Compare first-time verification
  and repeated comparator costs when evaluating more complex options.

- User, 15 Dec 08:44. While the cluster is down, assign conceptual proofs
  and certificates that naturally fit the workstation. Leave slots free
  if that work runs out. Defer larger builds to the cluster. X225 paused.
  Include this direction in every new pressure lane. See the standing
  policy and the M220 comparison in rounds/R24/formalization/benchmarks.md.

- User, 15 Dec 13:16. Follow lean-pressure/README.md#proof-checks in
  place of generic proof end checks. Writers use cached Lake builds of
  affected modules and relevant tests, check affected axioms and report
  named obligations. Fresh Astra xhigh review for new open lemmas, GAPs,
  changed meaning or unfamiliar certificate methods. Reviewers check
  targeted evidence. Run one incremental check.sh on the combined
  revision before merging a batch. Trust cached dependencies unless
  something anomalous suggests otherwise. No local clean build, no
  costly workarounds for downtime, no interim comparator jobs.
  Use the cluster at the end for a full --paranoid comparison covering all
  44 proofs and 44 witnesses at the final revision, including the public
  pressure theorem against its frozen statement. Retain the six kernel
  requirement. X235 finished and reviewed. Defer X236.

- User decision 13 Dec 23:10. Preserve the entire existing (N) project. Use a
  separate build for the smooth general pressure theorem with selective porting
  of clean general code only. The no-Boozer choice for (N) does not apply to Q1.
- Astra xhigh plan complete. Read rounds/R24/formalization/README.md,
  companions.md and implementation.md. Use lean-pressure/DEPENDENCIES.md for
  the conceptual structure. 44 statements, named aggregate QS.PressureRigidity.
  Early estimates 615k–1.43M Lean lines plus 2–12M generated, 12–36 h and
  30–100 GiB ordinary project-cold on cached Mathlib. Calibrate early.
  Use Astra xhigh for all roles from 14 Dec 19:41. No further start approval needed.
- Use Astra xhigh for any new certificate benchmarks.
  Apply the 15 Dec timing and memory policy below. Compare
  wall time, CPU and peak resident memory separately. Distinguish virtual
  memory ceilings from job memory caps. Use the cluster for larger runs.
  Keep certificates and their representations behind the mathematical
  statements. Use python3 lean-pressure/interfaces.py --files on statement worktrees.
  See swarm/ORCH/HOWTO.md, Pressure formalization. The scripts
  launch a writer and automatic blind review in a private worktree. A
  statement review belongs to the writer's lane. Worktrees are tracked in
  the watcher, checks use swarm/sw lean-pressure, with separate build and no
  vacuum imports. The user asked for time and memory estimates, costs of
  smaller certificates and improvements over (N).

### Pressure proof progress

- 44/44 frozen, 136 files. Data rows (38) still draft. See lean-pressure/STATEMENTS.md and rounds/R24/LANES.md.
  X171 41–44, X172 01–03, X173 08, 10 and 31, X174 04–07, X175 17–19,
  X176 09 and 11, X177 12–16, X178 20–23, X179 24–26, X180 27–28, X181 29–30, X182 32–33, X183 34–35, X184 36–38, X185 39–40.
  X174/REVIEW distinguishes geometric winding in 05 and marking in 42.
  For extra links from 18 to 03 see X175/REVIEW. For the algebraic model
  and physical inputs see X175/result, Proof and certificate obligations.
- Proved 01–12, 14–15, 17–19, 24, 31–40 and 42. Witnesses 01–19, 31–38, 39 (two), 40, 41 (two) and 43 proved.
  Ordinary check PASS, 92,956 declarations on 727d7f0, merged 831aeff. Six-kernel checks
  passed 01–11, 17–19, 31–33, 36–38, 42 and the first twenty-five proved witnesses, excluding witness 12. See their evidence files.
- Use swarm/ORCH/pressure_proof_review.sh with Astra xhigh for proof lanes
  reporting a GAP, a failed check, new open lemmas or unfamiliar
  certificate methods. Reserve full comparison for the final release.
- See rounds/R24/formalization/benchmarks.md. M190, M193 and M200 optimized
  X151 C/M/N. M200 merged 731507e. All 898 inputs to the statements identical.
  Combined export all six kernels at 4 GiB of virtual address space. Use
  ac420cd for the old benchmark, keep current draft data rows in merges.
  M191 first factor and M197 one jet (7587e0c) of 34. Both challenges
  accepted with default sandbox, wrong sign rejected. Reuse the weighted
  leading coefficient lemmas. Keep M197 local branch history off the remote.
- X176 signed witness of 09 uses a convergent series. See X176/REVIEW
  on provenance and scope. The round quartic and smooth root are optional.

- M202 merged a721127. Companion 02 proved with 01 as input. Use
  exists_smooth_sign to lift smooth pairs given up to sign on an interval.

- M199 merged 09213fe. Force-free example of 43 proved with the field
  scaled by 1/4 to get unit speed. All six replays passed in 414.48 s.
  X182–185 cover 32–40.

- M201 merged 7b6b161. Smooth model follows from data of 19, no new
  open lemma. Physical existence still uses 19. Keep InputIdentification
  internal as its type names specific tables. Integrated check PASS on 3,357
  declarations.

- X177 merged 4d83e53. Regenerated all 43 files in the blind packet,
  identical to the reviewed version. See review O1 for a useful extra
  test of negative scaling in 12. Add in tests in the witness lane.
  Use 15(2) on the actual filling, 16 for circularity only.

- M203 merged a9e85b0. 04 proved without the coarea formula. Pairing first,
  then a two-sign argument at curved points and potential along the flow at
  straight arcs. See M203/result for reusable facts in 05–07.

- M204 merged 64fc6a1. Witness and constant case of 10 proved. Two open
  lemmas on a mixed arc in PeriodicMomentMixedArc.lean (X156 §§2–4).
  See review and note the differing drift for 15. No mathematical gap found.

- M205 merged 3a42ddd. Three input identifications accepted. Use the
  referee’s smaller C₄₃ target for M213 and retain the symbolic test in
  M205/REVIEW. M213 later closed C₄₃.

- M207 merged c1d6cec. The mixed-arc conclusion in 10 can be read at
  each Taylor center, avoiding analytic continuation. M212 to apply this
  change and work on X156 §§2–4. See M207/REVIEW on arbitrary series.

- X178 merged 1aeb6a1. The review gives rational witness data for 20
  and 23 and clarifies the use of P2 and constant G_c within the proof
  of 22. See the notes on frequency in 20 and on the bounded clause of 21.

- M208 merged 503d694. 05 proved. The winding here is geometric.
  Use M208/result for the difference with 42 and the reusable lemmas.

- M206 merged 2f15254. 02–04 witnesses proved. Reuse RotationExample
  modules for later witnesses, particularly 05 and 06.

- M212 merged 0fc3ace. Periodic moments 10 has two remaining tasks,
  see M212/REVIEW on orders, the power rule and §3. Keep the finite
  generation hypothesis in the auxiliary power rule. M218 proved pole existence,
  M219 for the coefficient equations of §3, M221 for the power rule,
  M222 for the differential order in §2. M223 has the 31 witness.

- M209 merged cba6e5b with M218. Keep only PressureFastKey in the
  default build as the quartic proof uses all M205 intermediate checks.
  The 53 s single-evaluation test is reproducible under swarm/M209/bench.

- X179 merged f922551. 15-file blind packet matched, 5,260 declarations
  checked. X179 review gives controls for the witnesses to 24–26.

- M213 merged 990b93e. InputIdentification and physical_reduced_identified
  are proved. The production of the physical data in 19 is open.
  The four expensive checks are preserved as replays in cert/M213
  and cert/M220. See M220 for the current implementation.

- M210 merged 2815c45. Trajectories and first spatial variations are
  analytic in magnetic time. See M210/result for reusable Sobolev
  and recurrence lemmas. No flux surface premise.

- X180 merged c0e5774. All 14 blind files reproduced. Review notes
  the zero-norm subcase in c85d154f is empty under independence in a
  real Taylor germ. At close add this qualification. No revocation.

- M211 merged 62d64dc. The transverse ranks, zero-rank estimates,
  linear return and signed label are proved. See the even profile lemma.

- M215 merged 2454934. Cluster check 33070391 passed at 1349db7.
  Flatness estimates at rank at most one hold on and off the axis.
  See M215/result for simplified induction on powers and derivatives.
  Deduplicate its projection lemmas with M211 in the next cleanup.

- X181 merged f7d1d46. Tested a00e314 on the cluster, job 33068069. Identical 25-file blind review packet. See X181/REVIEW for the conditional proof of 29 in tests, remaining reparametrization in 30 and the two witness caveats.

- M220 merged a390a18. Job 33076917 passed on 02dd9c1. See benchmarks.md.
  The 37 small checks are now the default. Preserve the eleven modules
  and their cached builds. The literal integration.patch has context spaces.

- M218 merged cba6e5b. Pole and general order-extension lemmas proved,
  triviality on algebraic elements and coordinate helpers available to M219,
  M221 and M222. Combined check on 5f7602b passed in job 33069798.

- M214 witness 05 and reductions 06–07 accepted at 10e5b29. Merged dcfd89b. See review for four geometry lemmas.

- M216 accepted reduction at 8eac080. No gap found. Proved shear closure
  and quartic jet transport for 09. Four open lemmas remain. See the
  reviewed bracket simplification. Merged with M222 at cd865b4.

- M217 merged a5b561e. Assembly 11 from 08–10, witness proved.
  Checked in job 33071447 at 1cb7a0f. Four remaining premises for 11,
  namely 09 and three lemmas for 10. See result on the flat case.
  M224 for witness 09, M225 for 12, M226 for 16.

- X182 merged 64e8ab8. Both witnesses proved. Blind packet and hash
  verified, cluster 33074607 passed 1f5df5f. See REVIEW for unit axes
  and open bands of zero speed. Prioritize X183 for 34–35.

- M219 merged dcfd89b with all three coefficient claims.

- M219, M221 and M214 passed job 33075483. Replay of 05 witness
  passed in job 33076687.
- M221 local power rule proved at 5201168, merged dcfd89b.

- M222 proved exists_puiseux_order at 58b7239 without series. Merged with M216 at cd865b4 after job 33078825. Only false_of_place_mw remains for 10 in the main checkout. See M222/result on duplicates of M221 lemmas to deduplicate.

- X183 merged 80eb6f6. Blind packet identical, five files frozen.
  Job 33077783 passed on 1de5ea5. Witness replay passed in job 33078781. Review confirms ambient flatness and preservation of
  the given leaves under each finite rotation, open shell required in 35.

- M225 free identities and physical reduction accepted at b00cdf8.
  Four open steps for 12. Use M225/REVIEW for their derivations.
  Merged 4241b09 with M229. Combined build 942df3d passed in job 33085634.

- M227, corrected reduction accepted at 5db36d4, review at 2332ab5. Initial result 2d203ed.
  See REVIEW_initial in the worktree for the counterexample under ord 0
  arbitrary. The actual state has hm0. The reduction with the hypothesis
  was checked. No mathematical defect in the graph. First review
  2,699,995 tokens. Repaired in 724140b. M234 proved the remaining lemma. Merged 19d12f2.

- M228 proved both witnesses of 06 and 07 at 268f9ff. Merged 4df0d52 with M226 after job 33081228. Six kernels passed both in job 33082736. Reuse the general meridian and Boozer chart lemmas for the witnesses of 09, 12 and 16. M228 also supplies the outstanding hypotheses for 37–38 witnesses.

- M224 reduction accepted at 5189f99. See REVIEW on the nondegenerate
  Hessian in the remaining meridian label step for 09 and hence 39 quartic.
  Merged 19d12f2 with M227 after job 33086643 at 480ee74.

- M229 on the bracket in 09 after M216, then M230 on the trace
  identity. They edit the same file. Use the M216 review of the bracket proof.

- X184 statements 36–38, definitions and witnesses faithful at 177ece8.
  Identical blind packet. Seven files frozen. M228 already merged
  supplies all four chart lemmas for 37 and 38. See review at the end
  for a possible simplification of 36. Merged with M223 at 5039578. Six kernels passed 31 and 36–38 witnesses in job 33085250.

- M226 derived 16 from 08 and open 12–15 at 209f956. Merged 4df0d52 with M228.

- M229 proved bracket_second_order at a1018a2. Three tasks remain
  in 09. Merged with M225 at 4241b09. Refreshed the main local cache of eight
  PressureQuarticStagePu and Pv modules and Chain from this passing
  check. Sources identical. Check serially in case of memory pressure.

- M223 witness of 31 proved at 68e9092. Merged with X184 at 5039578 after job 33083803 on 5ec1852.

- M231–M233 reserved for the three remaining inputs 13–15 of 16.
  Use M228 when preparing subsequent rank one examples.

- M231 proof review accepted 1199952. Two open local lemmas remain,
  movingInvariants and constantInvariants. See review on the common
  row reduction. Merged 5a4c12a.

- M232 reduction accepted at ba45830. Five open local steps remain.
  See REVIEW for the precise criterion involving the second derivative
  of R20. One new draft data row. Preserve the generator digest,
  including its blank final line. Merged bd6f070.

- X185, 39–40 and three examples faithful at 88bbb5f. The five
  files frozen in the main checkout. 22-file blind packet identical. The
  signed quartic example needs M236. See REVIEW on the order 36 to
  37–39 to 40 and on sign. Combined with M231 and M235 at 1e869e3,
  job 33089303 passed. Merged 5a4c12a. Two witness replays passed
  in job 33091143.

- M233 accepted 00ed9ae, three open lemmas for 15. Combined with M239 at
  1cae0b9, passed job 33097999. Merged 4441b2f.
  Use M225 freeIdentitiesOn directly in a follow-up to remove dependence
  on the physical half of 12. See review for the reporting correction and
  the surviving coefficients in the second moment.

- M235 supplied 35 from 33 and 34 at eb5a491. Reuse PropagateCore
  for 41. Merged 5a4c12a with M231 and X185.

- M230 proved trace_core without using 10 or the quartic at 1ed4590.
  Merged a169ce3 after job 33091768. See result §Reusable field identities for
  first_moment and second_moment, the two remaining steps of 09.

- M236 reserved for the signed meridian PDE, M237 for assembly of 41
  after 40 is frozen, M238 for preferred marking and winding in 42.

- M234 proved the corrected coefficient lemma and hence 10 at 1647712.
  Merged bd6f070 after job 33094929 passed b9fecbf with M232 and M237. Preserve
  the M232 generator digest with its blank final line. All six kernels passed in job 33096405.

- M236 smooth meridian label and witness of 09 passed at 15c8675. Combined at 4ffe64a,
  passed job 33098738, merged at 3225e03.
  All six kernels passed both 09 and 39 quartic examples in job 33099653.

- M238 accepted f90418e. Combined at 6bac875,
  passed job 33099683, merged 40f3437. PreferredPlane_meridian
  remains for 42. The review checks the planar proof and winding change.

- M239 reserved for 43–44, M240 for 32, M241 for 40. Check that 39 remains independent of 40 and that 35 remains independent of 40–41.

- M237 conditional assembly of 41 at 490d541. Both routes checked from
  inputs. Merged bd6f070. Keep the distinction between the proved
  implication and the open 41.

- M239 43 from 41 and 44 from 41–43 passed at da85ff8. Combined with M233 at
  1cae0b9, passed job 33097999. Merged 4441b2f.
  Keep the separate implications. The argument for 43 needs the rotation and
  the regular foliation with charts, independent of the primitive phase.
  For a later formalization of X186 keep the frozen 41 for an inner solid,
  prove continuation separately and restrict the helicity claim to varying
  tori. Aim to reuse the estimates of 33 and 34 in that extension.

- M240 reduction accepted at 94c8787. Only frenet_moment left in 32.
  Combined at 7e5e5f6, passed job 33104228, merged d09171b. See the review for the moment argument.

- M241 assembled 40 from 06, 08, 32, 33, 36–39 at 7725c75. Combined at 6bac875,
  passed job 33099683, merged 40f3437.
  Avoid imports of CircleTube from its six remaining inputs.

- For M249 and M250 keep
  estimates reusable where possible for a later X186 formalization. On 14 Dec at 16:25 the main
  local build cache was refreshed from 33094929 after a checksum comparison
  and a matching source tree. Check reuse in the next proof worktrees.

- M242 both quartic terms of 09 proved at 6459431. Combined at 2641a8b,
  passed job 33100418 after one preemption, merged 20c6ee8.
  See result for first_moment_of_traceRest and second_moment_of_traceRest.
  M243 proved both remaining geometric identities.

- M243 proved both transverse identities at c7b0053. Combined at d6e491a,
  passed job 33102458, merged de9bfa4.
  See result for equality by definition with the M242 frame expression.

- M244 physical tilt of 12 proved for both kernel orientations. Combined at d6e491a,
  passed job 33102458, merged de9bfa4.
  Three open lemmas remain for 12. See result for the linear reconstruction.

- M245 row20 and row32 of 14 proved at 546ccc3. No new open lemma.
  Combined at 5f1f5d9, passed job 33113520, merged 34e9d72.
  X190 reserved to connect row31 and row_jets to 14 and 15 and attempt degree four.
  Expect a cluster request on this part.

- M246 review accepted at 507b667. One open lemma exists_local_disk in 17.
  Combined at fbba194, passed job 33110400, merged ea5be0f.
  Action time is fixed in the scaling. See REVIEW for the prose correction.

- M247 proved all X154 identities (2)–(7) at 36235b3. Combined at d835009,
  passed job 33108748, merged 8d6ddf4.
  See result for the shared inputs to 37–39.

- M248 proved 42 via the winding-one meridian at 4b4f947. Combined at 4f5e22f,
  passed job 33107053, merged 0f0e836.
  All six kernels accepted 42 in job 33108700.

- M251 09 and 11 both proved at 25d4fee. Combined at 3b71cc3,
  passed job 33105656, merged 8592007.
  All six kernels accepted both proofs in job 33106954.

- M249 review accepted at e97a208. One new Carleman lemma in 33 besides 32.
  Both nonzeroPairingJoin_of and local_cauchy still depend on it.

- M250 accepted at d322481. 34 now requires fixed modes and high modes.
  See the referee for frame order and limits of the isodynamic aside.

- X187 follows M252 in 32, X188 follows M246 in 17, X189 follows M249 in 33.
  All three reductions reviewed and integrated. Respect the reporting corrections in the reviews.

- M252 accepted at 4c0024b. Only jet_energy and jet_moment remain in 32.
  X187 should use the explicit calculation in the review.
  Combined M249 and M252 at 9e107fc, passed job 33111459, merged 6509ff9.

- M253 accepted at 9e7b6a2. Final check passed. Reconstruction in 12
  needs jet_velocity. See review for tangent term and pairing corrections.
  Combined M250 and M253 at 5264ac0, passed job 33116500, merged 32b6d28.

- M254 started 2026-12-14 18:48 EST. Opus xhigh, 2-3, 4 GB, 5 h, worktree. radial transport for the definite disk. Prove the force, gauge and splitting assertions of 18.

- M255 started 2026-12-14 19:00 EST. Opus xhigh, 6-7, 4 GB, 5 h, worktree. rotation from the binormal trace. Prove 37 from the one-point test with the variation identities of M247.

- M256 started 2026-12-14 19:02 EST. Opus xhigh, 14-15, 4 GB, 5 h, worktree. rotation with the binormal in the kernel. Prove 38 using the shared local identities of M247.

- M257 started 2026-12-14 19:23 EST. Opus xhigh, 0-1, 4 GB, 5 h, worktree. formal rotation near a circular core. Prove both all-orders conclusions of 36.

- 2026-12-14 19:46 EST. Astra xhigh X191–194 take over M254–257 respectively
  after the user's model change. Original worktree paths and cores, new X
  branches with both the old proof commits and current swarm history.
  Preserve both directories at integration. Check all inherited changes.
  Unfinished M256 and M257 files preserved at 5bad96a and ba10a67.
  M255 has a provisional result only. Referee the full successor work.

- X187 started 2026-12-14 19:54 EST. Astra xhigh, 4-5, 4 GB, 5 h, worktree. the remaining Frenet identities. Prove the two local jet identities to close 32.

- X188 started 2026-12-14 19:55 EST. Astra xhigh, 8-11, 4 GB, 5 h, worktree. the local chart near a definite axis. Construct a smooth local Boozer chart for 17.

- Upcoming work is all Astra xhigh.

- X191 finished proof of 18 at 9a5a6ec with M254's saved progress.
  Combined at d81810b, passed job 33120000, merged 88e91a2. All six kernels accepted 18 in job 33121522.

- X189 started 2026-12-14 20:36 EST. Astra xhigh, 2-3, 4 GB, 5 h, worktree. local continuation at nonzero pairing. Prove the local Carleman implication required for 33.

- X187 proved both Frenet identities and 32 at 21a6458. Replay ResonantAzimuthal. No new open lemma, no GAP.

- X190 started 2026-12-14 20:38 EST. Astra xhigh, 4-5, 4 GB, 5 h, worktree. fourth degree identities in the mixed case. Connect two proved identities in 14 and 15 and finish degree four.

- X194 36 proved at ae869af, no open lemma or GAP. Also
  QS.CoreFormal.without_density by 03, for all ranks. Consider simplifying
  the 40 proof after 36–39. This gives formal agreement, not a tube alone.
  Replay FormalRotation.

- X195 started 2026-12-14 20:47 EST. Astra xhigh, 0-1, 4 GB, 5 h, worktree. the velocity jet in the rank one disk. Close jet_velocity to prove the reconstruction step of 12.

- X192 37 proved at 02e93df. M255's report superseded. No new open
  lemma, no GAP. See continuation.md for the direct estimate.
  X187, X194 and X192 combined at f6f0162, passed job 33121699, merged 918fbdb.
  All six kernels accepted 32, 36 and 37 in 33122601.

- X196 accepted at e355339. Two open local lemmas for 39. No GAP. See
  X196/REVIEW for the point fit and source corrections, continuation for
  leads on both proofs. The other dependencies in 32 and 33 already passed.

- X188 proved the local chart, closing 17, at 7c5ea8e. No new open lemma
  or GAP. Included in the X189 check.

- X197 started 2026-12-14 21:02 EST. Astra xhigh, 8-11, 4 GB, 5 h, worktree. meridional geometry at a zero pairing torus. Supply the common frame and estimates for both mode bounds of 34.

- X195 closed jet_velocity and reconstructed in 12 at a3c8da6,
  no GAP, no new open lemma. Two other lemmas remain for 12.

- X198 started 2026-12-14 21:11 EST. Astra xhigh, 0-1, 4 GB, 5 h, worktree. the pressure row equations. Prove the physical reconstruction and independent row assertions of 19.

- X189 proved the Carleman lemma at 12beaf5. Only the two jets from 32
  were open at its base. Combined with X188 and X195 at fbed482.
  Passed job 33122760, merged 1353461. All six kernels accepted 17 and 33 in job 33124179.

- X199 accepted at c318ed9. Two geometric limits and two finite coefficient
  comparisons remain in 20. No GAP. Combined atop X200 and X203 at b40aa70. Passed the local
  audit, merged 56fe310. The local build cache is refreshed.

- X200–205 briefs ready for 21 and the rank-one branch. Check LANES
  for dependencies. X202 and X203 edit the same module, serialize.

- X193 proved 38 at d8a828e with M256's preserved work. No GAP or open lemma.
  Combined at 4a2f3ce, passed 33125131 r1, merged 3537f68. All six kernels accepted 38 in 33126639.

- X200 accepted at 74003ba. 21 reduced to 13 named lemmas, zero norm
  proved. No GAP. The referee checked the support in n_projection.
  Combined at 2b8be31 before X203 and X199.

- X190 finished the three rows at 4f021fe, no GAP or new open lemma.
  14 needs only formal_moving_arc. Two local lemmas remain in 15 besides 12.
  Combined at e24390a, passed 33126660, merged 58085c4. X201 and X205 ready.

- X202 started 2026-12-14 22:05 EST. Astra xhigh, 4-5, 4 GB, 5 h, worktree. physical rows of the rank one disk. Derive the remaining row equations after reconstruction in 12.

- X197 meridional inputs to 34 complete at 277992d. No new open lemma, no GAP.
  Separate followups for fixed and high modes. See the report on imports.

- X204 accepted at df75458. Full check passed for the referee at the
  requested revision after the writer timeout. Constant case of 13 proved,
  seven moving lemmas remain. No GAP. Integrated with X209 after X206.

- X198 proved both clauses of 19 at f8b4d61. No open lemma or GAP.
  Joint build X197 72f8e41, X202 8471941, X208 0a273bb, X198 d3be304
  passed 33130078 after a mode failure before Lean in 33129366. Merged
  40f47f9. All six kernels accepted 19 in 33130975. X203 and X206 ready.

- X206–208 briefs ready for both mode estimates in 34 and the two conics in 22.
  Serialize X197, X206 and X207 because of their shared imports.

- X208 started 2026-12-14 22:11 EST. Astra xhigh, 0-1, 4 GB, 5 h, worktree. the two moving conics at P5. Prove 22 across the whole arclength interval.

- Slurm maintenance reservation 15 Dec 00:00–21:00 EST, 1322 nodes.
  X193 replay passed with a 45 min limit. For further jobs check
  the available window. Rely on incremental builds. See 15 Dec decision above.

- X202 proved the nine physical rows of 12 in both gauges at 602bd77.
  No new lemma left open or GAP. Integrated with 19. Only exists_gauged_disk remains.

- X209 accepted at ea8425c. No GAP. All three half-speed checks passed
  exact independent integer replay outside Lean. Open in Lean. The earlier
  truncation through order six was corrected to order eight. X225 follows.
  X204 at 0d7ba74, combined at b9fa90d. Both passed on the
  workstation, 1,422 s including the queue. Merged at 73f3860.

- X210–X212 briefs ready for 24, 25, 26. See LANES.

- X208 deduced 22 from 19–21 at 2d16bf1. No new open lemma or GAP.
  Shorter argument with a conserved H avoids (P2). The implication was
  checked independently. Keep 22 open until dependencies pass.

- X210 at 69582e4 proved 24 from the increment clause of 19. No new
  open lemma or GAP. Local combined check passed at b9fd13a, merged c1cd915.
  24 depends on 19. 15 uses 12.

- X213–X215 briefs ready for 27–30. See LANES.

- 15 Dec 01:16. While six simultaneous Lean calls stalled for ten minutes,
  host memory pressure rose above 60%. New pressure worktrees admit three
  local Lean commands at a time through swarm/sw. The new lock test passed.
  The six running writers X196, X199, X200, X204, X209, X210 received
  INBOX instructions for paired flock on the same files in their worktrees.
  Their wrappers predate the automatic queue. Do not add an extra flock
  to commands in new worktrees. All memory limits remain unchanged.

- X203 at 985a996 proved the remaining lemma of 12 and a version with the
  full original leaves. No new open lemma or GAP. Combined at 81b4b2f with 20 and 21.

- X196 passed the combined audit at 898618b on the workstation and merged
  3a39e24. Refreshed the local cache using identical sources. Only critical_gain
  and pressure_elimination still block both 39 and 40.
  X216 and X217 ready for the two open lemmas. Serialize, shared CoreZeroOpen.

- X201 proved 14 at e4dd0f0. No new open lemma, no GAP. Integrated with X207.

- X206 at 9b84654 proved the fixed mode lemma of 34. The high mode lemma
  moved unchanged into ZeroJoinHigh. No new open lemma or GAP.
  Local audit passed 6402f16, merged bb9619b. High modes alone now
  block 34 and 35. X207 ready.

- X218–X221 ready for 21. See LANES and respect shared files.

- X216 proved critical_gain at 735ba19. No new open lemma or GAP.
  Combined at c154439 with the current build, then fd758fa with X212.
  Checked in 2,581 s including the queue, merged 59d5455. X217 ready.
  Only pressure_elimination remains in both 39 and 40.

- X205 at 2f54ef0 proved both remaining steps of 15. Its standalone
  proof uses the free identities. The standard wrapper also uses 12,
  now merged. No new open lemma or GAP. Both passed at 2a42963.
  Local package check 1,274 s. Merged bfd3259.

- X222–X224 ready for 20. X223 and X224 edit the same module, serialize.

- X213 accepted at 754498f. No GAP. Three open steps in 27. Combined with X211 at 4199c51.

- X211 accepted at c0481bb. No GAP. 24 open lemmas in 25. See result for division of work.
  Incremental combined check passed in 959 s. Merged a5560f9.
  X241–246 are the first wave on 25. Local and Branch will need
  follow-ups for ordinary places and the remaining two exceptional tests.

- X225–X229 ready for 23 and 13 and 21. See LANES and respect shared files.

- X207 proved zeroJoin_high_modes and 34 at b35f40f. No new open lemma
  or GAP. Combined at 9739c7d with X201. 14, 34 and 35 proved, merged
  99a4872. Ordinary check 2,318 s including the queue.
  X235 checks on the 9739c7d combined build.

- Local audit of X204 and X209 passed at b9fa90d. Wall time in the axiom
  phase alone exceeded 18 min. X230 brief ready for the cost of
  auditing certificates without editing either project's check.

- X230 accepted at 5bba941. No Lean sources changed, integrated 286cc7b.
  Same output, 18.5% and 55.6% less elapsed time for two full audits.
  No established memory improvement. See REVIEW for the inherited cycle
  limitation in Lean axiom summaries. Only allowed axioms missed in the
  pressure probe, planted constructor missed sorryAx. No open dependency
  missing on the exported graph. X235 checks the complete closures.
  X236 deferred. Require independent review of both. Baseline
  and vacuum build remain untouched. Retain all six kernel checks.

- X225 paused at df02155 at 08:31 after 167 min. Worktree intact.
  transferRemainder passed. OUTULData0 hit 5 GiB. Job 33138882.
  The pinned X225 revision and instructions are
  in X225:swarm/X225/NOTES.md. Two CPUs, 32 GiB, 5 h, one
  Lean thread. Include X225/generated.txt in the archive. Check target,
  23 and the three affected axiom reports there. Resume with remaining time (~132 min)
  in a free slot and then referee. No additional local splitting.
  The two earlier commits listed in NOTES preserve coarser options for X240.

- X231–X234 briefs ready for witnesses 12, 14, 17, 18–19. See LANES.

- X212 at b3fc7ca derives 26 from 19, 20 and 25. No new open lemma or GAP. 20 and 25 remain open.

- X223 at 94fc148 accepted. No GAP. 11 principal and 6 signed boundary steps remain. X224 ready on the same module.

- X235 accepted at 57f4ddd, merged ea5cacf. No hidden unfinished or
  forbidden axioms on the 52 complete roots. All 88 classifications
  match. Three subordinate summaries omit only permitted axioms.
  See REVIEW about a diagnostic failure for a planted alternative
  body, no false pass. This is an audit, no kernel replay.

- X226 at 64a6e3b accepted. Final ordinary package check passed in
  review. Tilt from norm proved. Six open tasks for the norm, see
  REVIEW for common calculations with 20 and 27. No GAP. Integrated 2a0a091.

- 15 Dec 07:55. Three audits occupied all the workstation slots, two
  waiting for the third. New worktrees queue full audits on a separate
  admission lock before taking a slot. Kept the inner lock in the same
  order for older worktrees and manual probes. The launcher integration
  test passed with a short command during a blocked audit. No checker
  inputs or limits changed.

- X217 at bf5c444 proved pressure_elimination and closed 39 and 40. No new open lemma or GAP. Integrated with X215 and X222.

- X237–X239 ready for 27. See LANES and respect shared files.

- X231 proved witness 12 at 3c45022. No new open lemma or GAP. Reuse the vertical and radial controls in witnesses 13, 15 and 16.
  Incremental check 1c3ec25 passed in 1,916 s, merged 7212946.

- X222 at 7e870f1 proved signed_limits in 20. No new open lemma or GAP. Combined with X215 and X217.

- X227 paused at 8cf0218, 12:21, after 224 min. ORCH stopped the
  targeted Lake command during TransverseEndSliceR40. One Lean process
  accounted for 298 GB storage reads. X227 cgroup recorded about 283M
  file refaults across its session, no OOM, no per-file I/O attribution.
  Five end tests drafted at be732a7. Do not count as verified. Use
  X227:swarm/X227/cluster/README.md, job 33138840, 8 cores,
  64 GB, 4 h for targeted builds. Resume with ~76 min in a free slot after results, then
  review. X226 on the same statement has separate targets.
  Keep capacity free during heavy contention.

- X241–X246 ready for 25. See LANES and respect shared files.

- X215 at e2c9408 assembled 29 and 30 with no new open lemma or GAP. Outstanding dependencies through 23, 25, 26 and 28. Merged with X222.

- X247–X249 briefs ready for witnesses 13, 15, 16. See LANES.

- X214 explicitly PAUSED in its final message 15:22, 0d32a6c, despite
  launcher finished label. Await X214/pulse 33144452 at 1b83231 then
  resume with remaining 31 min on cores 4–5 or free block. See NOTES.
  Five slow comparisons need a new proof assignment. Referee upon
  completion. Retain main JOBS. X253 next incremental batch.

- X237 at dc1abe3 proved h1_velocities and h1_chart of 27. No new open lemma or GAP. Two other steps remain.
  Combined with X215, X222, X217, X223 at 8f0b070. Ordinary local
  incremental check passed in 3,697 s including the queue. Merged 6e19a28.
  39 and 40 proved. 29 and 30 depend on upstream lemmas.

- X241 started 2026-12-15 10:56 EST. Astra xhigh, 14-15, 5 GB, 5 h, worktree. logarithmic balances at curvature poles. Prove three end estimates of 25, including the fractional resonance.

- X219 paused at 3e8e1e5 at 13:00 after ~105 min. The ordinary
  pressure audit passed. Eight closed identities open in four modules.
  Cluster instructions in X219:swarm/X219/result.md for 7013569.
  Supersedes aa250dd. Use an isolated pressure build, 128 GB, one Lean
  thread, one calculation at a time. Include swarm/X219/cluster in the
  archive. On return resume the writer with ~195 min in a free slot
  to apply verified files and finish the two proofs, then referee.

- X241/waves registered at 13:38, e373088, two cores, 100 GiB, 90 min.
  Job 33138839 passed both roots on e373088. Log delivered. See pressure_targets.sh and X241/cluster/README.md
  on its branch. Keep the main register at integration.
- X241/third job 33138838, recorded REQ from 4af7564 and NOTE in JOBS.
  Use 98c73e7 and X241:swarm/X241/cluster/README.md,
  two cores, 32 GiB, 1 h. Writer notified and working on independent
  estimates. At integration keep main JOBS including the identical REQ.

- X244 at 538c617 proved NoEarly.order_two and Slow.estimates. No GAP or new open lemma. Integrated with X239 on c0a6f49.

- X250 at 23d91c1 proposes a direct contradiction at the fast point of
  statement 20. X224 reassigned to this implementation in its brief.
  X224 running. See X250 for the calculation and
  any correction since. Preserve frozen targets.
- X250 at 88c01ef gave initial modular evidence for a smaller cut and
  a proposed shortcut to the bounded-speed argument of 28. Passed to
  X251 and assigned to X214 via INBOX at 13:39. X214 integrated it at e6c24e8
  and reports a successful targeted build. Watch for X250 updates.
- X250 accepted at 61b343a (survey 08b56a1), merged d2d15bf. See REVIEW §§1–5 and graph proposals. Caveats sent to X224, X214, X251, X225, X240. X253 next. Keep 23 projection deferred per user.

- X239 has picked up X250's proposed cut and direct descent. The finite
  target is ready at e507cf0 with instructions in 5d77d13. X251 to own
  ShellDirectionCut.lean. On merge compare against the handoff version
  and preserve X251's extension. One shared result for 13, 20 and 27.

- X239 geometry accepted at 37c4dc4, modulo X251. Integrated with X244 at c0a6f49.
  Incremental check e9ca0be passed in 954 s. Statement 27 needs
  cut_span and h1_section. The two X244 estimates closed. Keep the algebraic exceptions in 13 and 20.

- X251/section at cddfb51, 33141005, 192 GiB 90 min, two modules and five roots. Keep main JOBS at integration.

- X251 accepted at e1c0814, no open lemma or GAP. H1 section still open in 27. Direct check PASSED on cddfb51, five roots. Preserve the private cache of 33141005. Local copy in swarm/.state/X251.artifacts, nine module hashes and output.tar.gz. Combined with X234 fda6a39 at 727d7f0, main JOBS and X251 version of ShellDirectionCut. Lake --no-build confirmed all 7205 jobs current. Incremental audit passed 15:35. Integrated 831aeff.

- X253 prepared for X250's atlas argument in 42 after review.
  X241/certificates.md on its branch identifies separate disk identities
  in 25 for dedicated certificate lanes. Check overlaps before assigning.

- X224/model 33145283 cancelled while pending. Model proved locally.
  First N coefficient X224/first 33147041 on 6ea831e cancelled while pending at writer request.

- X224 started 2026-12-15 14:36 EST. Astra xhigh, 0-1, 5 GB, 5 h, worktree. the shorter fast point argument in 20. Implement X250’s direct contradiction at the fast point in 20.

- X240 started 2026-12-16 10:58 EST, resumed on 12-13 for 252 min. Review initial measurements. Send longU and longV when ready. Preserve main JOBS.

- X234 proved witnesses 18 and 19 at badd9e5. No new admissions or GAP. Integrated at 831aeff.

- X253 at 1e187a0 proved 42 via 01 with no new admission or GAP. Integrate next batch.

- X238 started 2026-12-15 15:15 EST. Astra xhigh, 8-11, 5 GB, 5 h, worktree. the remaining ideal memberships in 27. Prove the remaining H1 section with the simplest passing checks.

- X218 started 2026-12-15 15:23 EST. Astra xhigh, 2-3, 5 GB, 5 h, worktree. the unrestricted pressure residual in 21. Prove the exact projection from the unrestricted row, with the original guards.

## Round 23

- All ten research or review lanes and their fresh referees finished. M185 was a
  brief and a short referee only. X165 has two sessions with separate reviews.
  No open R23 computations. Agent assignments and next proposals are in LANES.md.
  The R23 launch authorization is complete.
- R22 [9bf982ee] answers Question 1 for smooth full angular fillings at arbitrary
  pressure. R23 adds isolated isodynamic exceptions (M181, M186), including
  infinite transverse order. Arbitrary accumulations and intervals are separate.
  For the proof, see X165's common projection and X168's short zero-Hessian
  argument (swarm/X168/short.md, C¹⁶ variant, reviewed in X168/REVIEW.md).
  M184 and X168 give sufficient finite orders within their scopes.
- X167 answers 2.a positively in smooth MHD and 2.c negatively. A sheared QA
  pressure interval in a nonaxisymmetric filling gives same-helicity pairs for
  2.b. Loss of rotation is farther out, on a constant rational band. The field
  is nonanalytic at the join. Fixed-boundary families have arbitrary finite rank
  through one solution. M180 gives analytic-field rigidity for a shell.
  X167 checks the replacement cylinders proposed by M180's referee.
  M180's original examples were rejected.
- Two isolated tori and sheared QH are open. M183 gives partial pair exclusions.
  Its referee's stronger fibres.md requires another check. P5 closure with
  nonzero pressure slope remains open. M185's short review supersedes the
  brief's interpretation of the timed-out scans.
- X166's fourth-order vacuum bounds require the stated disk or uniform sampling
  hypotheses. Zero-transform circular QA can break arbitrarily late. On the
  numerical design question M182 and X166 found no established held-out gain
  for the frozen response score. Use 16 of 38 fresh surfaces after the HSX
  correction, 14 with the calculator's original guard.
- Preserve the numbered questions in OPEN_QUESTIONS.md and keep status notes
  concise. For publication of (N), separate the one-point vacuum theorem
  [2f15dd88] from the resonant-axis theorem [c6388bb6] and the shell and
  accumulation theorem [ff4c5d30]. The vacuum finiteness statement on compact
  subsolids needs the axis and outer boundary conditions in X140's review.
- X161 review/test_poles.py uses duplicate symbols. See X165 REVIEW_1 for
  disambiguation before reuse. Singular 4.4.1 saturation caution in HOWTO.

## Round 22

- Reviewed results in rounds/R22/RESULTS.md, RESULTS_REVIEW.md and STATUS.md.
  See X162/proof.md, X162/REVIEW.md and X164/REVIEW.md. The proof uses exact
  computer algebra and is independent of (N). X164/vacuum.md recovers (N),
  including its one-point C¹ witness version. This is distinct from Lean.
  S6 and Q5 are in rounds/R22/strategy, with corrections in strategy.tex.
- R21 single-torus examples are recorded in [99f4cd15], [a808ac75], [987793c5],
  [8f47a28f] and [d4dd018b]. Angular QS allows resonance even where a finite
  two-term coefficient fails. Exact QH at nonzero shear [6b43c62c] remains open.

## The comparator on QS.N

- Job 32790516 ended 14 Dec 00:25 EST after 35 h 50 min. Slurm OUT_OF_MEMORY,
  peak 300 GiB and three kills. No successful independent replay. Frozen
  statement match and axiom whitelist passed. No mathematical error identified.
  User notified. [Final diagnosis](../../rounds/R24/N_comparator.md) and
  [log](../../rounds/R24/cluster_out/ORCH_comparator/final_32790516.txt).
  Keep (N) unchanged. The original request was for one comparator job.
- Retained identical exports from first attempt by hard link in scratch
  out/ORCH/final/export-32790516/ with SHA256SUMS. For future investigations,
  test reduced declarations and measure kernels separately without silent mode.
  See the full log at `~/lean/final_dc8f180/comparator.txt`.
- Setup (all in the repository): `swarm/ORCH/final_tree.sh <commit> <dir>` makes the tree (lean/ without the three
  sorry lemmas, which nothing imports; `comparator.json`; the challenge `swarm/ORCH/final/Challenge.lean` as
  `QS/Challenge.lean`, the standard layout with its placeholder sorry; the user dropped the no-sorry rule since the
  comparator's axiom check covers it); `swarm/ORCH/final/run.sh <dir>`; `swarm/ORCH/final/bwrap_noclearenv.sh` as
  COMPARATOR_BWRAP (the cluster's bwrap 0.4.0 lacks --clearenv; /home is a symlink on compute nodes).
  The tree lives in the cluster's home `~/lean/final_dc8f180/` because the sandbox hides home: Mathlib's packages must
  be real files in the project (hard links from `~/lean/mathlib_base`); exports in TMPDIR `final_tmp/paranoid` on
  scratch. `cluster_rm.sh` deletes there with `home:lean/final_<name>` (the user, 12 Dec). Exclude list of the slow
  nodes: `~/lean/final_dc8f180/exclude.txt` (from the user's ORCD page `ORCD_resources.html`, gitignored).
- For publication (the user's call, not decided): the challenge in a separate library outside the default build; the
  tree without the three sorry lemmas.

## Lean state

- `QS.N` PROVED (X138's merge 17e5eca; check PASS, 105,992 declarations, standard axioms only; output in
  `rounds/R20/check_17e5eca.txt`). `QS.Bridge` proved. `sorry` only in `GenuineRows`, `Multipoles`,
  `QuadrupoleIsC2` (off `QS.N`'s tree). Register `lean/STATEMENTS.md`, check `lean/check.sh`, conventions
  `lean/README.md`.
- Boozer form (the user, 11 Dec): no Lean statement in Boozer coordinates; the user's write-up explains the
  translation Boozer form -> (B, u) pair.
- The recipes for Lean lanes (worktrees, merges, cluster-built builds, option (a) copies, name clashes): this file
  at 7373d11 (`git show 7373d11:swarm/ORCH/WORKING_MEM.md`) and `swarm/ORCH/HOWTO.md`.

- Usage outage 15 Dec 15:30 until 16 Dec 10:48. X224 (246 min), X238 (285 min) and X218 (293 min) to resume on original cores at 10:49. X241 has 57 min after Local check on bff4d6b. Keep existing untracked drafts and use the same threads. Cluster login available again. Review watcher events and all 15 results.

- X214 started 2026-12-16 10:52 EST, resumed on 4-5 for 31 min, Astra xhigh, 5 GB. Apply Pulse.verified from 33144452 and finish the handoff for the five slow comparisons in 28. No new assumptions.

- X227 paused again 10:57 with 71 min left. Corrected speed substitution 15b9395 at 8df7f0a. Await 33272449. Preserve result.md as result_2.md before next resume.

- X225 started 2026-12-16 10:52 EST, resumed on 6-7 for 132 min, Astra xhigh, 5 GB. Verify that the successful output of 33144386 covers your final revision. Finish the report and handoff, including reproducibility hazards for X254. Leave the direct replacement and relocation to X254. Do not regenerate any X209 endpoints in place.

- 16 Dec. X241/even 33144357, X214/pulse 33144452 and X225 33144386 passed. X227 33144391 type mismatch. X219 33138849 quartic OOM. See JOBS. Retain the final caches of these jobs. Removed only six superseded copies of .lake/build. X241/local 33272051, X219 unchanged retry 33272082 at 384 GiB. X224 corrected residual 33272138. X240 ten results and CPU records delivered, longer U 33272142 and V 33272146 submitted. Investigate private Bound bb4, cubic harness and quartic recursion. No mathematical conclusion from incomplete jobs. Four more superseded .lake/build copies removed, keeping all measurements. X214/applied 33272434, X227 33272449, X224/scalar 33272477. All six writers resumed 10:49–10:52.

## Cluster

- Scratch file quota interrupted seven builds at 14:57. See JOBS. No
  mathematical inference. Use retry-quota mode for X225, X227, X241/even
  to reuse previous dependencies. Keep X190 cache and logs. Follow
  actual quota via ~/orcd/.quota. X225 33144386, X227 33144391,
  X241/even 33144357, X240/pilot 33144395, X240/half 33144404,
  Bound 33144405, Full 33144407, Half 33144409. All submitted 15:01.
  These supersede the interrupted jobs. Send 33144404 early results.
  X214/pulse at 1b83231 submitted 15:02, job 33144452.
  X240/pilot interrupted then pending retry cancelled. Replaced with
  X240/repilot 33146956 at f32f1a6 after harness corrections.
  X240/before 33144784, cb34c76. X240/profiles 33145228, 40ec95c.
  Removed redundant .lake/build copies
  from four interrupted X240 runs and both attempts of 33139890 only.
  The first 12 jobs above were running at 15:06. Keep the failed
  attempts of X225 and X227 available as the retries use their caches.
  Removed 27 checkM and 11 checkX inactive cache copies, keeping sources and
  logs, current cache X190 and all active attempts.
  Retire only reproducible build caches
  of ended jobs, via cluster_rm.sh and NOTE rows.

- ORCH/cold job 33058341 at 3a42ddd passed, 1,587 s. See benchmarks.md.
  Built tree in out/ORCH/cold/run-33058341.1zOS6Eg2. Keep for M209.
  M209/mem2 completed, 17/19 passed. Two OOM at low caps. Sent all
  115 stripped logs to M209. Ignore split_8 wall time for comparisons.
  Same-node control 33059898 passed, totals in benchmarks.md. M209 has
  the 30 per-file logs in swarm/M209/scratch/paired and a note in INBOX.
  M209/fastcmp and fastone first setup failed before measurements
  (no QS.lean). Retried 33062437, 38, 40–45 on node1911 at 09:13.
  M209/fastcmp all five passed. Transferred all 78 stripped logs.
  M209/fastone 33062443 passed on node1911. 33062444–45 moved
  together to node2437 for 32 GiB, plus 16 GiB control 33066385.
  Four runs passed, logs transferred. sacct can lag by 20 minutes.
  M213/stages 33061312 on ef7444c. A, Pu, Pv passed, B deterministic
  timeout. Sent stage logs to worktree. Diagnostic 33062416 passed
  with 4 million heartbeats (232 s, 27.8 GiB). M213/full_check 33064148
  passed 3a5e111 + patch with 42.44 GiB peak. Shipped the four built
  modules and logs, exact stage hashes confirmed at 7e428fb.
  Prior requests integrated. The warm cluster cache for new integrated
  builds is out/ORCH/checkX190/run-33126660-0/project/lean-pressure.
  Keep that cache and its check.log and slurm stdout intact.
  Verified e24390a, 44 statements, 18,521 declarations. Previous cache
  33116500 was used through the X190 build.
  Stopped the duplicate local X181 check after the cluster passed.
  Use the cluster for integrated checks with pressure_merged.sh. Inspect
  the per-attempt output before recording a result. A restart is private.
  M215 replay passed locally at 1349db7. Cluster attempts 33070847 and
  33071369 stopped before the kernels due to sandbox setup. See JOBS.
  M217 witness replay 33071990 passed. pressure_replay.sh in cluster/
  has the sandbox wrapper and real Mathlib packages in a private project
  under ~/lean/final_pressure_436, one job at a time. A readiness flag
  marks the reusable packages. Check active after an interruption.
  M220/matched job 33071365 on 98bc418 passed, 20 logs and accounting sent. The per-file cgroup value is unavailable on node2409.
  Use process RSS plus sacct for the whole job.
  On scratch (`~/orcd/scratch/orch/`): `lean_X134f` (the base Lean build cache), `mhd` (the
  checkout), `mhd_m85a`, `mhd_m85c`, `final_tmp`, `out`, `gpool`, `in`. In home: `~/lean/final_dc8f180/`,
  `~/lean/mathlib_base` (home quota 195 GB, 1M files; about 65 GB, 407k used).
- Scratch's quota is a file count (about 1M). A lane's Lean cluster worktree: lean-only, its build hard-linked from
  `lean_X134f`; then make every `*.trace` and `*.setup.json` a private copy: Lake rewrites them in place, which
  corrupts shared copies.
- Job driver `swarm/ORCH/cluster/shell_job.sbatch <lane> "$cmd"` from the checkout; its exclude list (node1305,
  node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629, node2016) for every submission.
  `mit_normal` queues to 24 Dec; `mit_preemptable` allows 2 days but jobs there can be preempted and requeued. Delete there only with `swarm/ORCH/cluster_rm.sh` (`--dry-run` first; its ssh can
  drop on long deletions: then check what is left).
- The user service `swarm/ORCH/watch_round.sh` queues local and cluster events and restarts the
  worker. Use its blocking `wait 1800` and `ack` commands per HOWTO. No competing standalone watcher.

## Decisions of the user (standing)

- User, 15 Dec 12:19. Separate large generated files from the conceptual
  proofs. Prefer `lean-pressure/QS/Data/` for all bulky generated content.
  No line-count target. For new work do this at the generator when practical.
  Existing files in order 23, 13, 14 per X252 and decision above. Move closed tables and generated checks,
  leave short applications in Proofs. Regenerate imports and register rows.
  Data must have no unfinished dependencies. Keep all frozen hashes intact.

- User, 15 Dec 08:18–13:16. The public deliverable accompanies a short
  paper and website. Assume one full verification per reader on an
  academic cluster. A few hundred GB per job is acceptable. Local caps
  are for scheduling only. No memory optimization threshold. Only
  consider memory work if there is a real obstacle on the cluster.
- Keep enough structure for a fresh agent to trace a mathematical claim
  through the named lemmas and explain the details. Human readers have
  the paper, 44 companions and dependency map. Avoid costly polishing
  of individual tactic scripts. For each large calculation put a named
  mathematical lemma in Proofs and link its inputs, identity and use to
  the check in Data and the generator in gen/. See lean-pressure/README.md.
- User, Dec 15 14:49. The simplest version that passes. Optimize
  only when a real obstacle appears. Overrides earlier advice about
  speed gains. Try the direct identity on the cluster before splitting
  over local memory limits. A few hundred GB is fine. File size and
  mathematical structure are separate from the size of a kernel step.

- User, 14 Dec 19:41. Use only Astra xhigh from now on. This supersedes all
  former Opus and Fable assignments. No new Claude turns or retries.
  X187–190 replace the unlaunched M258–261 briefs. Use pressure_lane.sh
  with the proof heading and an X ID. Review using pressure_proof_review.sh
  when required. See HOWTO. The last Opus turns M250 and M253–257 were
  asked to wrap up. The main .stop flags prevent any Claude restart.
  All six Opus processes ended. M250 and M253 concluded their current
  turns, were reviewed and merged. The four handoffs X191–194 were integrated.

- User, 14 Dec 07:42. Up to six parallel agents, superseding the four
  in rules/ORCH.md. Keep the user's rules files intact. Use 0-1, 2-3,
  4-7, 8-11, 12-13, 14-15 for six lanes. Cores 16-19 remain for ORCH.
  Large tests go to the cluster. Use check_lane_slot.sh at launch.
- While the user requests monitoring, keep the turn open. Block on local events to
  avoid model calls during idle waits. The service buffers events between turns.
- Astra orchestrator (the user, 12 Dec). Use Astra (Codex, `gpt-6.3-astra`) with xhigh by default, including
  reviewers. The user requested a tested `swarm/ORCH/claude_lane.sh` for M lanes. Use Claude when requested.
  X140 used Persistent as a trial. Direct Codex subagents are fine. Research and tooling lanes get a brief
  writer. Lean briefs do not.
- Always queue a fresh Astra xhigh referee at lane completion. Use `swarm/ORCH/launch_research.sh` for new
  main-checkout research lanes. See HOWTO for other launches and resumes.
- Standing user authorization, 13 Dec 2026. Freeze faithful Lean statements
  and their reviewed definitions after the required checks, including the
  SHA-256 register update, without asking for a separate go. This applies
  across projects and rounds. Reopening an already frozen careful row is
  a separate decision under rules/ORCH.md.
- Memory shares follow what is free (`free -m`); `swarm.slice` caps all runs at about 9 GB together. Checks over
  about 8 GB go to the cluster.
- Codex lane prompts say only what the lane's rules do not. Watch the Codex usage: on 11 Dec the account hit its
  limit (lanes end with rc 1, `usage_limit_exceeded` in `swarm/.state/codex_<ID>.jsonl`); the user can reset it.
- Lean proofs need not be graded evidence in the graph (12 Dec). PDFs are never committed (except R21's strategy PDF,
  at the user's request). `pre-squash-swarm` is never pushed. No new certificates through M152's or M155's Python
  checkers. (T0) parked as M166-a.

## Notes

- Edit `swarm/sw` and any script agents run atomically (write a new file, `mv` it over).
- Take every time from `date` or git. Record a thing before saying it is recorded. Commit named paths only.
- Next free IDs: X255 (Astra), M262 (Claude, on hold), S7 (strategy agents), Q6 (checking agents).
