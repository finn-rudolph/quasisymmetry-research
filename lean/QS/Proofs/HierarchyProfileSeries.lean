module

public import QS.Proofs.HierarchyProfileWeight
public import QS.Proofs.HierarchyCompositionJets
public import QS.Proofs.HierarchyQuadraticSolve
import Mathlib.Tactic.IntervalCases

/-! The profile contribution to the higher rows expressed solely in terms of Taylor
arrays. Both profile differential constraints and their normalization at the axis are
part of the reduction. -/

@[expose] public section

namespace QS.Hierarchy

open DirectionalJets BishopTube ProfileJet ProfileJet.Fibre
open scoped ContDiff ComplexConjugate

abbrev Partials := ℕ → ℕ → ℝ

structure ProfileSeries where
  h : Partials
  L : Partials
  w₀ : ℝ

namespace ProfileSeries

def hLetter (P : ProfileSeries) : Letter → ℝ
  | .h i j => P.h i j
  | .L i j => P.L i j
  | .G => 0

def wLetter (P : ProfileSeries) : Weight.Sym → ℝ
  | .weight => P.w₀
  | .logJet i j => P.L i j

noncomputable def weight (P : ProfileSeries) (i j : ℕ) : ℝ := (Weight.jets i j).value P.wLetter

/-- Evaluation of a formal profile composition in Cartesian jets, transformed into the
coefficient of Z^i Z̄^j with the factorials of the frozen fibre coefficient. -/
noncomputable def composed (p f g : Partials) (i j : ℕ) : ℂ :=
  moment (fun a b => ((Composition.coefficient a b).value (fun
    | .u c d => f c d
    | .v c d => g c d
    | .profile c d => p c d) : ℝ)) i j

noncomputable def physical (h w : Plane → ℝ) : ProfileSeries :=
  ⟨fun i j => partialFG h i j (1,0),fun i j => partialFG (logProfile w) i j (1,0),w (1,0)⟩

theorem weight_physical {h w : Plane → ℝ} (hp : IsFormalProfile h w) :
    (physical h w).weight = fun i j => partialFG w i j (1,0) := by
  funext i j
  have e : (physical h w).wLetter = fun k => Weight.val w k (1,0) := by
    funext k; cases k <;> rfl
  rw [weight,e,Weight.partial_weight hp i j]

theorem composed_actual {q f g : Plane → ℝ} (hf : ContDiffAt ℝ ∞ f 0)
    (hg : ContDiffAt ℝ ∞ g 0) (hq : ContDiffAt ℝ ∞ q (f 0,g 0)) (z : (f 0,g 0) = (1,0)) (i j : ℕ) :
    taylorCoeff (fun y => q (f y,g y)) i j =
      composed (fun a b => partialFG q a b (1,0)) (fun a b => partialFG f a b 0)
        (fun a b => partialFG g a b 0) i j := by
  rw [moment_actual,composed]
  congr 1
  funext a b
  rw [Composition.partial_comp hq hf hg a b]
  congr 2
  funext k
  cases k with
  | u a b | v a b => rfl
  | profile a b => exact congrArg (partialFG q a b) z

/-- The profile relations on scalars. The logarithmic data of degree d, with j
G-derivatives, occupy position 10 + d(d+1)/2 + j in the row alphabet. -/
structure Normalized (P : ProfileSeries) (x : AxisLetters) (I : Set ℝ) : Prop where
  zero : P.h 0 0 = 0
  weight_ne : P.w₀ ≠ 0
  relation : ∀ i j, (profileDerivative i j).value P.hLetter = 0
  imaginary : ∀ s ∈ I, x s 0 = Complex.I
  weight_value : ∀ s ∈ I, (P.w₀ : ℂ) = 2*Complex.I*(x s 1*x s 6-x s 2*x s 5)
  pure_h : ∀ s ∈ I, ∀ i < 4, x s (7+i) = (P.h (i+1) 0 : ℂ)
  logs : ∀ s ∈ I, ∀ a b, 1 ≤ a+b → a+b ≤ 3 →
    x s (10 + (a+b)*(a+b+1)/2 + b) = (P.L a b : ℂ)

theorem physical_normalized {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3}
    {h w : Plane → ℝ} {a b : ℝ} (hv : IsVacuumArc N B σ (Set.Ioo a b))
    (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b)) (hp : IsFormalProfile h w)
    (l : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b)) {I : Set ℝ} {s₀ : ℝ}
    (hs₀ : s₀ ∈ I) (hi : I ⊆ Set.Ioo a b) :
    (physical h w).Normalized (axisJets B σ e₁ e₂ (profileConstants h w)) I := by
  have lower := (LevelTwo.proof N B σ a b hv e₁ e₂ hf h w hp).mp l
  refine ⟨?_,hp.w_ne_zero,?_,fun _ _ => rfl,?_,?_,?_⟩
  · exact (partialFG_zero_zero h (1,0)).trans (lower s₀ (hi hs₀)).2.2.2
  · intro i j
    have e : (physical h w).hLetter = fun k => letter h w k (1,0) := by
      funext k; cases k <;> rfl
    rw [e]
    exact value_profileDerivative hp i j
  · intro t ht
    change (w (1,0) : ℂ) = 2*Complex.I*(complexCurvature σ e₁ e₂ t*conj (axisG B σ e₁ e₂ t) -
      conj (complexCurvature σ e₁ e₂ t)*axisG B σ e₁ e₂ t)
    rw [← (lower t (hi ht)).2.2.1]
    apply Complex.ext <;> simp [Complex.mul_im,Complex.mul_re] <;> ring
  · intro _ _ i hi
    interval_cases i <;> rfl
  · intro _ _ a b hl hu
    have ha : a ≤ 3 := by omega
    have hb : b ≤ 3 := by omega
    interval_cases a <;> interval_cases b <;> first | omega | rfl

end ProfileSeries
end QS.Hierarchy
