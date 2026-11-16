# X33 working memory

Status: locally finished at a computational impasse; see result.md. Exact
rank and reduction proofs are complete. The requested full stage10 decision
remains open. All local runs have ended. ORCH confirmed submission of the
two priority offL cluster generators; no outcome was recorded as of
2026-11-15 23:56EST. Complementary low-core inputs at both primes are ready.

## Scope and decisions

- Work only in this directory; Python through `swarm/sw run X33`; one heavy
  computation at a time, at most 4 GB. No network/packages. Root alone syncs.
- Target is X24's generic rational fixed second jet, chart29 of Z5, stage10.
  A finite-stage zero would not itself be a field or toroidal equilibrium.
- First implementation route: constant-pivot symbol elimination at successive
  levels, exploiting the fixed second jet before considering large rational
  769-minor Schur expansion. Preserve a lifted polynomial model as a safe
  alternative to expanded rational numerators.
- Audit already notes: X24 retained minor refers to original inverse-series
  E1,Q rows, not cleared F E1,F Q. Chart29 itself has only constant pivots,
  denominator lcm 480. Genuine guards are W and selected high-block minor;
  F0=1,C0=2,G0=2,|dp0|^2=1,H:H=34 are fixed nonzero constants.
- A unit ideal after arbitrary random sections is only a dimension probe;
  without genericity justification it is not a global dimension bound.

## Delegation

- `audit`: independent guards/elimination audit, writing audit_reduction.md.
- `structure`: transfer/weight reduction analysis, writing structure.md.
  Neither runs heavy computations; neither syncs or writes outside X33.

## Next

1. ORCH owns the external cluster computations and their later interpretation.
2. If a full offL unit ideal is obtained at both primes, report it at CLAIM
   level for characteristic zero; retain hashes and seek a Q certificate.
3. If nonunit, analyze components and X24's named minors before claiming
   a point in its specific chart. Restore finite pressure-tail freedoms
   before attempting stage11; the stage10 gauges are not justified there.
4. Do not repeat the bounded local failures recorded below without new evidence.

## Round 1 implementation (active)

- `model.py`: division-free coefficient equations, exact constant symbol
  row-reduction, constant-coefficient substitutions and optional linear span
  reduction. Imports M19 ordering only; never writes into another lane.
- Initial stage7 run at32003 passed the chart's low equations identically;
  stage6 leaves1 equation after5 constant substitutions, stage7 leaves3
  equations after8 further constant substitutions. This is a model-size
  observation, not a solvability decision. Log `runs/initial_p32003.txt`.
- Independent code/circuit validation delegated, not yet complete.
- Full unrestricted-elimination export hit4GB at stage9 after a valid
  stage8 checkpoint (9 equations,24 active variables, degree7). No solve;
  process ended134, not evidence for or against solutions.

## Round 2 structural reduction and safer export

- Written proof `structure.md`: constant symbol and first-transfer pivots give
  a45-variable/45-equation degree<=7 lift of the entire fixed-second-jet
  stage10 locus. Two finite pressure-tail gauges c6=c7=0 reduce to43
  variables, with19 jointly affine. This is an algebraic reduction, no
  existence or exclusion decision. It covers the determinant-zero strata
  too, so W-saturated exclusion would be stronger than X24's Delta chart.
- `audit_reduction.md` independently checks constant guards, minor row
  convention, compact obstruction zero-set equivalence, tail gauges, and
  limitations of random dimension probes. W=216-8*k3_6+16*k3_7;
  Hnum:Hnum=544. Primes17,43 require special caution;32003/32009 are safe
  for the displayed constant guards/transfer factor.
- Compact exporter keeps only M19's complete Ccal conditions and eliminates
  only the newest previous-level parameters. Underlying set equivalence
  is inductive on earlier zero loci; no off-shell Phi identity is claimed.
- First compact full run completed stage9 (26 equations,37 active,
  degree6,103985 terms), then hit4GB at stage10. All local runs so far
  ended. A third full run with polynomial-context compression is active,
  300s/4GB, `runs/compressed_p32003.txt`.
