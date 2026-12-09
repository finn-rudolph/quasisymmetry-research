module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile
public import QS.Defs.TStarSystem

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

/-- The bridge: `swarm/M156/composition.tex` §1, (C1), (C3), and §4, Lemma `lem:orbit` (a);
`statements/N_proof_nodes.md` §4, (R1); graph [64f35a61], [c0286807], [9229f3d5], [d25aee00]; for C^∞ pairs and the
four rows of (T*_4). English text `lean/statements/Bridge.md`.
Along an arc of the curve of a C^∞ pair, with `|B| = 1` and `Q ≠ 0` on it, in a parallel frame and with a profile
`(U, h, w)` around it: wherever the frame quotient `P` is a point of the chart, `P' = D(P)` and
`R₀ = R₁ = R₂ = R₃ = 0` at `P`, with `D` and the rows at the constants of the profile. -/
def Bridge : Prop :=
  ∀ (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
    ∀ (σ : ℝ → E3) (a b : ℝ), IsAxisArc γ B σ (Set.Ioo a b) →
      ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
        ∀ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile B U h w → σ '' Set.Ioo a b ⊆ U →
          (∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s ≠ 0) →
            ∀ s ∈ Set.Ioo a b, ∀ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (frameQuotient B σ e₁ e₂ s) →
              (∀ i : Coord, HasDerivAt (fun r => frameQuotient B σ e₁ e₂ r i)
                (φ (D (profileConstants h w) (coord i))) s) ∧
              ∀ j : Fin 4, φ (row (profileConstants h w) j) = 0

end QS
