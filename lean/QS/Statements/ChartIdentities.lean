module

public import QS.Defs.Levels
public import QS.Defs.TStarSystem
public import QS.Data.JetRowsL34
public import QS.Data.JetRowsW5
public import QS.Data.JetRowsH04

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

/-- The chart identities: `swarm/M156/composition.tex` §1, (C3)(ii) (X88 §1; graph [d25aee00];
`statements/N_proof_nodes.md` §4, (R1)), for `C^∞` functions and the four rows of (T*_4).
Let `K, K̄, g, ḡ, Q, Q̄` be `C^∞` complex functions on an interval (the barred ones independent) and `k` complex
constants, with (L2) and its barred form, `K ḡ - K̄ g = δ ≠ 0`, `K K̄ Q Q̄ ≠ 0`, and the rows C3 and `W₁₁` zero on the
interval. Then wherever `P = (t, c, d, a, u, v, η)` is a point of the chart, `P' = D(P)`; and if the rows
`H₀₃, W₁₂, W₂₁, H₀₄` are zero on the interval, then `R₀ = R₁ = R₂ = R₃ = 0` at `P`. -/
def ChartIdentities : Prop :=
  ∀ (K Kb g gb Q Qb : ℝ → ℂ) (a b : ℝ) (k : Constants ℂ),
    ContDiffOn ℝ ∞ K (Set.Ioo a b) → ContDiffOn ℝ ∞ Kb (Set.Ioo a b) →
    ContDiffOn ℝ ∞ g (Set.Ioo a b) → ContDiffOn ℝ ∞ gb (Set.Ioo a b) →
    ContDiffOn ℝ ∞ Q (Set.Ioo a b) → ContDiffOn ℝ ∞ Qb (Set.Ioo a b) →
    (∀ s ∈ Set.Ioo a b,
      HasDerivAt K (g s - 2 * Kb s * Q s) s ∧ HasDerivAt Kb (gb s - 2 * K s * Qb s) s ∧
      HasDerivAt g (k.hF * K s - 2 * gb s * Q s) s ∧ HasDerivAt gb (k.hF * Kb s - 2 * g s * Qb s) s) →
    (∀ s ∈ Set.Ioo a b, K s * gb s - Kb s * g s = k.dl) → k.dl ≠ 0 →
    (∀ s ∈ Set.Ioo a b, K s ≠ 0 ∧ Kb s ≠ 0 ∧ Q s ≠ 0 ∧ Qb s ≠ 0) →
    (∀ s ∈ Set.Ioo a b,
      jetValue JetRows.C3 JetRows.C3_den (curveJets K Kb g gb Q Qb k s) = 0 ∧
      jetValue JetRows.W11 JetRows.W11_den (curveJets K Kb g gb Q Qb k s) = 0) →
    ∀ s ∈ Set.Ioo a b, ∀ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (curveChartPoint K Kb g Q Qb s) →
      (∀ i : Coord, HasDerivAt (fun r => curveChartPoint K Kb g Q Qb r i) (φ (D k (coord i))) s) ∧
      ((∀ r ∈ Set.Ioo a b,
          jetValue JetRows.H03 JetRows.H03_den (curveJets K Kb g gb Q Qb k r) = 0 ∧
          jetValue JetRows.W12 JetRows.W12_den (curveJets K Kb g gb Q Qb k r) = 0 ∧
          jetValue JetRows.W21 JetRows.W21_den (curveJets K Kb g gb Q Qb k r) = 0 ∧
          jetValue JetRows.H04 JetRows.H04_den (curveJets K Kb g gb Q Qb k r) = 0) →
        ∀ j : Fin 4, φ (row k j) = 0)

end QS
