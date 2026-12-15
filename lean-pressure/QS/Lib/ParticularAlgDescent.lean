module

public import QS.Lib.ParticularAlgNil

/-! Recover a rational specialization on the degree-zero field
from a transcendental third slot of the fast recurrence. -/

@[expose] public section

namespace QS.ParticularAlg

open Polynomial LaurentSeries HahnSeries

noncomputable section

/-- Specialization at the transcendental R of the last fast comparison.
The target is the rational function field, before taking any further
algebraic extension. -/
def FastPlace (N : ℂ⸨X⸩) : Prop :=
  ∃ (φ : orbit N →ₐ[ℂ] RatFunc ℂ) (H : RatFunc ℂ) (e a b d A B D : ℂ),
    FastEquations (algebraMap ℂ[X] (RatFunc ℂ) X) H (φ (start N)) e a b d A B D

theorem Spectrum.no_fast_place {a : Spectrum ℂ⸨X⸩} {w : ℝ} (hw : w ≠ 0)
    (ha : a.Eigen w) : ¬FastPlace a.value := by
  rintro ⟨φ, H, e, b₁, b₂, b₃, A, B, D, h⟩
  rw [← image_value hw ha φ] at h
  exact (image hw ha φ).not_fast h


namespace Fast

variable {F : Type} [Field F] [Algebra ℂ F] {N : ℂ⸨X⸩} {E : Expansion N F}
  {X U : F⸨X⸩} {K : IntermediateField ℂ F}

structure Comparison (E : Expansion N F) (X U : F⸨X⸩) : Prop where
  recurrence : Recurrence E.L X E.V U
  rlog : E.L (E.L (U.coeff 3)) = 0
  hlog : E.L (E.L (U.coeff 4)) = 0
  pair : ∃ e a b d A B D, FastEquations (U.coeff 3) (U.coeff 4) (E.n.coeff 0) e a b d A B D

private theorem pullback {R H W : F} {e a b d A B D : ℂ}
    (hr : Transcendental ℂ R) (he : FastEquations R H W e a b d A B D)
    {h w : RatFunc ℂ} (hh : rat hr h = H) (hw : rat hr w = W) :
    FastEquations (algebraMap ℂ[X] (RatFunc ℂ) Polynomial.X) h w e a b d A B D := by
  have hi : Function.Injective (rat hr) := (rat hr).injective
  refine ⟨he.nonzero, hi ?_, hi ?_⟩
  · simp only [map_sub, map_add, map_mul, map_pow, map_ofNat, map_zero, root, hh,
      (rat hr).commutes]
    exact he.m8
  · simp only [map_sub, map_add, map_mul, map_pow, map_ofNat, root, hh, hw, (rat hr).commutes]
    exact he.n7

theorem Comparison.descend (h : Comparison E X U) (hg : Generated E.L X E.V U E.n)
    (hp : PoleBound N)
    (hr : Transcendental ℂ (U.coeff 3)) : FastPlace N := by
  obtain ⟨e,a,b,d,A,B,D,he⟩ := h.pair
  have hl := horizontal_range hr (slope_zero he (E.horizontal hp) h.rlog h.hlog)
  have hh := fourth_mem hr he
  have h₀ := h.recurrence.all (K := (rat hr).fieldRange) hl (root_mem hr) hh
  have hn : Good (rat hr).range E.n := ⟨E.regular hp, hg.over
    (fun a h => by rw [hl _ h]; exact zero_mem _)
    (fun i => (h₀ i).1) (fun i => (h₀ i).2.1) (fun i => (h₀ i).2.2)⟩
  let φ := E.coeffZero hl (show Over (rat hr).range E.V from fun i => (h₀ i).2.1) hn
  let σ := AlgEquiv.ofInjective (rat hr) (rat hr).injective
  obtain ⟨H,hH⟩ := hh
  refine ⟨σ.symm.toAlgHom.comp φ, H, e,a,b,d,A,B,D, pullback hr he hH ?_⟩
  change rat hr (σ.symm (φ (start N))) = E.n.coeff 0
  exact congrArg Subtype.val (σ.apply_symm_apply (φ (start N)))

theorem Comparison.algebraic (h : Comparison E X U)
    (hg : Generated E.L X E.V U E.n) {a : Spectrum ℂ⸨X⸩} {w : ℝ}
    (hw : w ≠ 0) (ha : a.Eigen w) (he : a.value = N) : IsAlgebraic ℂ (U.coeff 3) := by
  by_contra ht
  have hp : PoleBound N := he ▸ Spectrum.poleBound hw ha
  exact Spectrum.no_fast_place hw ha (he.symm ▸ h.descend hg hp ht)

end Fast

end

end QS.ParticularAlg