- `validate.py` independent parser/circuit/M19 checks prepared, pending run.
  Next: validate, run restricted slices, prepare cluster generator/solves.

## Round 3: validated slice and cluster handoff

- All full local generation attempts have ended: compressed variant also
  exceeded4GB at stage10. It completed stage9. No full-stage10 solve yet.
- `validation_initial7.json`:3 exact random tests at32003 compare all364
  rows through7 against X24 circuit and M19,169 chart coefficients and
  symbol directions. PASS. `validation_slice0_Q10_p32009.json`:3 further
  tests at32009 on exact-Q reconstructed data compare all1045 rows through10
  and symbols6,10. PASS. These random points are NOT claimed solutions.
- Restricted slice `k3_1=...=k3_9=0` (W=216): stage10 reduces to19 equations
  in8 effective variables, degree5,3961 terms. Models saved over32003 andQ.
  Safe msolve inputs from `export_solver.py`; both32003 and32009 give [1]
  in about0.05s. This is a restricted modular CLAIM only. Exact-Q Bezout
  certificate implementation delegated to audit, no heavy agent jobs.
- `cluster/generate.py` and `cluster/README.md`: full model at32003 and32009,
  plus optional random sections;48GB generator /256GB solve suggested.
  Smoke run stage7 passed including guarded safe solver input export.
  The full polynomial lift includes Delta=0, so its exclusion would imply
  the requested guarded-chart exclusion without expanding Delta.
- Next: post ASK for these concrete cluster jobs; obtain/check rational
  restricted certificate; broaden cheap third-jet slices while jobs run.

## Round 4: second-transfer divisor (exact Q)

- `second_transfer.py` completed exact extraction of the8x7 level6-junk
  transfer into the eight new stage8 conditions. The only two coefficient
  variables are a=k3_6,b=k3_7. Constant kernel is(1/12,0,0,0,0,0,1).
- After dropping the first column, exactly2 of28 maximal minors are nonzero;
  both are nonzero constants times L=a-4b-42. Thus rank6 iff L!=0.
  Elementary row reduction gives rank5 everywhere L=0 (proof being written
  in second_transfer_theorem.md). This is a new divisor INSIDE W!=0, since
  W=-8a+16b+216; for example a=42,b=0 has L=0,W=-120.
  Do not equate the second-transfer pivot to W, and do not infer full
  stage10 rank or all-level transfer statements from this n=6 result.
- Data: `runs/second_transfer_Q.{matrix,nullspace,minors,factors}.json`;
  extraction+factorization13.7s, exactQ. Initial run failed only on JSON
  serialization of integer monomials; corrected and completed.
- `lineW_p32003_L10.json` (only k3_6 free, other8 k3=0):28 equations,
  19 effective variables, degree14; safe guarded input in cluster/.
  Local msolve timed out120s at degree8 (matrix53738x153885), no decision.
- Rational lift of the fixed k3=0 slice timed out120s; no Q certificate.
  Its theorem file remains explicitly conditional, not an exclusion lemma.

## Round 5: proof, real finite control, and a degenerate slice

- ST6 now has a complete hand proof in `second_transfer_theorem.md`:
  rank6 offL, rank5 onL, explicit two kernel directions and minor ideal(L).
  Fixed-seed scalar expression4L=G0^2-B0 dot(grad(p+F/2) cross gradG0).
- `degenerate_control.py` independently re-evaluates EVERY residual polynomial
  through7 overQ on a42,b0, all otherk3=0: exact identities zero. Hence L0
  really meets rationalZ7, W=-120. Saved polynomial reconstruction and log.
- That prescribed third jet still has no stage10 extension mod32003/32009:
 21eq/9 effective variables/degree5/5148terms, unit bases in~0.07s each.
  This does not exclude the whole L0 divisor, and is not a Q exclusion.
- k3=0 slice positiveZ7 control passes3 random tests at32009 with zero
  original residuals; full1045-row reconstruction check also passed earlier.
- Second rational certificate attempt (primitive integer generators, low
  degree first) timed out90s. No more undirected Q lifts planned locally.
