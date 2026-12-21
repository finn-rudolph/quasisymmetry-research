# X332 proof review

Reviewed `4208b2a98abf814a441306ac1bd50229262efc41` against `3737a65`,
[the report](result.md) and [the writer's checks](checks.txt).

**ACCEPTED for 25F and the helpers.** The three splits preserve all 38
theorem names and texts, and the P5 chain is free of X313's cut. **Two
qualifications remain.** The literal visibility promise in
[NL2b §3.1](../M329/NL2b.md#31-three-splits-moves-only-before-any-curve-edit)
fails for unused names. The cached build of the old route is pending.

## What the splits preserve

I compared the fully qualified names, theorem commands through the end
of each proof, and enclosing variables, `include` and public sections.
Of 13 theorems in Bounded, 19 in Local and 6 in Filters, 29 stay put
and 9 move verbatim. The implicit curve and explicit place in LocalSix
agree with the original section. The unused `hs` is unchanged.

- Bounded publicly imports BoundedCore, which carries `Signed.full_zero`,
  `spin_value` and the three profiles. Both Bounded and Local see all five.
- LocalSix publicly imports Local and Bounded. It carries
  `EndPlace.bounded_parameters`, `bounded_pole` and `local_type`, and
  exports all 32 original Bounded and Local theorems.
- FullExclude publicly imports Spin and carries `Full.exclude`. Filters
  publicly imports FullExclude and LocalSix. Its `exclude` still sees
  `local_type` and `Full.exclude`. All 38 remain available to
  `QS.Proofs.ClockCurveExclusion` through its unchanged plain import of Filters.

**Visibility exception.** [Local line 14](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean#L14)
now imports only the core of Bounded, losing its eight fifth-order
theorems. [Mixed line 3](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean#L3)
still publicly imports Local, so it gets 16 of Local's original 19
theorems. For example, it cannot see `EndPlace.local_type`. Counting
Bounded too, Mixed, Branch and Spin each see 21 of the former 32.
I compared direct imports followed by public edges and searched these
modules for every lost name. No remaining use lost its import path.
This is the separation prescribed by §3.1. Re-exporting LocalSix from
Mixed would reintroduce the cut. ORCH should distinguish preservation
for actual callers from preservation of every former re-export.

I reran `bash swarm/X332/check_splits.sh` and independently reconstructed
the 101 modules from the X313 edge removals at the PressureRigidity root,
matching [price.txt](../X313/price.txt). Following **all** QS imports,
Local, Mixed, Branch and Spin each went from 27 cut modules to zero.
Their new closures contain 819, 892, 920 and 1,007 modules respectively,
including the root. BoundedCore, FullExclude, 25F and both helper modules
also avoid all 101 and Bounded, LocalSix and Filters. No Curve edit.

## 25F and helper checks

The [statement](../../lean-pressure/QS/Statements/ConicCubicFrequency.lean)
and the eight QS modules defining its inputs match their frozen hashes.
I printed the proposition and checked an explicit Lean example using
the type from [NL2a §5](../M329/NL2a.md#5-25f--coniccubicfrequency-proposed)
and `QS.ConicCubicFrequency.proof`. **No `CompatibleOn`** is assumed.
`RegularOn` gives the oscillator laws. The only row assumed is C₄₃ = 0.
There is no extra condition on shear, selection, quartics or other rows.

The [proof](../../lean-pressure/QS/Proofs/ConicCubicFrequency.lean#L274)
uses 19's second clause on regular data. The increment has the correct
sign, giving a₃₁ − 3a₃₃ = 5 C₄₃(d.without 3). Openness lets derivatives
pass to the analytic periodic extensions. Since √(A²−1) < A, curvature
and its reciprocal extend globally. At type 1 the quadratic has the
required period. Otherwise it is absent. Companion 20's `radial_low`
and `Inputs.column` need only degrees through three for this column.
The identity theorem transfers the signed period π/ω from the extension
to the wave even on short arcs. In angle nℓ the shift is aπ for either
sign of n. At a = 1 the sum changes sign and vanishes, so it also has
period 4π/3. For both a = 1 and a = 4/3 the third harmonic is fixed
under this shift. The first is therefore fixed too, yet averaging its
opposite shifts gives −1/2 times its value. This forces the first to
vanish, and at type 1 the third also vanishes. A quarter turn recovers
each second component. Type 2 claims no exclusion. There is no new
certificate method or generated data.

I repeated the cached `swarm/sw lean-pressure X332 lake build` of
`QS.Proofs.ConicCubicFrequency`, `QS.Lib.PressureSubarc` and
`QS.Proofs.CubicFirstExclusionTaylor`. All ten axiom queries in
[checks.txt](checks.txt) returned only `propext`, `Classical.choice` and
`Quot.sound`. They cover 25F, the six subarc and activity lemmas, both
Taylor lemmas and `LowerAlgebraicAt.curvature_algebraic`. Inactivity
propagates by constancy of one pair's squared norm. P5 gives Riccati
and six rows at r = 3, and P6 adds four at r = 4. The generalized
curvature lemma retains compatibility for clock recovery at 2 ≤ r ≤ 4.
I tested the restricted P5 application at r = 3 and separately elaborated
the exact `CubicFirstExclusion.through_four` and `of_companions` commands
with their stated companion hypotheses, including the updated r = 4
call. Both commands also returned only the three standard axioms.

The inherited 25F placeholder is closed. I found no new or inherited
open lemma in these checked proofs, no mathematical GAP and no proposed
change to a frozen file.

Lean: QS.ConicCubicFrequency.proof, commit 4208b2a98abf814a441306ac1bd50229262efc41, check passed (targeted build and axioms).

## Outstanding validation

**REQ X332/splits** at `0836bd28b4ee851214689efffe43182b003402bc`
is still pending after the login expired. Only the independent 25F proof
changed in Lean since that pin. Its placeholder there is outside the job's
targets. I confirmed 158 local oleans missing under Spin. The older-cache
previews and renamed declarations cannot validate the split.

The [driver](cluster/build.sh#L30) must still confirm that all six split
files and the chain through Spin elaborate with the actual imports and
names, that old 25 and 26 build with the generalized helper, and that
the selected declarations and both roots have only the standard axioms.
Inspect the printed lists since the script specifically rejects `sorryAx`.
Return the per-target timings and peak RSS. A pass cannot restore lost
re-exports. ORCH retains the combined pre-merge check. I ran no package
audit or comparator.
