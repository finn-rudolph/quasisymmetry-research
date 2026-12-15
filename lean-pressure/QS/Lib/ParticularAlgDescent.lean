module

public import QS.Lib.ParticularAlgNil
public import QS.Lib.ParticularAlgConstants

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

/-- A constant residual would itself be a spectrum with no
active terms. Hence a transcendental R forces L to vanish.
This needs no logarithmic degree estimates on H or R. -/
theorem kill_slope {R H W : F} {e a b d A B D : ℂ} {L : Derivation ℂ F F}
    (hd : DegreeOne F) (hr : Transcendental ℂ R)
    (he : FastEquations R H W e a b d A B D) (hn : L W = 0) : L R = 0 := by
  by_contra hl
  obtain ⟨c,hc⟩ := hd.scalar hn hl
  obtain ⟨p,hp⟩ := fourth_mem hr he
  let a₀ : Spectrum (RatFunc ℂ) :=
    ⟨∅, c, 0, 1, by simp, by simp, by simp, by simp⟩
  apply a₀.not_fast (pullback hr he hp _)
  simpa [a₀, Spectrum.value] using ((rat hr).commutes c).trans hc

theorem Comparison.descend (h : Comparison E X U) (hg : Generated E.L X E.V U E.n)
    (hp : PoleBound N) (hd : DegreeOne F)
    (hr : Transcendental ℂ (U.coeff 3)) : FastPlace N := by
  obtain ⟨e,a,b,d,A,B,D,he⟩ := h.pair
  have hl := horizontal_range hr (kill_slope hd hr he (E.horizontal hp))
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
    (hg : Generated E.L X E.V U E.n) (hd : DegreeOne F) {a : Spectrum ℂ⸨X⸩} {w : ℝ}
    (hw : w ≠ 0) (ha : a.Eigen w) (he : a.value = N) : IsAlgebraic ℂ (U.coeff 3) := by
  by_contra ht
  have hp : PoleBound N := he ▸ Spectrum.poleBound hw ha
  exact Spectrum.no_fast_place hw ha (he.symm ▸ h.descend hg hp hd ht)

end Fast

end

end QS.ParticularAlg
