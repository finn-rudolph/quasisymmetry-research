module

public import QS.Lib.ParticularAlgConstants
import Mathlib.Tactic.Ring

/-! Exclusion of a degree-one or degree-three angular branch on
z=0 in the completed fast surface. Only nondivisibility of one
homogeneous projection in the graded ring is needed. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open HahnSeries LaurentSeries

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {N : ℂ⸨X⸩} {E : Expansion N F}
  {X U : F⸨X⸩} {t Z R : F} {O : Subalgebra ℂ F⸨X⸩}

/-- The curve requires z t or z³ R to survive restriction. -/
structure Angular (O : Subalgebra ℂ F⸨X⸩) (t Z R : F) : Prop where
  z : single (1:ℤ) 1 ∈ O
  second : single (2:ℤ) Z ∈ O
  leading : ¬ ((∃ a ∈ O, single (1:ℤ) t = single 1 1 * a) ∧
    (∃ b ∈ O, single (3:ℤ) R = single 1 1 * b))

theorem Angular.excludes (h : Angular O t Z R) (ht : ∃ c : ℂ, algebraMap ℂ F c = t)
    (hr : ∃ a b : ℂ, R = algebraMap ℂ F a * Z + algebraMap ℂ F b) : False := by
  obtain ⟨c,rfl⟩ := ht
  obtain ⟨a,b,rfl⟩ := hr
  apply h.leading
  refine ⟨⟨_, O.algebraMap_mem c, ?_⟩,
    ⟨_, add_mem (mul_mem (O.algebraMap_mem a) h.second)
      (mul_mem (O.algebraMap_mem b) (mul_mem h.z h.z)), ?_⟩⟩
  · rw [constant_map, single_mul_single, add_zero, one_mul]
  · rw [constant_map, constant_map, single_mul_single, single_mul_single, single_mul_single,
      one_mul, mul_one, zero_add, zero_add, mul_add, single_mul_single, single_mul_single,
      one_mul, one_mul, single_add]
    rfl


/-- A nonzero resonant coefficient in the Riccati equation determines
t when the logarithmic derivation vanishes. -/
private theorem first_scalar {L : Derivation ℂ F F} (hd : DegreeOne F)
    (ht : L t = 0) {a b : ℂ} (ha : a ≠ 0)
    (hr : L R = algebraMap ℂ F a*t + algebraMap ℂ F b) :
    ∃ c : ℂ, algebraMap ℂ F c = t := by
  by_cases hn : L R = 0
  · refine ⟨-b/a, ?_⟩
    rw [map_div₀, map_neg, div_eq_iff ((map_ne_zero _).mpr ha)]
    rw [hn] at hr
    rw [mul_comm]
    exact (eq_neg_of_add_eq_zero_left hr.symm).symm
  exact hd.scalar ht hn

/-- The outputs of the order comparisons used in X158 §4.
P is L Z. No restriction on the absolute value of the residual. -/
structure Tests (E : Expansion N F) (X U : F⸨X⸩) : Prop where
  t : E.L (U.coeff 1) = 0
  zlog : E.L (E.L (E.V.coeff 2)) = 0
  rlog : E.L (E.L (U.coeff 3)) = 0
  resonance : E.L (E.V.coeff 2) = 0 →
    (∃ a b : ℂ, a ≠ 0 ∧ E.L (U.coeff 3) = algebraMap ℂ F a * U.coeff 1 + algebraMap ℂ F b) ∧
    Comparison E X U

theorem Tests.force (h : Tests E X U) (hg : Generated E.L X E.V U E.n)
    (hd : DegreeOne F) (ho : Angular O (U.coeff 1) (E.V.coeff 2) (U.coeff 3)) (hp : PoleBound N) :
    FastPlace N := by
  by_cases hz : E.L (E.V.coeff 2) = 0
  · obtain ⟨⟨a,b,ha,hr⟩,hc⟩ := h.resonance hz
    by_cases ht : IsAlgebraic ℂ (U.coeff 3)
    · obtain ⟨c,hh⟩ := complex_of_algebraic ht
      exact (ho.excludes (first_scalar hd h.t ha hr) ⟨0,c,by
        rw [map_zero, zero_mul, zero_add, hh]⟩).elim
    exact hc.descend hg hp ht
  exact (ho.excludes (hd.scalar h.t hz) (hd.affine h.zlog hz h.rlog)).elim

end

end QS.ParticularAlg.Fast