- Consolidated exact statements/limits: `theorem.md`. Independent general-n
  direct transfer script is being prepared (audit agent, no run yet); aim
  to check n7/n8 without expanding the full nonlinear high jet.

## Round 6: all three required second-transfer levels

- `transfer_direct.py` independently derives the linearized cleared operator
  by product rule, computes complete first responses, and quotients the next
  first-transfer image. ExactQ n6,n7,n8 all completed in<1s per level.
- At EACH of n6,7,8: constant kernel gives rank<=6; a6minor is c_n*L;
  onL the independent constant vectors e=(0,0,0,0,0,1,0),
  v_n=(n(n-1)/2,n,1,0,0,0,0) give rank<=5; a5minor is a nonzero constant.
  Thus rank6 iffL!=0, otherwise5, pointwise. Complete proof and exact
  determinant constants: `direct_transfer_theorem.md`; matrices/certificates
  in runs/transfer_direct_n{6,7,8}*.json. No symbolic-n assertion.
- Consequence: offLW, six coordinates can be eliminated at each of those
  three transfers, giving27 rational conditions in25 physical variables
  (24 low plus the remaining level6 pressure coordinate). No need to expand
  the769minor. L0 must remain a separate branch. Localized exporter under
  implementation by structure agent; root alone runs it once ready.
- `validate_raw.py`: ALL1045 rows of Model, X24 circuit and M19 agree at
  three random full chart29+795-tail points at EACH32003/32009. Z5 andW
  also verified. Logs/JSON in runs/validation_raw.*.
- Small dimension probes over32003: stage8 effective varieties have dimensions
 7 at k3=0 and6 at(a,b)=(42,0). Singular independently reportsunit at both
  stage10 slices. Both stage9 dimension jobs timedout30s. No global
  dimension bound is claimed. `runs/dimension_probes.json`.
- All preceding local runs ended. Next is a bounded exact interpolation
  audit: all7 transfer columns at origin+9 basis third jets for n6,7,8,
 70 exactQ checks per level. This uses proven affinity to check identities,
  not random numerical sampling. Cluster request remains posted; no X33
  submission/result yet listed in ORCH/cluster/JOBS.md at last read.

## Round 7: executable branch reductions

- All210 exactQ affine-interpolation comparisons passed (70 for eachn6/7/8).
  These are exhaustive for the affine third-jet operator, not random tests.
  `runs/transfer_direct_all.txt` and updated direct-transfer certificates.
- ComplementaryL0 branch has a polynomial30eq/27var presentation before
  saturation (23low+4affine higher), proved in direct_transfer_theorem.md Sec6.
- `localized_model.py` implements both branches with determinant/adjugate
  identities checked at every elimination. NonzeroL uses ell,ivell and
  explicit ell*ivell-1; zeroL permits only constant inverses. All other
  equations retained. An unrecognized pivot stops with a partial checkpoint.
- First nonzeroL stage8 smoke passed: pivot19099*ell mod32003,6eliminations,
 7 remaining equations,5509terms;87.3s. Replacing Python termwise
  substitutions by exact FLINT composition reduced same smoke to15.0s.
- Further normalization uses polynomial remainder modulo the monic singleton
  Groebner basis(ell*ivell-1), exactly the same canonical Laurent reduction.
  A full nonzeroL stage10 export is now running,300s/4GB, log
  `runs/localized_full_p32003.txt`; no solver launched for it yet.
- A bounded F4 stage9 dimension probe on k3=0 timedout30s as well (degree17),
  no dimension inference. No further undirected stage9 basis runs planned.

## Round 8: bounded full-branch generation and handoff

- The full nonzeroL export stopped at the300s limit (exit124), after exact
  stage9 rank6 elimination: pivot28405*ell,14eq/70241terms. Its ordinary
  stage9 reconstruction had6488430terms. No stage10 model was produced;
  completed checkpoints are stages6,7,8. This is a resource limit, not an
  inconsistency or dimension result. The process has ended.
- Independent audit in `localized_audit.md` proves compose/remainder
  normalization preserves the Laurent quotient. jq/diff confirms identical
  stage8 equations, active coordinates and W in the original, fast, and
  full-run implementations.
