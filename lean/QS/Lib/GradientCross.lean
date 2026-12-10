module

public import QS.Defs.FieldFunctions
public import Mathlib.Analysis.Calculus.ContDiff.Defs
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Smooth gradients, the divergence of their cross product and the scalar product rule. -/

public section

namespace QS

open scoped ContDiff
open NWitness

theorem inner_cross_cross (a b c d : E3) :
    inner ℝ (cross a b) (cross c d) =
      inner ℝ a c * inner ℝ b d - inner ℝ a d * inner ℝ b c := by
  simp [inner_eq, cross_eq]
  ring

theorem contDiffAt_gradient {f : E3 → ℝ} {x : E3} (hf : ContDiffAt ℝ ∞ f x) :
    ContDiffAt ℝ ∞ (gradient f) x := by
  let D : (E3 →L[ℝ] ℝ) →L[ℝ] E3 := (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearEquiv.toContinuousLinearMap
  exact D.contDiff.contDiffAt.comp x (hf.fderiv_right (m := ∞) (by simp))

theorem contDiffAt_cross {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {f g : E → E3} {x : E} (hf : ContDiffAt ℝ ∞ f x)
    (hg : ContDiffAt ℝ ∞ g x) : ContDiffAt ℝ ∞ (fun y => cross (f y) (g y)) x := by
  apply contDiffAt_euclidean.2
  have h := contDiffAt_euclidean.1 hf
  have k := contDiffAt_euclidean.1 hg
  intro i
  fin_cases i <;> exact ContDiffAt.sub ((h _).mul (k _)) ((h _).mul (k _))

theorem differentiableAt_cross_of_factors {f g : E3 → E3} {x : E3} (hf : DifferentiableAt ℝ f x)
    (hg : DifferentiableAt ℝ g x) : DifferentiableAt ℝ (fun y => cross (f y) (g y)) x := by
  apply differentiableAt_euclidean.2
  intro i
  have h := fun j => (hasFDerivAt_component hf j).differentiableAt
  have k := fun j => (hasFDerivAt_component hg j).differentiableAt
  fin_cases i <;> exact DifferentiableAt.sub ((h _).mul (k _)) ((h _).mul (k _))

theorem gradient_partial_symm {f : E3 → ℝ} {x : E3} (hf : ContDiffAt ℝ ∞ f x) (i j : Fin 3) :
    partialDeriv (gradient f) x i j = partialDeriv (gradient f) x j i := by
  let D : (E3 →L[ℝ] ℝ) →L[ℝ] E3 := (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearEquiv.toContinuousLinearMap
  have hD := (hf.fderiv_right (m := 1) (by simp)).differentiableAt one_ne_zero
  have he : fderiv ℝ (gradient f) x = D.comp (fderiv ℝ (fderiv ℝ f) x) :=
    (D.hasFDerivAt.comp x hD.hasFDerivAt).fderiv
  have happ (l : E3 →L[ℝ] ℝ) (k : Fin 3) : D l k = l (EuclideanSpace.single k 1) := by
    have h := InnerProductSpace.toDual_symm_apply (𝕜 := ℝ) (E := E3) (y := l) (x := EuclideanSpace.single k 1)
    calc
      _ = inner ℝ (D l) (EuclideanSpace.single k 1) := by simp [PiLp.inner_apply, PiLp.single_apply]
      _ = _ := h
  simp only [partialDeriv, he, ContinuousLinearMap.comp_apply, happ]
  exact hf.isSymmSndFDerivAt (by simp) _ _

theorem divergence_cross_gradients {f g : E3 → ℝ} {x : E3}
    (hf : ContDiffAt ℝ ∞ f x) (hg : ContDiffAt ℝ ∞ g x) :
    divergence (fun y => cross (gradient f y) (gradient g y)) x = 0 := by
  have h := (contDiffAt_gradient hf).differentiableAt (by simp)
  have k := (contDiffAt_gradient hg).differentiableAt (by simp)
  simp only [divergence, Fin.sum_univ_three, partialDeriv, fderiv_cross h k]
  simp [cross_eq]
  have s := gradient_partial_symm hf
  have t := gradient_partial_symm hg
  unfold partialDeriv at s t
  rw [s 1 0, s 2 0, s 2 1, t 1 0, t 2 0, t 2 1]
  ring

theorem divergence_fun_smul {f : E3 → ℝ} {V : E3 → E3} {x : E3}
    (hf : DifferentiableAt ℝ f x) (hV : DifferentiableAt ℝ V x) :
    divergence (fun y => f y • V y) x = fieldDeriv V f x + f x * divergence V x := by
  unfold fieldDeriv
  have he : V x = V x 0 • EuclideanSpace.single 0 1 + V x 1 • EuclideanSpace.single 1 1 +
      V x 2 • EuclideanSpace.single 2 1 := by ext i; fin_cases i <;> simp
  conv_rhs => lhs; rw [he, map_add, map_add, map_smul, map_smul, map_smul]
  simp [divergence, partialDeriv, fderiv_fun_smul hf hV, Fin.sum_univ_three]
  ring

end QS
