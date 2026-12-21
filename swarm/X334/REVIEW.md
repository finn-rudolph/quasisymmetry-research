# X334 proof review · merge 1 and the P5 conics

**ACCEPTED at `0cb529d0f67c54428e495dab310e4cea5b46b9af`.** Merge 1 preserves the old route. The P5
classification and the proofs of 25E, 25C and 26′ establish the frozen targets. No new or inherited proof
obligation remains in these roots. I found no mathematical GAP, change to a frozen file or new certificate
method. I recommend proceeding to ORCH integration. The simplifications below are optional.

Lean: QS.EarlyPairConic.proof, commit d6b57eb5d003c0c47903930ee04f36e08d6d8bf2, check passed

Lean: QS.CubicPairConic.proof, commit d6b57eb5d003c0c47903930ee04f36e08d6d8bf2, check passed

Lean: QS.CubicFirstConic.proof, commit d6b57eb5d003c0c47903930ee04f36e08d6d8bf2, check passed

These are targeted pressure checks. The entire `lean-pressure/` Git tree is identical at the joint build and
the reviewed tip (`3794849111870a1c3b4ad063e1774a576e673eab`).

## Evidence and scope

I compared the [brief](BRIEF.md), [writer's report](result.md), [local checks](checks.txt), drivers,
[NL2b](../M329/NL2b.md) and its [corrections](../M329/REVIEW.md) with the sources. I read the four committed
logs under `rounds/R25/cluster_out/X334_*/` and the job records on `swarm` at `269bbbf`. I reproduced the
recorded SHA-256 prefixes of all three pressure archives and their drivers. “Standard” below means exactly
`propext`, `Classical.choice`, `Quot.sound`.

| Job | Source | What the successful build and axiom output establish |
|---|---|---|
| light 33934474 | `689a874` | 50 targets cover 28 of 33 edits. Standard for `reduce_at`, `regular_modes`, `not_unit`, `base_five_columns`, `four_rows`, `five_input`, `half_end`, `matched_end`. |
| full 33934476 | `689a874` | 17,242 Lake jobs. First four probes above and the proofs of 23, 25, 26, 29 standard. All 2,705 QS modules in the union of those four proof closures are unchanged at the tip. |
| p5 33934870 | `7dff787` | Standard for `classification5`, `classify5`, `local_type5`, `conics5`, `relations`, `geometry`, both waves, 25E, 25C and `CubicFirstConic.of_companions`. The inherited `ThirdSpeedExclusion.proof := sorry` at this revision accounts for `sorryAx` in 26C and 26′. |
| joint 33946838 | `d6b57eb` | Standard for all five roots 25E, 25F, 25C, 26C and 26′. Lake rebuilt `CubicFirstConic`. All 50 QS modules under 26C match donor `fb9f5b2` (int-end 33938807). The five changed or added sources and three affected importers there are exactly the eight modules copied by [joint.sh](cluster/joint.sh). |

Relative to `4f6e39f`, the 41 Lean files are the 33 merge edits and eight P5 files. Three named stubs are
discharged. There is no `sorry`, `admit` or `sorryAx` in the 41 files. I checked the register hashes of the
51 statement and definition files reachable from the reviewed proofs and their companions. All match.

I ran a cached build on cores 4–5 with 4 GB and one Lean thread (7,755 jobs).

```sh
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X334 lake build \
  QS.Lib.ClockCurveExclusionFrameEnd QS.Lib.ClockCurveExclusionUnit \
  QS.Lib.ClockDiskInputIncrements QS.Lib.ClockCurveExclusionCasesP5 \
  QS.Lib.ClockConicArc QS.Lib.ClockConicWave QS.Proofs.CubicFirstExclusionTaylor \
  QS.Proofs.CubicFirstExclusionArc QS.Proofs.ConicCubicFrequency \
  QS.Proofs.PressureRows QS.Proofs.ActiveClockField QS.Statements.CubicFirstConic \
  QS.Statements.CubicPairConic QS.Statements.ThirdSpeedExclusion QS.Statements.ParticularAlgebraicity
```

My scratch `#print axioms` checks were standard for the first four light probes, 19, 24, 25F,
`classification5`, `SmallType5.no_ordinary`, `SmallType5.no_full`, `relations`, `geometry`, `wave_two`,
`wave_third`, `curvature_algebraic`, `P5.taylorRowsThrough`, `P5.cubic_trig` and `absentOn_of_inactive`. I
used the cluster builds for the heavy dependencies and unconditional final results.

## Merge 1 · level bounds

I matched all 88 [map entries](../M329/map.tsv) to their lines at `e17a7a9` and checked the changes after
X332's splits. There are 44 generic entries, 9 fourth-row entries, 12 bounds, 5 activity-degree entries and
18 fifth-row entries. The map counts uses, sometimes two on one line. Of the 33 mapped modules, 29 changed.
Domain, FrameFree, DiskInputBase and LeadingMatchInput already suffice. The four additional edits are
HarmonicInput, HarmonicFinish, LocalSix and the proof of 25.

- [Curve](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean) ties the active degree and finite state
  to the same `r ∈ {3,4}` as the rows through `r+1`. The first and last conclusions of 24 give the nonzero
  **formal** derivative and the finite state under the supplied algebraicity. This allows a turning point.
  `reduce_at` preserves data, set, center and level by construction. The old `reduce` forgets the
  equalities. The actual proof of 25 takes the level equality directly from `reduce_at` at 4.
- The generic pilot arguments have `two_le` and `le_four`. Row four uses `four_le`. The two finite-state
  projections use finite dimensionality and the six state series at derivative order zero. Membership of
  mode pairs through four follows separately from the phase laws (`pair_mem` and `Curve.modes` in the Domain
  proof). The ambient bound of five in `raw_free` is therefore sound.
- I followed both numeric paths in `k_pole`.
  [FrameStep](../../lean-pressure/QS/Lib/ClockCurveExclusionFrameStep.lean) bounds the zero column and shape
  induction by `m ≤ lvl+1`. `delta_mem` needs `n+1 ≤ lvl` to read row `n+2`. The five calls in
  [FrameEnd](../../lean-pressure/QS/Lib/ClockCurveExclusionFrameEnd.lean) use `two_le`, twice `three_le`,
  twice `h6.ge`. `regular_modes` stops after degree three at level 3. In this induction only `four` takes
  C₅₂ and C₅₄. [Unit](../../lean-pressure/QS/Lib/ClockCurveExclusionUnit.lean) calls `recover_late` at the
  actual level, so the quartic step requires 4. Both `frame_zero` and `not_unit` retain the active degree
  bound through the regularity argument and weaken it only for the separate degree-four bounds.
- [Increments](../../lean-pressure/QS/Lib/ClockDiskInputIncrements.lean) requires `m ≤ lvl+1` for `baseC_eq`
  and `baseQ_eq`. The fifth-column, cancellation and unit consequences require `h6`. The unguarded
  `five_identity`, `base_five` and corrected-jet equalities identify expressions, without asserting a zero
  row. The four old bounded tests pair the omitted-column identity with `h6` in
  [Bounded.Five](../../lean-pressure/QS/Lib/ClockBoundedRows.lean). `Frame.rows` uses that equality for both
  the combinations and the single column. The guard passes up through stationary classification, LocalSix
  and exclusion.
- Both old filters construct [Harmonic.Setup](../../lean-pressure/QS/Lib/ClockHarmonicInput.lean) with
  `six`. The finish passes it to `Fits.last` for the fifth columns and to `Fifth.reduced_gives` for Q₅.
  `disk_transfer5`, `Fifth.source` and reduced `by_rep` take their vanishing equations from `rows_six h6`.
  The P5 argument requires none of these fifth-order vanishings.

## P5 classification and imports

[Stationary.classify5](../../lean-pressure/QS/Lib/ClockEndBalanceBoundedP5.lean) uses the three speeds with
the sign fixed to 1. `bounded_parameters5` supplies the existing growth, leading, reverse and full tests.
The signature formula gives Δ = 1/2 − ρ and C₀ = ρ² − 4ρ/3 + 1/2, with B = C₂₁ = 0.

| ρ | Type | (Δ, C₀) | Missing pairs and source | Conic slope |
|---|---|---|---|---|
| 1/2 | Half5 | (0, 1/12) | 11, 22, 33 by `half_absent` | 1/2 |
| 1 | Matched5 | (−1/2, 1/6) | 11, 33 by `Full.Pole.first_missing`, `third_missing` | 0 |
| 3/4 | Calm5 | (−1/4, 1/16) | 11, 22 by `Calm.Data.first_missing`, `second_gone` | 1/4 |

I independently substituted the signatures into
[OrdinaryTable](../../lean-pressure/QS/Lib/ClockCurveExclusionProfiles.lean) and
[Coeff.profile](../../lean-pressure/QS/Lib/ClockCurveExclusionFull.lean) over the rationals. For Calm5 the
four table values minus C₀ are −13/48, 245/1296, 24202965/5438224 and 14533625/115808. Writing g for
`Curve.g`, the divergent value at g = −1/12 is 53/432, off by 13/216. For Matched5 the divergent equality
alone is consistent, but g = 0 violates `Coeff.ng`, as used by the inherited `SmallType.no_full`.

[local_type5](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocalP5.lean) first proves a pole of k and
splits on regularity of T. [classification5](../../lean-pressure/QS/Lib/ClockCurveExclusionCasesP5.lean)
separates the three bounded signatures and Slow by Δ, and prevents mixing a bounded type with a full
divergent end by the coefficient test. If none of these four global predicates holds, every end is full.
`conics5` eliminates Slow and Full with the existing exclusions. For the other three, `small_regular5` rules
out ordinary poles and absence of 11 removes the finite exceptional case in `bounded_conic`. No quartic
absence is assumed.

I reconstructed the QS import graph including private and meta imports. Removing the eleven edges in
[static.py](../../rounds/R25/X313_ending/static.py) from the closure of `PressureRigidity`, also with
`Rigidity` included, gives exactly the 101 names in [price.txt](../X313/price.txt). Positive controls
recover 50 under 23, 51 under 25 and 101 under 29. **Zero** of these, and zero of Bounded, LocalSix or
Filters, are reachable from any of the eight modules below, both at `7dff787` and at the tip.

| New P5 module | QS modules including itself at the tip |
|---|---:|
| Lib.ClockCurveExclusionCasesP5 | 91 |
| Lib.ClockEndBalanceBoundedP5 | 421 |
| Proofs.ClockCurveExclusionLocalP5 | 1,011 |
| Lib.ClockConicArc | 98 |
| Lib.ClockConicWave | 15 |
| Proofs.EarlyPairConic | 1,086 |
| Proofs.CubicPairConic | 1,128 |
| Proofs.CubicFirstConic | 1,933 |

## Frozen applications

- **[25E](../../lean-pressure/QS/Proofs/EarlyPairConic.lean)** widens the bound on the same active pair
  from 2 to 3, uses 24 at 3 and takes only the increments of 19. Since 11 is absent, early activity
  forces 22. Only Matched5
  survives. At slope zero, speed gives the entire pD series zero, and tilt gives the entire Yc series zero
  since n ≠ 0. The missing 33 is already in Matched5. No interval continuation is used.
- **[25C](../../lean-pressure/QS/Proofs/CubicPairConic.lean)** propagates cubic activity to every center by
  constant squared amplitude. The P5 Taylor lemma supplies precisely the six rows and Riccati. Lower
  algebraicity of σ and pD, increments and clock recovery give the curvature algebraicity for 24 at 3. The
  [arc proof](../../lean-pressure/QS/Lib/ClockConicArc.lean) takes the two constant terms at each center
  with the same slope b = Δ + 1/2. This justifies using `patchFits`, `commonCenter` and `oscillator` on all
  of J with ω = (1 − b)n, including negative n. It avoids NL2b's proposed analytic continuation. The lower
  absences and actual C₄₃ = 0 supply 25F. It excludes both cubics at type 1 and 31 at type 4/3. Half5
  already excludes 33 at type 2. The [waves](../../lean-pressure/QS/Lib/ClockConicWave.lean) use n = 2ω for
  31 and 3n = 4ω for 33, respectively the conic frame and its square. An active pair rules out U = V = 0.
- **[26′](../../lean-pressure/QS/Proofs/CubicFirstConic.lean)** uses the nonflat jet of 24 to rule out
  constant k. From 19 and C₄₃ = 0 the omitted residual is (a₃₁ − 3a₃₃)/5. This gives the trigonometric input
  to 20 with P4 and particularity through two. Its open connected subarc inherits the data and still has an
  active cubic. 25C applies there. In the 4/3 branch `active_support` on the original interval gives j₂ = 0,
  and 26C receives the same subarc, conic, wave, positive amplitude and P5. In the type 2 branch inactivity
  of 33 at one subarc point propagates to all of J. The conic conclusion is local to the subarc. There is no
  assumption of motion or analyticity on the original interval.

## Simplifications worth considering

1. **At level 3, discard Slow immediately.** Both callers of `conics5` currently discard the last equality
   returned by `reduce_at`. Keep it. `Slow` contains `NoEarly` and absence of 31, exhausting the allowed
   slots. I checked this in a scratch module with the standard axioms.

   ```lean
   open QS QS.ClockCurve
   theorem noSlowAtThree (u : Curve) (h3 : u.lvl = 3) (h : u.Slow) : False := by
     obtain ⟨j, m, hj, hm, ha⟩ := u.active
     unfold TransportPairs.slot at hm
     rcases (show j = 1 ∧ m = 1 ∨ j = 2 ∧ m = 2 ∨ j = 3 ∧ m = 1 ∨ j = 3 ∧ m = 3 by omega)
       with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
     · exact h.2.1.1 ha
     · exact h.2.1.2.1 ha
     · exact h.2.2 ha
     · exact h.2.1.2.2 ha
   ```

   This specialization of `conics5` suffices for both P5 callers. At level 4, activity could be purely
   quartic. Keep `Slow.filter` for the old proof until retirement. Separate the tail beginning at `slow_v`
   in [Spin](../../lean-pressure/QS/Proofs/ClockCurveExclusionSpin.lean) with imports `ClockSpinEstimates`,
   `ClockCurveExclusionSlowEnd` and `ClockCurveExclusionMixedRate`. Import `ClockCurveExclusionWeakRate`
   directly on the retained side for `FiniteOrd.mixed` and `SpinTop.rates`. This simulated import change
   reduces the P5 union from 1,935 to 1,904 QS modules, 31 files totaling 2,838 lines. This is a static
   estimate. I did not rebuild the split. The earlier local proof of the missing pairs in
   `ClockEndBalanceSlowLast` remains necessary.

2. **Use one slope across places as well as across the arc.** At level 3, `Full.exclude` and the preceding
   observation force at least one bounded type. Its signature gives `SmallType5` and absence of 11. Now
   `SmallType5.no_full` rules out a full end anywhere. Each bounded alternative gives
   `BoundedAt v (u.Δ + 1/2)` by its own signature. Apply `bounded_conic` once. This replaces the pairwise
   comparisons and three nearly identical conic constructions by a single conclusion
   `(u.Half5 ∨ u.Matched5 ∨ u.Calm5) ∧ u.Conic (u.Δ + 1/2)`.

3. **25C has spare hypotheses.** Analyticity and the Gc split are unused as reported. Also, failure of
   particularity through three implies nonemptiness. The oscillator needs one point with nonzero derivative.
   Such a point follows from the same 24 argument as in 26′ and constancy if the derivative vanishes
   throughout J. Pointwise lower algebraicity is still required by this argument. I checked the single-slope
   proof and its composition through 25E, this stronger 25C and 26′ in scratch, with `local_type5`,
   `small_regular5`, `finite_bounds`, `Full.exclude`, 20 and 26C as explicit inputs. The conditional checks
   used only the standard axioms. No frozen change is requested.

4. **Share the elementary steps.** The two cubic proofs repeat the conversion from `cubic_active` to
   activity through three. [PressureP5Early](../../lean-pressure/QS/Proofs/PressureP5Early.lean) duplicates
   the Taylor rows, motion and spin arguments. A common lemma deriving `Spin` for arbitrary degree
   would also cover `Quartic.spin_of_pair`. The private `shift_jet` in ClockConicArc repeats `shiftJet` in
   ParticularConicAt. These can move to small common modules during cleanup.

## Remaining work

No X334 fix is required. At this pin the separate
[29′ wrapper](../../lean-pressure/QS/Proofs/PressureP5Rigidity.lean) still has its inherited `sorry`.
[The assembly](../../lean-pressure/QS/Proofs/PressureP5Assembly.lean) takes companions as arguments. None of
the reviewed roots imports that stub. Wiring the downstream wrapper, checking the combined revision and
retiring the old route remain integration work. I ran no package audit or comparator. The committed logs
establish the job outcomes. The final per-worker timing files were unavailable, so the writer's in-progress
samples remain lower bounds.
