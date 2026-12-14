STATUS 16:50 | now: done, result.md written | since last: 40 proved from explicit inputs 06, 08, 32, 33, 36–39; normal uniqueness lemma; CircleTubeInterfaces on both examples; check.sh PASS on 7725c75 | next: none (open only via 32, 33, 36–39 in other lanes)

# M241 notes

Target: `QS.CircleRotation.proof` in `lean-pressure/QS/Proofs/CircleRotation.lean`.

## State

- `QS.circleRotation_of_inputs` (`QS/Proofs/CircleTubeMain.lean`): 06 → 08 → 32 → 33 → 36 → 37 → 38 → 39 →
  `CircleRotation`. Axioms: propext, Classical.choice, Quot.sound (no sorry).
- `QS.CircleRotation.proof` applies it to the `X.proof` terms. Open only through frozen inputs whose proofs
  are `sorry` in other lanes: 32, 33, 36, 37, 38, 39. 06 and 08 are proved.
- Modules: `CircleTubeGeometry` (circle, tube, band interval, continuity onto the core, two rotations equal on
  a circle), `CircleTubeOrbit` (core orbit is an `IsConstantSpeedOrbit`, 08 orientation, positive pairing
  cutoff), `CircleTubeResonant` (zero-speed branch: 32, 33, connectedness), `CircleTubeDense` (dense branch:
  36, 06, 37/38/39, semidefinite kernel lemma), `CircleTubeMain` (assembly).

## Plan (route)

1. Orientation on Γ (case 1 only): the core orbit `v ↦ Φ v x₀` is an `IsConstantSpeedOrbit`
   (period 2π from `free`, speed² = A₀²/F₀ from `generator` and `pairing`); 08 part 2 gives n ∈ {e, −e}
   with K = n × (x − o) on Γ.
2. Positive pairing: `{x ∈ U | ⟨B,K⟩ > 0}` is open and contains Γ; `shrinking` gives t_* with A > 0 on I ∩ (−∞, t_*).
3. Split: some band interval of I ∩ (−∞, t_*) with a ≡ 0 (case 1), or `DenseNonzeroSpeedNearCore I a` (case 2).
4. Case 1: 32 gives (o', e'); connectedness of J = I ∩ (−∞, t₁) (t₁ in the zero interval) with 33 gives
   K = R' on every leaf of J; continuity on Γ (Γ has empty interior, `enclosed`); two rotation fields equal on a
   circle coincide, so R' = R_{o,n}. Cutoff t₁.
5. Case 2: 36 gives n with formal agreement; 06 gives rank d and sign σ; nonzero binormal entry → 37;
   else d = 2 impossible (definite, n ⊥ K), d = 1 → H n = 0 by semidefiniteness → 38; d = 0 → 39.
   `shrinking` turns the neighborhood into a cutoff.
6. Bookkeeping: `IsBandInterval I (I ∩ Iio t₀)`, openness of the tube.
