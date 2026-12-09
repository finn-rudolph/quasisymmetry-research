module

public import QS.Defs.Levels
public import QS.Data.JetRowsL34
public import Mathlib.Analysis.Calculus.Gradient.Basic

@[expose] public section

namespace QS

open scoped ComplexConjugate

/-- The jets of the potential and the multipoles `c₃`, `c₄`: `swarm/M156/composition.tex` §1, (C1)
(= `swarm/M126/lane/result.md` Lemmas 4.1, 4.2 = `swarm/M145/hierarchy.md` (8), (10), (12) and §4);
`swarm/X64/lane/polys/README.md` (`c.txt`, `O.txt`).
Along a vacuum arc with `K ≠ 0`, in a parallel frame, for a potential `χ` of `B` and functions `h`, `w` that satisfy
the profile relation to infinite order at `(1, 0)`: the part of degree 1 of `χ` and the `ζ ζ̄` coefficient of its
part of degree 2 vanish (`q₁ = 0`, `P₂ = 0`); given level 2, the `ζ̄` coefficient of `(W - w(F, G))₁` is
`-12 i (K̄² c₃ - K̄² c₃*)`; given level 3, the `ζ̄²` coefficient of `(W - w(F, G))₂` is `-24 i K̄² (c₄ - c₄*)`,
where `K̄² c₃*` and `c₄*` are the stored polynomials `sextupole` and `octupole` at the axis data. -/
def Multipoles : Prop :=
  ∀ (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (a b : ℝ), IsVacuumArc N B σ (Set.Ioo a b) →
    ∀ χ : E3 → ℝ, (∀ x ∈ N, HasGradientAt χ (B x) x) →
      ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
        ∀ h w : ℝ × ℝ → ℝ, IsFormalProfile h w →
          (∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0) →
            (∀ s ∈ Set.Ioo a b,
              fibreCoeff χ σ e₁ e₂ s 0 1 = 0 ∧ fibreCoeff χ σ e₁ e₂ s 1 1 = 0) ∧
            (IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b) →
              ∀ s ∈ Set.Ioo a b,
                fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 =
                  -12 * Complex.I * (conj (complexCurvature σ e₁ e₂ s) ^ 2 * multipole χ σ e₁ e₂ 3 s
                    - rowAt JetRows.sextupole JetRows.sextupole_den B σ e₁ e₂ h w s)) ∧
            (IsLevel 3 B σ e₁ e₂ h w (Set.Ioo a b) →
              ∀ s ∈ Set.Ioo a b,
                fibreCoeff (residualW B w) σ e₁ e₂ s 0 2 =
                  -24 * Complex.I * conj (complexCurvature σ e₁ e₂ s) ^ 2 * (multipole χ σ e₁ e₂ 4 s
                    - rowAt JetRows.octupole JetRows.octupole_den B σ e₁ e₂ h w s))

end QS
