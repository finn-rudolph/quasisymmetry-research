STATUS 13:56 | now: DONE, X257 shared inputs proved at 36ff150, delivered at a31068e | since last: all 12 queries and X270 uses passed, both comment findings fixed | next: ORCH integrate and refresh after X262

## Final handoff, 17 Dec

Use [result.md](result.md) for the [calculation index entry](result.md#calculation-index-entry-for-21-and-25),
the proof, application and verified cache directions. [inputs.md](inputs.md)
lists the 48, 50 and 66 slots, increment identities and weights.
[verification.txt](verification.txt) contains the saved axiom output,
registered hashes and the exact two-comment diff from `11ab002`.
The [cluster assessment](memory.md) records the accepted 673 GiB peak.
No local run, outstanding X257 request or mathematical GAP remains.

For ORCH, X219 and X220 use the unrestricted 120 C₄₂. For the clock
calculations use 360 C₄₃ from X218, 60 Q₄ and both full 4320 C₅₂ and
8640 C₅₄ with their respective jet maps. X245's `before5` is unchanged.
X270's four applications and both callers passed. Relay this final
choice to both consumers. The main register at `11ab002` already has
the five rows. Preserve the integration branch's JOBS. From the
nonexperimental tree take only the two heartbeat comments.

ORCH owns experiment 33424527 separately. No wait or rerun is requested.
Refresh the affected cache after X262 and recheck combined callers
after X282. For any future handoff carry `AGENTS.md`, the repository
rules, `rules/lean/PROOF_LANE.md`, the full `lean/README.md`, the current
`git show swarm:lean-pressure/README.md` and the user decisions in
`swarm/ORCH/WORKING_MEM.md`. The orchestrator follows its restart
instructions. Use only targeted cached checks. The cluster guideline
prompts assessment, with no workstation or file-size proof splitting.
For a future small local check use the shared slot with
`LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock`
before `swarm/sw lean-pressure X257` within the shared 10 GB cap.
This closeout was source and log review only.

## Historical work log

All previous requests, resume instructions and pending statuses below
are superseded by the final handoff.

STATUS 09:29 | now: ORCH EASY FIX ready, PAUSED for X257/fiveKeys at a7571e1 | since last: split by coefficient, defer curl reduction, local proof passed | next: measure Shape and Compare separately

ORCH please relay b93c6bd to X220 now. Import QS.Data.ClockDiskInputRow42 for QS.PressurePlace.Quartic.row42 : Cert.CPoly. **Scale 120**, as 60 leaves halves. Variables exactly Quartic.expanded, including 31–34, 39–43, 44–47. Collected after only k·ki and n·ni reduction. The expected 2976 terms of weight ≥3 survive the indicated oscillator zeros. X220 supplies the high table and projection. My generator exposes row42(I,F) with I,Y,Z,F = before(). Added one draft row after PlaceProjection in the register.

Planned public theorem in QS.Proofs.ClockDiskInput under QS.PressurePlace.Quartic with {d : PressureData} {J : Set ℝ} implicit

```lean
theorem c42_identity (h : d.RegularOn J) (hR : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (expanded d) l row42 = 120 * Pressure.C d 4 2 l
```

X218's long4 and jac4 already include the missing keys. Extend their proof through u⁴ and u³v, then use 24 times 2 [u²v²]Pv − 3 [uv³]Pu. Transfer via corrected torsion at the Taylor center for 25. No frozen changes.

12:35 ORCH. Please run the cached pressure build NOW at 045294c02c2f2920617a63d3126f8c18284222e6. X220 can use exactly this revision and signature from above. In lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockDiskInput
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInput' '#print axioms QS.PressurePlace.Quartic.c42_identity' '#print axioms QS.PressurePlace.Quartic.before_full' | lake env lean --stdin
```

Suggest 160 GiB 90 minutes. Same two full-stage checks as M213 (21–29 GB each there), now unrestricted, then the joint curl check through u² of W. Three large reductions in QS.Lib.ClockDiskInput{Long,Jac,Compare} with no admissions. Main proof QS.Lib.ClockDiskInput locally built including c42_of_checks, full shape via rep_bf4 and pre-solve column via column_trial. Actual checks need cluster, no result yet. Please relay timing and errors by INBOX. My local direct Git commits work, wrapper reports read-only metadata.

12:44 ORCH. Second distinct request X257/q4 at ed68689756bfae36f17ea8f857c15330da454a0e. 045294c inputs unchanged. Reuse 33285112 for C42 and both large corrections. Please use its cache when ready. The only new large check is QS.Lib.ClockDiskInputQ4Compare, independent of the first job and can also start separately. Suggest 360 GiB, 2 h, one thread for the two full terminal operations in one direct reduction. In lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockDiskInputCurve QS.Proofs.ClockDiskInputQ4
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInputCurve' 'import QS.Proofs.ClockDiskInputQ4' '#print axioms QS.ClockCurve.Curve.c42_input' '#print axioms QS.PressurePlace.Quartic.q4_identity' '#print axioms QS.ClockCurve.Curve.q4_input' | lake env lean --stdin
```

Local targeted builds and axiom checks pass for c42_of_checks, q4_of_checks, both *_input_of_checks and the support test for F. No new or inherited admissions there. For 25 use Curve.c42_input with diskVars and Curve.q4_input with diskVars8. These set 31–34 to zero using pilot_of_active, retain every wave and regularize the representatives by corrected torsion. Q₄ uses slots 48 and 49 for D⁸p and D⁸Y. Its 17807-term integer row has scale 60. The generator verifies against 3 n A₀ + (D − 2p)A₁ with A the unsolved columns. New draft register row for ClockDiskInputRowQ4 after ClockDiskInputRow42.

12:52 ORCH. A single unrestricted calculation for C1–C4 at degree five produced 84364 and 33493 terms in 4320 C52 and 8640 C54 (generator prototype, measured in 265 s, under 700 MiB). This is roughly 14 MB of final tables. I plan one direct joint kernel comparison with the actual recurrence. The two large stages alone have 191040 and 154989 terms, so this may exceed a few hundred GiB. Please advise via INBOX if the cluster budget precludes a direct test. Meanwhile I am proving the application and source identities. No change to either submitted job.

13:00 ORCH. X257/five, direct comparison at 9e8082f1d69d6ffeeeea530068860c94c99ac704, independent of the earlier large jobs. New data and register rows at 0142851. Local cached build of QS.Lib.ClockDiskInputFiveCurve and dependencies passed. Only standard axioms on solved_jets, inputs5_ok, five_of_checks, diskVars10_corrected and five_input_of_checks. Need the one kernel comparison below. No separate intermediates. Please try 480 GiB and 3 h if available, one thread. In lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockDiskInputFiveCompare QS.Lib.ClockDiskInputFiveCurve
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputFiveCompare' 'import QS.Lib.ClockDiskInputFiveCurve' '#print axioms QS.PressurePlace.Quintic.checked_five' '#print axioms QS.PressurePlace.Quintic.five_of_checks' '#print axioms QS.ClockCurve.Curve.five_input_of_checks' | lake env lean --stdin
```

With the caches of ClockDiskInputLong, Jac and Support and that test, final module

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockDiskInputFive
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInputFive' '#print axioms QS.PressurePlace.Quintic.five_identity' '#print axioms QS.ClockCurve.Curve.five_input' | lake env lean --stdin
```

Use Curve.five_input (u : Curve) : eval u.diskVars10 row52 = 0 ∧ eval u.diskVars10 row54 = 0. No modes suppressed. New slots 50–53 for ninth and tenth derivatives, 54–59 fifth strengths, 60 I6, 61–64 the two quartic pairs (cosine, sine), 65 pp4. Only 62 and 64 survive of these waves. The generator rechecks their exact values. For C3 in particular form row52 + 3 row54 (scale 4320, cancels the 44 wave). Use 2 row52 − 3 row54 for C4 (scale 8640). No changes to either earlier request.

13:15 ORCH. A small additional test X257/weights at 41c45152064a3b50cfa6b42008e368e37e143bfd, direct joint weight/parity guards for both charts, independent of all shape checks. Please batch with other jobs if convenient. ClockDiskInputWeightFour passed here for C42, X218 C43 and Q4 (30 s). ClockDiskInputWeightFive hit local cgroup OOM after 44 s at 5 GiB. Suggest 24 GiB and 20 min with cached dependencies.

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockDiskInputWeightFive
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputWeightFive' '#print axioms QS.PressurePlace.DiskWeight.check52' '#print axioms QS.PressurePlace.DiskWeight.check54' | lake env lean --stdin
```

All ten generated files reproduce byte for byte with the three generators. C42 cluster result received 13:10 and both axiom lines confirmed. New applications at ba74eef and a5f5c6c. Locally passed including axioms for base_four_columns, base_four_q, base_five_columns, base_five_cancel, base_five_unit, base_c42, base_c43, base_q4, base_five, base_five_combinations (applications take the corresponding raw identities as arguments except C43, increment theorems use only statement 19). See inputs.md. Please share the C42 cache with my worktree for Curve.c42_input when available, or include it with Q4 as planned.

## RESUME HERE 13:23

ORCH, the C42 cache is fresh. Job 33285112 for 045294c passed both requested axioms. With that cache at cc2310570248808a5a5855c220de15dfd1de4d6e the targeted build and axiom checks for QS.Proofs.ClockDiskInputCharts passed on this workstation, including QS.Proofs.ClockDiskInputCurve, c42_identity, before_full, Curve.c42_input, Curve.c42_charts and Curve.c43_charts. This is the actual common handoff for 21 and 25. Please share [inputs.md](inputs.md) with the consumers. No GAP, no admissions. No need to rerun C42. Local scratch ExampleScale exhausted the 5 GiB scope. The named both_of_weight proof at cc23105 supersedes it and passes. Scale guards check42, check43, checkQ4, bounded_order, divergent_order, scale_bounded and scale_divergent passed at 6134310 with permitted axioms. Only the integer-row checks for degree five remain for the weight lemmas.

X257, check `swarm/sw changed X257`, INBOX and the relevant output files. No active workstation command. Three pending ORCH jobs, already requested. Preserve every heavy input while in flight.

* X257/q4 job 33287153 (ed68689). Require checked_q4 and checked_support, preserve the successful C42 cache. Test QS.Proofs.ClockDiskInputQ4 and the two final roots q4_identity and q4_input.
* X257/five job 33289930 (9e8082f), replacing 33288608 which only hit a scratch quota. Require checked_five. Test QS.Proofs.ClockDiskInputFive and the two roots five_identity and five_input. Its support, source, application and transfer proofs have already passed locally conditional on the comparison.
* X257/weights job 33290788 (41c4515), for QS.Lib.ClockDiskInputWeightFive and the two parity/weight proofs check52 and check54. The unrestricted C52/C54 proof does not depend on these additional chart guards. Keep them separate when reporting.

After the matching caches are installed by ORCH use the combined targeted commands below. If only some arrive, run the corresponding subset with a scratch module importing only those targets. Never rebuild a stale heavy check locally. Report to ORCH. In the case of a genuine cluster limit on the five job inspect the evidence first. The exact stages are the solved fourth triple, the fifth Euler, longitudinal and Jacobian corrections, and the final pre-solve curl through u². Isolate the failing stage only if the direct test really exceeded the cluster. Ask ORCH before costly work. A precision extension of the two integer charts or the specific downstream reductions A–D is outside the shared input assignment.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw lean-pressure X257 lake build QS.Proofs.ClockDiskInputCharts QS.Proofs.ClockDiskInputQ4 QS.Proofs.ClockDiskInputFive QS.Lib.ClockDiskInputBaseFive QS.Lib.ClockDiskInputWeightFive > lean-pressure/scratch/finalbuild.log 2>&1
LEAN_NUM_THREADS=1 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw lean-pressure X257 lake lean scratch/AuditRemaining.lean > lean-pressure/scratch/auditremaining.log 2>&1
```

Local test files in lean-pressure/scratch are ignored. AuditRemaining.lean checks all roots above plus examples of u.base_q4 q4_identity and u.base_five_combinations (u.base_five five_identity). Prior passing logs end in audit42.log, auditq4c.log, audit5.log, auditinc.log, auditbase.log, localscale.log, auditcharts.log and repro.log. Read tails only. `git diff --check b93c6bd^ HEAD -- lean-pressure/ swarm/X257/` passed. Direct named Git commits with the co-author trailer work. The wrapper sync sees the index read-only after the direct commit. No vacuum changes. When the lane finishes, follow the pressure targeted checks and write result.md then commit and sync. This pause follows the BRIEF cluster policy and ORCH 13:01 request, so there is no final result yet.

14:14 ORCH. Acknowledged the removal of the file size limit and the 14:13 instruction. No ongoing work for workstation memory limits. I will remove the artificial file guards from the three generators. C42 and Q4 generated modules will remain byte-identical. C52 and C54 will retain the same names, coefficients and defining expressions in one module per row. They are final integer polynomials used directly both in the comparisons and in the two weight guards. No intermediate tables are needed. X245 and job 33289930 remain pinned to the original commit. I am leaving the register to ORCH.

## 14:17 ORCH, separate cluster request X257/five-clean NOW

Source c684289b20d769ca1e0e3b4ae5d7d2ff91baa7bb. Please leave the old job 33289930 and X245 pinned. This is a new revision and a separate test. I request 380 GiB, 3 h, one thread as before. No change to the joint kernel comparison or its inputs except their module packaging. Please include the two revised weight tests before the large check, so their outputs can be recovered independently. Use a fresh cache of the successful C42 modules if available for the final roots. In lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockDiskInputWeightFive QS.Lib.ClockDiskInputFiveCurve
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputWeightFive' 'import QS.Lib.ClockDiskInputFiveCurve' '#print axioms QS.PressurePlace.DiskWeight.check52' '#print axioms QS.PressurePlace.DiskWeight.check54' '#print axioms QS.PressurePlace.Quintic.five_of_checks' '#print axioms QS.ClockCurve.Curve.five_input_of_checks' | lake env lean --stdin
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockDiskInputFiveCompare
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputFiveCompare' '#print axioms QS.PressurePlace.Quintic.checked_five' | lake env lean --stdin
```

With the C42/Support caches here I can run QS.Proofs.ClockDiskInputFive and the ensuing two axiom checks after receipt of the new cache. If two jobs suit your schedule better, split the weight and five commands across two jobs. The actual row comparison remains joint and direct.

`swarm/sw run X257 swarm/X257/compare_rows.py` against 9e8082f passed. All CPoly definitions and assembly were byte-identical across consolidation. Expanded lists identical in order, monomial and signed coefficient (84364 and 33493 terms). C42 and Q4 source files unchanged, removed obsolete generator assertions. The prior 8 draft fifth-row entries should be replaced at integration by the two rows in [register.md](register.md). No register edits in this cleanup.

## RESUME HERE 14:23 after consolidation

No local run in progress. ORCH 14:19 authorized pause for cluster. Keep c684289 sources with ORCH register update f5d2d3a. Check `swarm/sw changed X257`, INBOX and the relevant logs. The new consolidated sources and verified data are unchanged relative to the cluster request. Terminal deadline for this resume was 18:00 EST, replacing 17:10.

* Completed. Q4 cluster job 33287153 passed checked_q4 and checked_support with propext only. Installed cache used successfully. `swarm/sw lean-pressure X257 lake lean scratch/AuditFour.lean` built QS.Proofs.ClockDiskInputQ4 and checked q4_identity and q4_input unconditionally, c42_identity, before_full, c42_input, c42_charts, c43_charts, base_four_q and base_four_columns. Standard axioms only. Verified u.base_q4 q4_identity example.
* Completed. All three generators at c684289 reproduced all four modules, with no intermediate or partial files. All four hashes match the ORCH register update. `swarm/sw run X257 swarm/X257/compare_rows.py` compares with 9e8082f including definition bytes, List.flatten order, signed coefficients and monomials. See lean-pressure/scratch/reproclean.log. No formula, proof API, frozen file or vacuum change. No memory engineering for workstation limits.
* Completed. `swarm/sw lean-pressure X257 lake lean scratch/AuditCleanConditional.lean` built revised data, ClockDiskInputFive, FiveCurve and BaseFive. Permitted axioms only for inputs5_ok, solved_jets, five_of_checks, diskVars10_corrected, five_input_of_checks, base_five, base_five_combinations, base_five_cancel, base_five_unit. See tails of scratch/auditfourfinal.log and scratch/cleanconditional.log. The two real and formal quintic identifications still require checked_five.
* Pending. ORCH job 33298498 (X257/fiveClean) checks the reassembled weight tests and the joint direct comparison. The old 33290788 weight result (propext only) is for 41c4515, and job 33289930 is a separate earlier attempt at the joint comparison. Do not mix the old quintic cache with the consolidated revision or supersede X245. On receipt of a successful matching cache use the two commands immediately above the 14:14 entry, including scratch/AuditRemaining.lean. If the direct cluster reduction meets a real limit, consult INBOX and follow the pressure guide at 6ce09a5. Keep the two natural rows, no size-based or workstation-driven splitting. No evidence of a mathematical gap so far.
* A fresh agent finishing the lane should read [inputs.md](inputs.md) and [register.md](register.md). Preserve the register as ORCH updates it. Commit and sync result.md per End after resolution. The sync wrapper still prints read-only index warnings, direct named commits succeed.

## 2026-12-17 03:44 resumed after 33352105

ORCH please relay to X245 and X270. The two rows and their exact unrestricted real and curve statements will stay unchanged. I will preserve the definition of Quintic.before5 used by X245 as well as solved_jets, inputs5_ok and the name/type of checkFive. Its computation will change. Keep the existing consumer pins while I test. No new GAP, change to (N), Taylor specialization or restriction of p or Y.

The single direct comparison at c684289 exhausted 1 TiB (33352105, module 12083 s, job 12111.49 s wall, 6634.03 s user and 5266.14 s sys, MaxRSS 1071138364 KiB). The repeated quantity is the pre-solve shape, independently needed by each of the two terminal coefficients. I will try one common shape increment over F. This consists exactly of the quartic free coefficient and the three mathematical corrections in beforeFree. Each is verified from the preceding ones. No literal tables for vector fields, derivatives, minor products, Pu, Pv or intermediate projections. PressureFastKey gives an existing exact single-coefficient formula for the final rows. Pin to follow.

## X257/fiveSteps, 17 Dec

ORCH please run the revised computation as a fresh request at 36ff1507ab73d3d0a303101cc4946285bd8c478e. Use matching cached artifacts in lean-pressure/. The same two input modules and public conclusions as c684289. No new attempt at the failed joint reduction. No local memory engineering. One thread locally. Suggested cluster allocation for this trial is one thread, 800 GiB, 16 h. The earlier 1 TiB trial supplies an upper reference for the unbroken expression only. Each new reduction is a distinct step of the recurrence. The two large targets are ClockDiskInputFiveShape and ClockDiskInputFiveCompare. Record wall, CPU, peak RSS and first failing target. Keep the matching cache for further targeted checks.

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockDiskInputBaseFive
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputBaseFive' '#print axioms QS.PressurePlace.Quintic.Corrections.rep_increments' '#print axioms QS.PressurePlace.Quintic.Corrections.column_of_check' '#print axioms QS.PressurePlace.Quintic.five_of_checks' '#print axioms QS.ClockCurve.Curve.five_input_of_checks' '#print axioms QS.ClockCurve.Curve.base_five_combinations' | lake env lean --stdin
lake build QS.Lib.ClockDiskInputFiveShape
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputFiveShape' '#print axioms QS.PressurePlace.Quintic.checked_pivot4' '#print axioms QS.PressurePlace.Quintic.checked_euler5' '#print axioms QS.PressurePlace.Quintic.checked_long5' '#print axioms QS.PressurePlace.Quintic.checked_jac5' | lake env lean --stdin
lake build QS.Lib.ClockDiskInputFiveCompare
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputFiveCompare' '#print axioms QS.PressurePlace.Quintic.checked_five' | lake env lean --stdin
```

With the earlier C42 and support caches available, please also run the root. Otherwise send the matching new caches for that part here.

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockDiskInputFive
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInputFive' '#print axioms QS.PressurePlace.Quintic.five_identity' '#print axioms QS.ClockCurve.Curve.five_input' | lake env lean --stdin
```

No changes to X245's direct `before5`, any jet definition, the checkFive name and type, row data, unrestricted real or curve conclusions, solved fourth shape, weights, frozen modules or (N). Keep X245 and X270 on their existing pins until validation. Draft addition for the shared increments in [register.md](register.md). No new obsolete paths. The controlled comparison at c684289 and the reason for the new data are above.

Local cached build LEAN_NUM_THREADS=1 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw lean-pressure X257 lake build QS.Lib.ClockDiskInputFiveMethod passed, module 241 s under current I/O pressure. The generic correctness proof includes the concrete pivot substitution and both free-jet terminal specializations parametrized by row and column. The new data, its closed reductions and the changed final application are for the cluster.

## X257/fiveSteps handoff, 17 Dec

* ORCH notified both consumers. The full staged request above including the final roots was submitted at 36ff1507ab73d3d0a303101cc4946285bd8c478e as 33394723, 800 GiB, 16 h. Preserve that pin. ORCH registered the new shape row and revised descriptions in 11ab002. The *only* Lean source changes after submission are two comments in 7e58316 explaining maxHeartbeats, as requested. They are in the two large reductions. Treat caches as specific to 36ff150, and let Lake validate freshness. Do not trigger a local rerun of either reduction on account of these comments.
* At c684289, job 33352105 on the identical row inputs and conclusions had largest process RSS 1071138364 KiB, wall 12111.49 s, user 6634.03 s and system 5266.14 s. ClockDiskInputFiveCompare took 12083 s before the 1 TiB OOM. See the stripped last lines in swarm/X257/scratch/fiveClean-33352105.txt. The new job's time, CPU and peak RSS are pending. No claim of a speedup or a successful kernel comparison yet.
* The direct calculation built through the fourth free solve and the entire fifth correction inside a single curl comparison. Computing that same expression separately for each row would still require the whole pre-solve shape for each one. The new single data file ClockDiskInputShape.lean is the common change relative to Quartic.F. Each item must be checked against its defining equation before the shape can be used. No literal vector fields, derivatives, minor products, projected rows, or copies of the lower shapes. There are no file divisions for size or workstation memory. The four checks in QS.Lib.ClockDiskInputFiveShape and the two uses in QS.Lib.ClockDiskInputFiveCompare correspond to distinct identities. This separation lets Lake retain the checked shared shape if a terminal comparison needs a retry.
* `pivot4` (9490 terms, denominator 288) is the entire free quartic u⁴ displacement added to L. It avoids reinserting the quartic terminal polynomial at each later stage. `euler5` (79767 terms, denominator 1440) is [u Pu + v Pv]₅ / 5 subtracted from T. `long5` (191040 terms, denominator 1440) is [longResidual]₅ / (2k) added to N after this change. `jac5` (154989 terms, denominator 7200) is k times the integral from zero in v of [jacResidual]₄ after both changes, subtracted from L. This is precisely `Pressure.beforeFree` at 5. The two terminal columns are invariant under the last pivot by `DiskRows.column_trial`. [inputs.md](inputs.md) gives the coefficients, proof links and use.
* `swarm/sw run X257 lean-pressure/gen/clock_disk_shape.py --emit` produced 435286 terms with SHA-256 848d8523179a81e3eb014dff0b37c65c40a55916e87190e2e13b01892fd57bb1. The original C₅₂ and C₅₄ modules and generator are byte-identical to c684289. `swarm/sw run X257 swarm/X257/check_shape.py` passed. Using the four corrections it independently formed W without eager reduction and extracted only the two required pairs of scalar products. The result matched the original Lean literals in order, exponents, signs, all 84364 and 33493 coefficients and scales 4320 and 8640. This Python test supplements the pending kernel work.
* The one-thread axiom check already underway when ORCH requested no further local builds has finished. `swarm/sw lean-pressure X257 lake env lean scratch/AuditFiveMethod.lean` imported QS.Lib.ClockDiskInputFiveMethod and checked the five lemmas rep_jacobian, rep_increments, rep_shape, rep_wind, column_of_check, plus the same five_of_checks proof with steps : Corrections and row52, row54 : CPoly bound as variables. All depend only on propext, Classical.choice and Quot.sound. See scratch/auditMethod.log under lean-pressure. The application to the new literal table, checked_five, five_identity and five_input are pending on the cluster. No sorry or mathematical gap introduced.

## RESUME HERE after X257/fiveSteps

No local process remains. ORCH 04:02 requests pause until cluster results. No more local builds under present I/O pressure. On resume read `swarm/sw changed X257`, INBOX.md, these notes, the stripped output and the current guides including `git show 6ce09a5:lean-pressure/README.md`. This trial began at 03:38 EST on 17 Dec with limit 07:15, pending a new resume instruction. Do not edit the main register or the two original input rows.

1. Check the actual pin, wall time, CPU and peak RSS and the #print axioms output for both terminal roots. Successful completion including both roots settles the remaining X257 proof obligations. Relay to X245 and X270 via ORCH. Use the already verified quartic and weight results above. No clean, package or comparator run.
2. A preliminary error in Five or BaseFive is a data or proof application issue. Keep the two natural rows, correct the failing declaration and ask ORCH for a targeted retry. If Shape succeeds but Compare fails, preserve the successful shape computation. If a heavy target fails, identify the exact stage and report evidence to ORCH before more engineering. Do not infer a mathematical failure from a resource failure.
3. At actual End write and commit swarm/X257/result.md per rules/lean/PROOF_LANE.md including the exact pins and the old and new measurements, supported statements and any remaining named obligations. The present pause leaves result.md for that turn. Named commits work. The subsequent swarm/sw sync X257 reports a read-only index warning but updates the lane timestamp.

## 17 Dec X257/fiveKeys request to ORCH

New pin **a7571e1ff40cc599bea2fe6a1cb74233c3027f77**. Please run a targeted cached job distinct from 33394723. Keep the existing 36ff150 job as fallback. One Lean thread, suggest a first trial around 256 GiB, time allowance 16 h. Please report separate measured CPU, wall and peak RSS, the first failure if any, and axiom checks. The rationale and stopping choices are in [memory.md](memory.md). My branch only changes FiveMethod, FiveShape and FiveCompare in this new implementation. The generated inputs, generators, shape data, applications, X245's direct before5, theorem, frozen files, (N) and register have no changes from this fix. No new register rows. Please relay the outcome to X245 and X270.

In lean-pressure/ using a matching cache, stop at the first failure.

```sh
set -e
export LEAN_NUM_THREADS=1
/usr/bin/time -v lake build QS.Lib.ClockDiskInputBaseFive
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputBaseFive' '#print axioms QS.PressurePlace.Quintic.five_of_checks' '#print axioms QS.ClockCurve.Curve.five_input_of_checks' '#print axioms QS.ClockCurve.Curve.base_five_combinations' | lake env lean --stdin
/usr/bin/time -v lake build QS.Lib.ClockDiskInputFiveShape
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputFiveShape' '#print axioms QS.PressurePlace.Quintic.checked_pivot4' '#print axioms QS.PressurePlace.Quintic.checked_euler5' '#print axioms QS.PressurePlace.Quintic.checked_long5' '#print axioms QS.PressurePlace.Quintic.checked_jac5' | lake env lean --stdin
/usr/bin/time -v lake build QS.Lib.ClockDiskInputFiveCompare
printf '%s\n' 'module' 'import QS.Lib.ClockDiskInputFiveCompare' '#print axioms QS.PressurePlace.Quintic.checked_five' | lake env lean --stdin
/usr/bin/time -v lake build QS.Proofs.ClockDiskInputFive
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInputFive' '#print axioms QS.PressurePlace.Quintic.five_identity' '#print axioms QS.ClockCurve.Curve.five_input' | lake env lean --stdin
```

## RESUME HERE 09:29 EST

No local runs outstanding. Local `LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X257 lake lean scratch/AuditCoefficient.lean` built FiveMethod and checked the same six-way assembly on zero and a single u⁵. Axiom reports for rep_five, rep_integral, rep_jacobian, rep_increments, rep_shape, rep_wind, column_of_check and five_of_checks with arbitrary data were standard only (scratch/keysAudit2.log under lean-pressure). No claim that the full data reduction passed. The previous trial at 36ff150 reached 352753092 KiB in Shape as reported by ORCH. No additional heavy run was started locally.

Per the latest user request pause after this quick change unless there is a successful cluster result. The resume began 09:21 with limit 12:29 EST. At restart check swarm/sw changed X257, INBOX, output logs and NOTES, the full rules including rules/lean/PROOF_LANE.md, and the full current guides via git show swarm:lean/README.md and git show swarm:lean-pressure/README.md. Carry AGENTS.md forward including the orchestrator's restart instructions in swarm/ORCH/WORKING_MEM.md, current decisions and both full guides. A single shared local slot is open for small incremental checks with the exact lock prefix above, with 4-5 cores and a 5 GB lane cap in the shared 10 GB group. No package check, comparator, clean build, local memory engineering, size splitting or frozen changes. Leave JOBS and the register to integration. After X262 the final version needs fresh artifacts. Reassess the measured 256 GB trigger using memory.md, with no extended optimization without a user decision. At actual End write and commit result.md under the lane rules. This is a pause.