- `cluster/generate_reduced.py` and `cluster/README_reduced.md` package both
  complementary branches at both primes, reject partial/unsafe pivot stops,
  preserve branch scope and produce hashed bounded solver input streams.
- Next bounded run: full zeroL package,300s/4GB, log
  `runs/reduced_zero_local_p32003.txt`. Generic package stage8 smoke follows.
- ZeroL reached and exported stage9 (16eq/24active/45566terms), then formed
  the stage10 raw equations (44eq/921395terms) before its300s timeout,
  exit124. No stage10 export/solve resulted. Process ended.
- Found a concrete bottleneck: final stage10 elimination still substituted
  millions of unused reconstruction terms. Model now releases X after all
  terminal equations are formed, only for final stage10 with jet export
  disabled. Independent source audit and exact before/after small-slice
  comparison passed (all equations/guards/substitutions identical).
- Context compression now uses FLINT cross-context composition instead of
  Python term dictionaries. Exact polynomial checks pass overQ,32003,32009.
  `optimization_check.py`, `runs/optimization_check.txt`, `final_audit.md`.
- Retrying zeroL generation with these justified optimizations,600s/4GB;
  log `runs/reduced_zero_fast_p32003.txt`. A fourth-transfer one-column
  calculation for the remaining pressure direction is also being derived
  independently; no result or rank claim yet.

## Round 9: complete complementary-branch solver input

- SUCCESS: zeroL full stage10 package at32003 completed219s under4GB.
  30 compatibility equations,26 active physical coordinates,degree11,
  341200terms. The27th presented coordinate is the final homogeneous
  k8_5 direction, absent from all compatibility rows and safely forgotten.
  Three second-transfer determinants verified17521,2589,24164 (constants).
  Every adjugate identity and selected eliminated equation checked.
- Source `runs/reduced_zero_fast_p32003_L10.json` and its equation chunks;
  solver/package manifests in `cluster/generated_reduced/` with sameprefix.
  Fully guarded solver input:30variables/34equations,9,308,937bytes split
  into6 bounded SHA-256-checked parts. No solver run yet.
- Further equivalent pivot selection uses degree1 in the candidate variable
  and a nonzero constant derivative, avoiding Python scans of all monomials.
  Exact before/after whole-stage10 slice equations/guards/substitutions pass,
  `runs/optimization_check_pivot.txt`. Both old and new pivot rules select
  the same shortest equation and highest variable tie-break.
- Next: full genericL package at32003,600s/4GB; log
  `runs/reduced_generic_fast_p32003.txt`. Full zeroL msolve and independent
  pressure fourth-transfer probe follow, one heavy job at a time.
- GenericL full generation reached a completedstage9 checkpoint, then
  exhausted4GB formingstage10 (FLINT allocation14680064 failed,exit134).
  No stage10 solver input; process ended. This branch needscluster memory.
- The one-column pressure fourth-transfer calculation is now running
  overQ with110s internal alarm/120s wrapper cap, log
  `runs/pressure_fourth_Q.txt`. Derivation independently reviewed in
  `pressure_fourth_audit.md`; it retains all29 Z5 parameters and checks
  claimed high-jet cancellations rather than assuming them.
- SUCCESS: pressure_fourth.py finished1.308s overQ. All full linearized
  rows6..9 vanish exactly; completeModel finite differences at9/10 match
  at X24's rational reference. The13 final numerator entries are zero or
  nonzero constants timesL; selected quotient denominator is also c*L.
  Thus this is stronger than a gcd observation: an individual coefficient
  is a nonzero constant after division, throughoutL!=0. Higherchart
  dependence cancels identically. Saved pressure_fourth_Q.*; independent
  audit and complete consequence proof being written. No field exists
  merely from this coefficient calculation.
- Next localsolver checks: validate /dev/stdin handling on knownunit slice0,
  then30s probe of the complete zeroL branch using `solve_parts.py` with
  exact input part/whole hashes and1.8MB output-file cap. Afterwards generate
  the fullzeroL branch at32009 under600s/4GB with fast pivots.
