# M241 · result: rotation near a circular magnetic axis (40)

No GAP. No frozen statement changed, none proposed.

## Statement

| Statement | Status |
|---|---|
| 40 `QS.CircleRotation.proof` (`lean-pressure/QS/Proofs/CircleRotation.lean`) | **proved from its inputs.** `QS.circleRotation_of_inputs` (`QS/Proofs/CircleTubeMain.lean`) proves `PrimitiveRanks → ClosedFrenetCircle → ResonantAzimuthal → NonzeroPairingJoin → FormalRotation → BinormalTraceRotation → BinormalKernelRotation → ZeroHessianRotation → CircleRotation` with axioms `propext`, `Classical.choice`, `Quot.sound` only. `CircleRotation.proof` applies it to the eight `X.proof` terms. It is open only through the frozen inputs whose proofs are still whole-proof `sorry` in their own files: 32, 33, 36, 37, 38, 39. 06 and 08 are proved. I added no `sorry` lemma. |

The check's status table reads `QS.CircleRotation.proof … sorry: QS.BinormalKernelRotation, QS.BinormalTraceRotation,
QS.FormalRotation, QS.NonzeroPairingJoin, QS.ResonantAzimuthal, QS.ZeroHessianRotation`.

### How each open input is used

| Input | Used for | Exact use |
|---|---|---|
| 32 `ResonantAzimuthal` | resonant branch | on `U \ Γ` (band from the filling) with a band interval of zero speed: one (o', e'), ‖e'‖ = 1, with `MatchesRotationOn` there. The constant c, the leaf invariance and the field formula are not used. |
| 33 `NonzeroPairingJoin` | resonant branch | at each point t of J = I ∩ (−∞, t₁) in the closure of the agreement set, with band interval J and agreement on `J ∩ Ioi t` (the side above). Only that side is used. A t ≠ 0 comes from the positive-pairing cutoff. |
| 36 `FormalRotation` | dense branch | the first conjunct: a signed normal n ∈ {e, −e} with `MatchesRotationToAllOrders Γ K o n`. Flatness of the current defect is not used. |
| 37 `BinormalTraceRotation` | dense branch | when ⟨n, H_x n⟩ ≠ 0 at some x ∈ Γ (any rank). |
| 38 `BinormalKernelRotation` | dense branch | rank one with all ⟨n, H_x n⟩ = 0; H_x n = 0 follows from symmetry and semidefiniteness of 06. |
| 39 `ZeroHessianRotation` | dense branch | rank zero. 40 is not an input of 39. |

Proved inputs: 06 `PrimitiveRanks` (only the signature `HasPrimitiveSignature Γ K Ψ d σ`), 08 `ClosedFrenetCircle`
(only part 2, its `c = r` unused). Neither 34 nor 35 is used.

## Route (Lean modules, all new, prefix `CircleTube`)

1. `CircleTubeOrbit`. `coreOrbit_isConstantSpeedOrbit`: for x₀ ∈ Γ, v ↦ Φ v x₀ is an `IsConstantSpeedOrbit Γ K _ ‖K x₀‖`.
   Its period of 2π comes from `free`. It is injective on [0, 2π) because `SameAngle` there forces k = 0. It is C¹ via
   `velocity`, and its speed is constant since ‖K‖² = A₀²/F₀ on Γ from `generator` and `pairing`. `core_orientation`
   then gives n ∈ {e, −e} with K = n × (x − o) on Γ by 08. `exists_pairing_pos`: {x ∈ U : ⟨B, K⟩ > 0} is open and
   contains Γ, and `shrinking` gives t_c ∈ I with A > 0 on I ∩ (−∞, t_c).
2. `CircleTubeMain`: split on `DenseNonzeroSpeedNearCore I a`. Its negation, at the cutoff t_c, is a band interval
   of I ∩ (−∞, t_c) with a ≡ 0.
3. Resonant branch, `CircleTubeResonant`. 32 gives (o', e'). Pick t₁ in the zero interval. `matches_below` covers
   J = I ∩ (−∞, t₁). The set u = {t : ∃ τ < t, every level in (τ, t₁) agrees} is open and meets J. Its closure in J
   lies in u by 33 applied from above. J is preconnected, so J ⊆ u. Levels outside I are empty, which avoids side
   conditions. `eq_at_core_of_tube`: K = R' on Γ by continuity along x + εe, which leaves Γ for ε ≠ 0 and lies in
   `interior (inside …)` by `enclosed`. `rotationField_eq_of_eqOn_circle` then gives R' = R_{o,n}: the skew part of
   the difference kills the chords x₀ − o (via antipodes) and n × (x₀ − o) (a quarter turn), so it vanishes, and
   then the constant does too. Cutoff t₁.
4. Dense branch, `CircleTubeDense`. `near_of_dense`: 36 gives n. A nonzero binormal entry at some core point
   gives 37. Otherwise rank 2 contradicts `definite`, since n ⊥ K(x) by order zero of the formal agreement.
   Rank 1 gives H n = 0 (`apply_eq_zero_of_semidefinite`, a quadratic test at t = −b/(|c|+1)), hence 38. Rank 0
   gives 39. `tube_of_near` gives the cutoff by `shrinking`.
5. `CircleTubeGeometry`: `isBandInterval_Iio`, `IsAngularFilling.isOpen_tube`. The tube is open at the core
   because it contains `interior (inside U Γ s t)` for a smaller t ∈ I. Also `IsAxisCircle.normal_unique`: the
   value on Γ fixes n among ±e.

### Where the route departs from the source (X185 result, "40, the speed alternatives")

- **Resonant branch, downward only.** The source extends equality to every level of I_* by the maximal interval
  and 33 at both ends. I put the cutoff inside the zero interval and extend downward only. 33 is used from one side.
  The conclusion only needs some cutoff.
- **08 only in the resonant branch.** In the dense branch the sign comes from 36. The positive-pairing cutoff is
  also needed only for 33. The dense test is `DenseNonzeroSpeedNearCore I a` as defined, not relative to I_*.
- **Identification of the rotation.** I use antipodes and the quarter turn instead of "two independent chords" in
  coordinates, with no basis of the plane needed. Continuity onto the core uses one off-plane ray.

## Interface tests

- New `QS/Tests/CircleTubeInterfaces.lean`, with every paper theorem an explicit argument, on both examples of
  41 with supplied normal −north:
  - The whole reduction `circleRotation_of_inputs` on both fields forces n = north ≠ −north (the opposite
    orientation).
  - The resonant branch alone (`tube_of_zero_interval`) on the speed-zero field gives n = north.
  - The dense branch alone (`near_of_dense`) on the speed −1, Hessian-rank-two field gives n = north.
- The existing tests are unchanged and build in the check. `CircleRotationInterfaces` covers 36 + 06 → 39, both
  witnesses of 39 (rank zero), and 40 with 35 on both examples. `CoreRotationInterfaces` covers the failure of
  density, the orientation of 36 into 37 and 38, and the rank-one witnesses of 37 and 38. `RotationMatchInterfaces`
  covers 08, 32 and 33 on both orientations. Rank 2 enters only through 37 or the contradiction. The rank split
  itself is inside `near_of_dense`, with no rank argument.

## Checks

- `swarm/sw lean-pressure M241 check.sh` passed on `1af01ca` (the proof) and on `7725c75` (the last Lean commit,
  with the lemma and tests). The final run had 173 rows (136 frozen) and 644 project files, 0 forbidden hits and
  build exit 0. The axiom audit passed, with `CircleRotation.proof` open through the six inputs above. Output:
  [check.txt](check.txt).
- No frozen file was edited and `lean/` is untouched. No register row is needed, since the new files are under
  `QS/Proofs/` and `QS/Tests/`. No file imports `QS.Proofs.CircleRotation` yet, so no consumer changed.

## Noticed

- **Hypotheses not needed in 40's proof** (beyond what the inputs use internally): `HasCoreData.axial`,
  `curvature_pos`, `value`, `critical`, the invariance fields and `commute`/`solenoidal` are used only through the
  inputs. The filling's `solid` is not used directly.
- **Reusable lemmas.** `rotationField_eq_of_eqOn_circle`, `IsAxisCircle.normal_unique`, `eq_at_core_of_tube`,
  `IsAngularFilling.isOpen_tube`, `isBandInterval_Iio`, `IsAngularFilling.regularBand`,
  `coreOrbit_isConstantSpeedOrbit` and `core_orientation` serve 41, where 08 orients the circles from 11, 16 and 30.
  `matches_below` (33 + connectedness, pairing without zeros) may help the lane of 35. `apply_eq_zero_of_semidefinite`
  is general.
- **Dependency order.** The proof of 40 imports the proofs of 32, 33, 36–39. Their future proofs must not import
  `QS.Proofs.CircleRotation` or `CircleTube*`, consistent with X185/REVIEW (39 independent of 40).
