# M222 result: the differential order at infinity in three parameters

**GAP: none.**

## Statement

`QS.MomentField.exists_puiseux_order` (`lean-pressure/QS/Lib/MomentFieldPuiseux.lean`): **proved**,
without named `sorry` lemmas. `#print axioms` gives `propext, Classical.choice, Quot.sound`.
The statement, the interface (`IsCoordDerivs`) and the consumer (`QS.Proofs.MomentFieldDegree`)
are unchanged; the consumer builds. Edits to the existing module: the proof, its imports
(`MomentFieldPuiseuxBound`, `MomentFieldValuationCoords`) and the status comments.
`lean-pressure/check.sh` passes on the last commit.

The scope asked for is kept: the coordinate derivations `∂_s, ∂_t, ∂_z` on
`F = ℝ(i, s, t, z, h)`, the chain rule for every derivation `D` of `K` killing `ℝ` and `i`
(arbitrary velocities `D s, D t, D z`), and the three order bounds.

## Proof structure (new modules, `lean-pressure/QS/Lib/`)

1. **Order.** M218's `exists_order_pole_of_algebraicIndependent`: an order of `K`, trivial on
   `k = ℝ(i, s, t)`, with `ord z = -1`.
2. **Derivations** (`MomentFieldPuiseuxExtend`, `MomentFieldPuiseuxCoords`). A derivation of `L`
   extends along `L ⊆ L(x)` (`exists_derivOn_adjoin_transcendental`, any value at `x`;
   `exists_derivOn_adjoin_algebraic`, characteristic zero). `exists_coordDeriv` builds
   `a∂_s + b∂_t + c∂_z` along `ℝ(i) ⊆ ℝ(i, s) ⊆ ℝ(i, s, t) ⊆ ℝ(i, s, t, z) ⊆ F`. `chain_rule`:
   `D - (D s)∂_s - (D t)∂_t - (D z)∂_z` kills `ℝ, i, s, t, z`, hence `h` (separable minimal
   polynomial), hence `F`.
3. **Order bounds** (`MomentFieldPuiseuxBound.ordGe_coordDerivs`) from one general lemma,
   `ordGe_derivOn_of_isAlgebraic`: if `ord` is trivial on a subfield `k`, `ord z = -1`, `h` is
   algebraic over `k(z)`, and `d` is a derivation of `k(z, h)` with `d(k) ⊆ k` and `d z = μ z`,
   `μ ∈ k`, then `ord (d f) ≥ ord f`. Applied with `μ = 0` to `∂_s, ∂_t` and with `μ = 1` to
   `θ = z∂_z`, which gives `ord (∂_z f) ≥ ord f + 1`.
4. **Proof of the general lemma.**
   - Transport `F` into `AlgebraicClosure K` and extend `ord` there (M218's
     `exists_isOrder_extend_general`).
   - In an algebraically closed `K` (`MomentFieldPuiseuxCore.ordGe_derivOn_core`), let `k̄` be the
     elements algebraic over `k` and `E₁ = k̄(z, h)`. `MomentFieldPuiseuxPlace` supplies:
     - a uniformizer `π`, `ord π = 1/e` (`exists_uniformizer_core`: ties in minimal polynomials of
       degree `≤ [E₁ : k̄(z)]`, integer orders on `k̄(z)`);
     - residue field `k̄` (`exists_residue_core`);
     - a separable relation over `k(π)` with coefficients of order `≥ 0` for every `g ∈ E₁`
       (`exists_relation_core`, exchange in Mathlib's algebraic matroid).
   - Approximation of units by `k̄[π]` (`exists_approx`). Only finitely many constants `T ⊆ k̄` are
     used, so `d` extends to `F(T)` and keeps `k' = k(T)`.
   - M221's continuity argument on `k'(π)` (`MomentFieldPuiseuxLocal`), then a **bootstrap**:
     - with `δ₀ = min(0, ord dπ)`, continuity gives `ord dU ≥ δ₀` for the unit `U = z⁻¹/πᵉ`;
     - `e dπ/π = -μ - dU/U` then gives `ord dπ ≥ ord π`;
     - for `f = πʲu`, continuity with `δ = 0` gives `ord du ≥ 0`, so `ord df ≥ ord f`.

## Departures from the source

X156/rigidity §2 (Kedlaya) embeds `F` in Puiseux series `k̄((w^{1/e}))` and differentiates
termwise. I used no series and no completion: steps 3 and 4 above stand in for the embedding and
for termwise differentiation. The bounds hold at **every** place over `z = ∞` that is trivial on
`k`, not only at the Puiseux place.

## Proposed changes to frozen statements

None.

## Observations

- After this lane, `check.sh` lists only two `sorry` dependencies for statement 10
  (`QS.PeriodicMomentRigidity.proof`): `QS.MomentField.exists_power_rule` (M221) and
  `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`. `exists_puiseux_order` no longer appears.
- `[CharZero K]` in `exists_puiseux_order` is automatic: `K` is a field with `Algebra ℝ K`, so
  `algebraMap ℝ K` is injective. It is harmless.
- These lemmas are reusable:
  - `ordGe_derivOn_of_isAlgebraic` holds for any subfield `k`, any number of parameters and any
    `μ ∈ k`.
  - `exists_derivOn_adjoin_transcendental/algebraic` extend derivations generically.
  - `acl` / `acl_exchange` (`MomentFieldPuiseuxPlace`) is a short wrapper around
    `AlgebraicIndependent.matroid` for exchange arguments.
- Some of M221's lemmas live on another branch, so I copied them under the namespace
  `QS.MomentField.Puiseux`: `exists_tie`, `exists_relation'`, `ge_sum_pow_sub`, `ge_natCast` and
  the continuity lemma `ordGe_derivOn_of_relation`, which I adapted to derivations of subfields.
  They can be deduplicated once both lanes are merged.
- Mathematical issues found: none.