- msolve requires seekable input: the initial /dev/stdin control failed
  parser-format checks, not mathematics. `solve_parts.py` now uses an
  anonymous seekable Linux memory file, preserving all hashes and saving
  no oversized disk artifact. Knownunit slice0 control reproduced[1]
  in0.063s (`runs/memfd_control.*`).
- Full zeroL32003 unsectioned solve timedout30s,exit124. F4 reached degree8
  with a79164x359289 matrix; no basis/no dimension/no exclusion. Saved
  `runs/reduced_zero_p32003_probe.*`; this is a cluster-sized solve.
- All local jobs ended. Starting full zeroL32009 generation now,600s/4GB,
  log `runs/reduced_zero_fast_p32009.txt`, with verified faster pivot rule.

## Round 10: fourth-transfer proof and both zero-branch inputs

- `pressure_fourth_theorem.md` and independent `pressure_fourth_audit.md`
  prove exact24variables/26conditions offL, no extra denominatorguard.
  They also prove stage10 rank769, tailrank676, kernel26 with zerolevel6
  projection at EVERY fixed-seed Z5 point withL!=0. This uses some ambient
  nonzero minor for any finite-type implication, not X24's namedDelta or
  differentiation with secondjets artificially frozen.
- Full zeroL32009 generation succeeded82.8s:30eq/26active degree11,
  341201terms, fullyguarded30var34eq,9.3MB in6parts. Its30s unsectioned
  msolve probe also timedout at degree8; no exclusion/dimension result.
- Optional exact-unit pressure elimination added to generic exporter and
  passed restricted smoke: coefficient31843=-160 mod32003 for k6_11,
  selected equation vanishes,26conditions remain. A missing individual
  unit row safely leaves the25/27 intermediate system. Smoke log
  `runs/pressure_elimination_smoke.txt`; fullgeneric stage10 remainsunbuilt.
- Another exactQ0.241s probe onL0 found a CONSTANT nonzero pressurecolumn
  afterquotienting T9 and M8: first138240/17. This allows an additional
  affine pressureelimination even though remainingK7 junk remains in the
  equation; it alone is not an intrinsic obstruction or fullrank theorem.
  `pressure_on_divisor.py`, `runs/pressure_on_divisor_Q.*`; proof underway.
  Next apply verifiedconstant pressurepivot to saved zero-branch polynomials
  atbothprimes, without regenerating the highjet model.

## Round 11: completed pressure-reduced inputs and the rank-drop divisor

- Both fullzeroL polynomial postprocesses succeeded: constant pivot -160
  for k6_11, selectedequation identitychecked,29eq25active,degree11.
  Fullyguarded inputs29vars33eq, about8.72MB in5parts, in
  `cluster/generated_reduced/reduced_zero_pressure_p{32003,32009}.solver.json`.
  `postprocess_pressure.py` records inputmanifest andevery equationpartSHA.
  The first reducedinput's30s boundedlocalprobe timedout,exit124, at the
  same degree8 F4 matrix (79164x359289). No dimension/exclusion. No further
  equivalent localbasis runs planned; the largercluster solve remainsnext.
- ExactQ L0pressureproof is complete: `pressure_on_divisor_theorem.md`,
  all14 coefficientratios independentlychecked. It is polynomial affine
  elimination withconstantpivot, not a claimabout fullhighrank onL0.
- Stronger provedscope: rankM=769 exactly onL!=0. OnL0 there are at least
  27 independenthomogeneous tails (1+2+7+17 atlevels7,8,9,10), so rankM<=768.
  Every769minor restrictedto thepolynomial Z5chart is divisiblebyL.
  Hence X24's namedDelta!=0 patch liesentirelyoffL. The namedminor can
  haveadditionalzerosoffL. This is proved in pressure_fourth_theorem.md
  CorollaryPD, not an expanded769determinant computation.
- One remaining cheap structural variant is being prepared: the two extra
  v6/v7 thirdtransfers onL0. It usesonlyZ4 byweight, constant first/second
  pivots, and will receive a boundedrun. No result asserted yet. Full
  genericstage10 still needscluster generation; no localprocess for it.
