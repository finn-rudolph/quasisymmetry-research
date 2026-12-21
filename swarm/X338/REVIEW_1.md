# X338 proof review

**ACCEPTED for the retirement and surviving proofs at `ee69813e4e6b697863aa93aaf7cba2f8c09f2492`.**
The mathematics and frozen interfaces check out. **The text cleanup is incomplete.**
The calculation index misidentifies shared inputs, and several source comments still
point readers to deleted material. I found no mathematical GAP, new certificate method
or new named obligation. The targeted checks below have no inherited obligations either.

I compared with local `int-RX` at `0d466eb4fa948e2f30305eba7276ee99d3a53ca9`.
Its pressure tree is identical to `431c975d402e`, the parent of the deletion.
Only Markdown in the package differs from ORCH's clean-build input `022611c`.

## Text corrections still open

1. [CALCULATIONS.md lines 449–451](../../lean-pressure/CALCULATIONS.md#L449)
   and [the register row](../../lean-pressure/STATEMENTS.md#L223) call the
   `QuarticExample` data shared inputs to the linear and quadratic examples.
   The shared part is [polynomial evaluation and reading scaled values](../../lean-pressure/QS/Proofs/QuarticExampleRoot.lean#L21).
   [Linear](../../lean-pressure/QS/Proofs/ClockLinearExampleSound.lean#L28) uses
   `poly_eval` and its own fourth-power condition. [Quadratic](../../lean-pressure/QS/Proofs/ClockQuadraticExampleRoot.lean#L18)
   uses `polynomial` and `read` with `ClockQuadraticExample.Input` and proves its own root.
   Neither applies `QuarticExample.root` or uses its particular profiles.
   [The generator](../../lean-pressure/gen/quartic_example.py#L8) still claims Lean
   checks all six raw P5 identities for those profiles. The relevant
   `QuarticExampleRows` and `QuarticExampleMoving` were deleted. The particular
   root and sign proof survives. Describe that scope until the helpers are split out.
2. The pressure Markdown links resolve. The stronger request that readers encounter
   no obsolete directions outside the retirement table still has exceptions.
   [QuarticExampleHelix](../../lean-pressure/QS/Proofs/QuarticExampleHelix.lean#L188)
   names three retired statements. [DiskInterfaces](../../lean-pressure/QS/Tests/DiskInterfaces.lean#L44)
   cites 29, [ClockTurnExample](../../lean-pressure/QS/Proofs/ClockTurnExample.lean#L15)
   cites 23 and [clock_sylvester.py](../../lean-pressure/gen/clock_sylvester.py#L1)
   cites 25. [PreferredHelicity](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L38)
   directs readers to the deleted `PlaneMeridian`, and
   [RankDiskPhysical](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L27)
   to `RankDiskFrameMatch` (see [actualShape_linear](../../lean-pressure/QS/Lib/RankDiskReconstructLinks.lean#L96)).
   `ConicChart`, `ConicColumns` and `ConicOrbit` cite earlier quartic modules
   with an explicit historical revision. Some proof comments still call
   `QS.Rigidity` “45”, including
   [the B5 witness](../../lean-pressure/QS/Proofs/QuasisymmetricMarking_witness.lean#L9)
   and [the top proof](../../lean-pressure/QS/Proofs/Rigidity.lean#L12).
   ORCH's [last instruction](INBOX.md) limited the naming pass to Markdown.
3. Keep frozen bytes intact. [Equilibrium](../../lean-pressure/QS/Defs/Equilibrium.lean#L8)
   still names the deleted English file of 43. The
   [B5 witness statement](../../lean-pressure/QS/Statements/QuasisymmetricMarking_witness.lean#L12)
   retains both numbers, and some register review labels preserve historical ranges
   such as 41–44. Those are provenance. Outside the package,
   [the original round aim](../../rounds/R25/aim.md#L10) also links to the deleted 44.

## Scope and dependencies

I compared the two Git trees and register keys, recomputed all 396 current SHA-256
digests and checked the 86 source digests in the 13 changed data headers.
The 451 old rows lose 41 data files and exactly these 14 frozen statement files.

* 20–22 lose only `ParticularAlgebraicity_witness`, `ParticularPlaces_witness`
  and `ParticularConics_witness`. Their proofs of the main statements and English
  witnesses remain.
* 23, 25, 26, 29 and 43 lose `QuarticRigidity`, `ClockCurveExclusion`,
  `CubicFirstExclusion`, `PressureP6Rigidity`, `ForceFreeProfile` and each
  corresponding `_witness`. 44 loses `PressureRigidity` alone.

All 192 surviving frozen files are byte-identical, including 41 and its two
witnesses, 29′ and its witness, and the top pair. Only the source descriptions
of the two B5 frozen rows changed. No surviving statement change is proposed.
The [retirement table](../../lean-pressure/STATEMENTS.md#retired-statements)
has the right numbers and replacements. I located all 14 proof declarations at
`431c975d402e`. That is the last **source** revision. It has the integration
error in `FullSpeedTestChain` described in [INBOX.md](INBOX.md).

I traversed both import graphs, including private imports. From the 132 retained
proof roots, the **only** module lost relative to their closure on `int-RX` is
`QS.Statements.ForceFreeProfile`. The top pair loses that same single module.
The proof roots reach 4,608 modules. The 37 tests bring the union to all 4,646
modules, down from 4,852 (207 names removed, one added). On the base, 43
non-test modules lay outside even the original proof closures. Of these,
`AngularDetSecond` and the CK wave witness survive.
`AngularDetSecond` is the only non-test module reached solely by tests.
The CK wave witness moved byte-for-byte to Tests. The two removed pressure
tests composed retired interfaces, and the two negative tests exercised only
the isolated AngularEight benchmark. I checked the trimmed tests and their
imports, including the P5 application of 20 and the test for 30.

All surviving project, certificate and current measurement imports resolve,
with no cycles. The historical row-lift measurement resolves at its specified
`ac420cd`. I found no deleted input required by a surviving generator, check
or test. All three interface unit tests passed and `interfaces.py --files`
found no import issue in the 38 surviving numbered R24 statements it examines.
I reproduced every flag in [rebuild.txt](rebuild.txt). The three reverse
closures have 2,196, 2,045 and 7 modules, with 2,336 in their union.

## Lean and replay

* After ignoring comments, only three surviving non-test modules changed code.
  `ClockCurveExclusionCurve` still has its level-four specialization.
  Both 25E and 25C reach `ClockSylvesterApplication`, `ClockDiskInputCharts`
  and `ClockDiskInput`. 21 also uses `ClockDiskInput`.
  `ClockQuadraticExample` supplies 28, while 29′ uses the same quadratic
  inputs and checks directly. These files and `QuarticExampleHelix` have
  unchanged Lean bodies.
* [ProfileForceFreeAssembly](../../lean-pressure/QS/Proofs/ProfileForceFreeAssembly.lean#L31)
  loses the two angular wrappers and imports of 41 and 43. `of_charts` is
  unchanged. [Rigidity_of](../../lean-pressure/QS/Proofs/RigidityAssembly.lean#L99)
  supplies the equilibrium, regular label, joint charts, unit axis and same
  extended rotation. `ForceFreeProfileOn` remains in `Defs.Equilibrium`.
  Rotation, Curl, Leaf and the example files changed only comments.
* [FullSpeedTestChain](../../lean-pressure/QS/Proofs/FullSpeedTestChain.lean#L40)
  restores the `int-R` constant-evaluation proof privately by `simp [mono_zero]`.
  Both branches use it only after `checkSum_sound` and substitution of the four
  zero inputs. The certificate identities, guards and public conclusions agree
  with the base.
* [PressureInputShape](../../lean-pressure/QS/Lib/PressureInputShape.lean#L138)
  matches [X328's patch](../X328/cluster/jac.patch). For `1 ≤ m ≤ n`,
  `k = max 1 (m - 1)` satisfies `1 ≤ k ≤ n` and `m - 1 ≤ k`, including `m = 1`.
  The shape is available through `k + 1` for the two differentiated factors of
  `rep_jac`. Then `rep_hc` extracts precisely degree `m - 1`.
  `rep_bf` keeps its hypotheses and conclusion. In `5a767e6` only the shape
  hash changed in the three `PressureInputRow3Data{,W,X}` and five
  `PressureQuarticData{A,B,E,S,Wv}` headers, with matching register digests.
  The earlier eleven pressure header repairs and the two clock comment edits
  likewise leave all data terms unchanged.
* I ran `SW_MEM_GB=4 SW_TIMEOUT=1800 swarm/sw run X338 -u swarm/X338/replay.py`
  at the review tip. [The driver](replay.py) starts without Data or the
  generated `ConicFifthValues`, checks each producer's exit and compares
  emitted files with the checkout. All **48 generators, 202 data modules and
  235 outputs** matched byte for byte, including the four-stage 23K release
  with eight tables and one application. This confirms [the writer's replay](replay.txt)
  with the wider Python Jacobian cutoff.

I repeated the following cached build on cores 4–5 with a 4 GB cap. Lake
reported success for 7,365 jobs. Replayed linter warnings concern unchanged
double-series and CK libraries.

```sh
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X338 lake build \
  QS.Lib.PressureInputShape QS.Lib.PressureInputEqv QS.Lib.PressureInputFourth \
  QS.Lib.ClockCurveExclusionCurve QS.Proofs.FullSpeedTestChain \
  QS.Proofs.ProfileForceFreeAssembly QS.Proofs.ForceFreeExampleFilling \
  QS.Proofs.QuasisymmetricMarking_witness QS.Proofs.Rigidity_witness QS.Proofs.PressureP6Pi \
  QS.Tests.CauchyKovalevskayaWitness QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces \
  QS.Tests.ParticularInterfaces QS.Tests.DefiniteCircleInterfaces QS.Tests.PropagationInterfaces
```

My `#print axioms` probes returned exactly `propext`, `Classical.choice` and
`Quot.sound` for each of the following names under `QS`. This includes the
nine in [checks.txt](checks.txt).

* `ClockCurve.reduce_at`, `PressureInput.rep_bf`, `PressureInput.rep_shape`, `PressureInput.rep_row`
* `FullSpeed.no_zero0`, `FullSpeed.no_zero1`, `FullSpeed.regular_tests_excluded`
* `ProfileForceFree.of_charts`, `ForceFreeExample.force_free_ff`, `ForceFreeExample.mult_varies`
* `QuasisymmetricMarking_witness.proof`, `Rigidity_witness.proof`, `Pressure.P6.pi`, `CK.wave_witness`

## English witnesses and guide

I resolved 1,373 local Markdown links from the package guides, register and
statements, including 486 heading references and 71 line references. The
[guide](../../lean-pressure/README.md#checking-the-top-theorem) gives the right
two targets and leaves time open. I count 4,318 modules for the proof, 24
for the witness and 4,332 together, including roots and excluding `QS.lean`
and Mathlib. The [diagram and explanation](../../lean-pressure/DEPENDENCIES.md)
agree with the split in 29′, the use of 41 on the inner solid and continuation
of its rotation before B5 and B6.

* [26′](../../lean-pressure/statements/CubicFirstConic.md#witnesses) preserves
  controls 2 and 3 of 26. In [X158 S](../X158/sharpness.md#existence-and-uniqueness-at-p5),
  `n = 2ω`, the wave has `U = 0`, `V = b_C > 0`, and the derivative of
  `K = A + √(A²−1) cos(2ωl)` is nonzero between the indicated turns.
  The sign in 19 gives the omitted residual `a₃₁/5`. With `gn = 1` all four
  late unit pairs are permitted and leave P4 unchanged.
* [29′](../../lean-pressure/statements/PressureP5Rigidity.md#witnesses) keeps
  the interval data and selection rule of 29, the [X87 helix](../X87/helix.txt)
  and the quadratic control of 25 and 29. The helix has nonzero shear jets
  and P6. In [X164](../X164/controls.md#the-two-tests-on-one-conic),
  `Kσ = kDk/n`, so the quadratic is `iV(K−A−iKσ)` with squared amplitude
  `V²(A²−1) > 0`. Both unit quartics obey the denominator-two rule.
  [The witness](../../lean-pressure/QS/Proofs/PressureP5Rigidity_witness.lean)
  uses 19π and 23F on one representation to refute Π. Conversely, 30 and its
  interface test take `⟨h6.1, h6.pi⟩` on the same pairs from 19. Uniqueness
  on each conic subarc uses only Q₅, C₅₂ and C₅₃, including across turns.
* [B5](../../lean-pressure/statements/QuasisymmetricMarking.md#witnesses)
  uses **one quarter of the field of 43 at int-RX**, with unchanged label,
  solid, core, regular interval and zero pressure. Put `F = H(s)/4 = √(1−2s)`.
  Projecting [Lean's Cartesian field](../../lean-pressure/QS/Proofs/ForceFreeExampleField.lean#L24)
  gives `(−2(2−q)z/R, F/R, q−1−2z²)`, hence unit strength on the core.
  Its curl has components `(8(2−q)z/(RF), −4/R, −4(q−1−2z²)/F)`.
  Thus `μ = −4/F = −16/H(s)`, unchanged under the rescaling. The two
  [off-core radii](../../lean-pressure/QS/Proofs/ForceFreeExampleFilling.lean#L82)
  11/10 and 6/5 at zero height give distinct labels and multipliers.
  [The witness](../../lean-pressure/QS/Proofs/QuasisymmetricMarking_witness.lean)
  uses this field and its rotation. The leaf construction also serves 30's witness.

## Simplifications in decreasing order of value

These are proposals only. The module counts below come from changing edges
in a copy of the import graph in memory.

1. **Exclude Slow immediately at level three.** Both callers of `conics5`
   discard the last equality from `reduce_at`. Retain it as in
   [X334 item 1](../X334/REVIEW.md#simplifications-worth-considering).
   The only slots are 11, 22, 31 and 33. `Slow` excludes 11, 22 and 33
   by `NoEarly` and excludes 31 separately, contradicting activity.
   Drop [Spin from slow_v onward](../../lean-pressure/QS/Proofs/ClockCurveExclusionSpin.lean#L99)
   and replace imports of `ClockSpinEstimates`, `ClockCurveExclusionSlowEnd`
   and `ClockCurveExclusionMixedRate` by `ClockCurveExclusionWeakRate`.
   That retains `FiniteOrd.mixed` and `SpinTop.rates` for Full. The top
   closure goes from 4,318 to 4,287 and the all-root union from 4,646 to
   4,615, **31 modules and 2,838 lines**. Keep `ClockEndBalanceSlowLast`
   for the local missing-pair argument.
2. **Make the internal [Curve](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean)
   use level three throughout.** Only 25E and 25C construct it now.
   Remove the level-four reduction, level case split, `ZeroFrame.four`,
   fifth-column increment consequences and obsolete `Half`, `Matched`,
   `LocalType` and `classification`. Keep their P5 replacements.
   Preserve the general frozen 24, the physical P6 rows of 19 and the
   allowed quartic modes. This change subsumes carrying the equality in item 1.
3. **Remove the unused unrestricted Q₄ table path.** The charts transfer
   C₄₂ and C₄₃. The `rowQ4` identity is conditional since the direct check
   was retired. Its separate weight test still runs. Removing that test
   and the wide-only lemmas in `ClockDiskInputBase`, importing
   `ClockDiskInputCurve` directly there, would free `ClockDiskInputWide`,
   `ClockDiskInputQ4`, `ClockDiskInputQ4Curve` and `ClockDiskInputRowQ4`
   from both closures, including a 1.92 MB table. Retire its generator and
   replay entry together. Keep the actual P5 equation Q₄.
4. **Use one slope in the bounded cases.** After item 1, `Full.exclude`
   forces a bounded end. Its signature rules out any full end via
   `SmallType5.no_full`. Each bounded alternative gives the same slope
   `Δ + 1/2`. Use `bounded_conic` once as in X334 item 2.
5. **Share the small lemmas.** Keep the four generic reading and evaluation
   helpers in `QuarticExampleRoot` with a direct import of
   `QuarticExampleSubstitution`. This permits retiring the particular root,
   its table and generator without affecting the two clock examples.
   Share `PressureP5Early.rowsAt` with `P5.taylorRowsThrough` in a light module,
   generalize `Quartic.spin_of_pair` in the degree, and drop the unused
   P6 Taylor extension. The single caller of `DefiniteCircle.of_physical_rows`
   could pass 29′ directly to `normalizedData` as [X337 suggested](../X337/REVIEW.md#simplifications-and-remaining-work).

## Remaining verification

The five expensive comment-only modules in [the writer's report](result.md)
were checked by source comparison here. The top theorem, full downstream
rebuild, timing and combined package audit remain with ORCH (clean job
33987179 at `022611c`). I did not wait for that job, run a package audit
or comparator, implement the simplifications, or change any frozen source.

Targeted Lean evidence

`Lean: QS.ProfileForceFree.of_charts, commit ee69813e4e6b697863aa93aaf7cba2f8c09f2492, check passed`

`Lean: QS.PressureInput.rep_bf, commit ee69813e4e6b697863aa93aaf7cba2f8c09f2492, check passed`

`Lean: QS.FullSpeed.regular_tests_excluded, commit ee69813e4e6b697863aa93aaf7cba2f8c09f2492, check passed`