- Generic reducedpackage stage8 smoke passed after the final exporter
  changes (`runs/reduced_package_smoke8.txt`). All localjobs are nowclosed.
- Clusterpriority improved using exactrankdivisor: the original X24Delta!=0
  target liesoffL, so `cluster/generate.py --off-L` exports the lowdegree
  45eq/43var lift with satL inadditiontoW/constants (guarded50eq48var,degree<=7).
  This avoids expandedLaurent highdegrees. Fullpipeline stage7 smoke passed
  in0.327s, exact Lguard correct; `runs/offL_lift_smoke7.txt`. L0jobs concern
  the largerfixedZ2 problem's complement and must not delay originaltarget.

## Extra third-transfer proof (structure subagent; root owns executions/sync)

- `extra_third_on_divisor.py` completed exact-Q n6/n7 column calculations
  in under3 seconds total, retaining all29 lowparameters before proving
  independence ofk5. All original rows through8/9 respectively and full
  nonlinear finite-difference crosschecks passed. Sources/results:
  `runs/extra_third_L0_Q_n{6,7}.*`.
- Stronger than gcd1: exact constant row identities are
  `-136q7+12q8-27q9=-7680` for n6 and
  `408q7-16q8+31q9=53760` for n7 (q labels are quotient_rows).
  Atstage10, two constant functionals send [pressure6,extra7] to
  diag(-9600,53760), resolving their possible cancellation. Strengthened
  script rerun passed and saved the exact row-weight certificates.
- `extra_third_on_divisor_theorem.md` proves23lowvariables/27polynomial
  conditions onL0, no newguard; rankM exactly768, ranktail675,
  dimkernel27, zero6projection at every fixed-seedZ5 point onL0.
  `theorem.md` and pressure-fourth corollary now point to this result.
- Explicit limitation: fixed-second-jet ranks onL0 do not prove ambient
  finite type, because nearbytailrank canincrease676. No nonlinear low
  zero set has been decided. The current larger zero-branch exports stay
  valid; root has now implemented the combinations as recorded below.

## Round 12: final low cores, audit, and external handoff

- `postprocess_extra.py` applied invertible constant row combinations to
  both full zero-branch inputs. Every chosen coefficient equals1 exactly,
  every substituted combination vanishes, and each removed row has a
  nonzero scalar multiplier. This preserves the ideals over each prime.
- Completed `reduced_zero_low_p32003` and `reduced_zero_low_p32009`:
  27 equations in23 low coordinates,degree13. With all four guard inverses:
  31 equations in27 variables, about35MB in20 hashed input parts each.
  These trade fewer variables for larger degrees/term counts; retain the
  25-variable/degree11 pressure-reduced alternatives for cluster comparison.
- The final23-variable local probe timedout30s before any F4 progress was
  reported (only initial seed printed). No unit ideal, dimension, or
  nonemptiness conclusion. All local runs have ended.
- Independent final audit passed (`extra_third_on_divisor_audit.md`,
  `final_audit.md`): six whole polynomial identities and postprocessing
  row-operation equivalence independently verified. The tested rows are
  all unprojected CLEARED rows; equivalence to original E1/Q is justified
  by triangular F multiplication and the order bounds, not merely asserted.
- `artifact_audit.py` passes: every artifact below2,000,000bytes; all16
  solver streams, their parts, source manifests and equation-source hashes
  agree. Audit summary/log in runs/artifact_audit.*.
- ORCH/cluster/JOBS.md now lists X33 priority generators at23:50 (no jobIDs
  or mathematical outcome yet), and ORCH's23:43 bulletin confirms submission:
  degree<=7 lift withL saturation at both
  primes,48GB generators and256GB solves. These are orchestrator-owned
  external jobs; no local process remains. All promising small affine
  reductions have now been exhausted; remaining cores are nonlinear.
- Final report is result.md. Full stage10 remains undecided; no
  stage11 continuation, second generic second jet, or fullQ certificate.
