module

public import QS.Lib.ParticularAlgExpansion
import Mathlib.Algebra.Algebra.Subalgebra.Lattice
import Mathlib.Tactic.Ring

/-! Specialization of the differential orbit algebra. It suffices
that V and the residual have regular expansions with coefficients
in a subalgebra of horizontal elements. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open HahnSeries LaurentSeries WithZero

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {N : ℂ⸨X⸩}
  {e : Expansion N F} {B : Subalgebra ℂ F} {f g : F⸨X⸩}

def Over (B : Subalgebra ℂ F) (f : F⸨X⸩) := ∀ i : ℤ, f.coeff i ∈ B

namespace Over

theorem mul (hf : Over B f) (hg : Over B g) : Over B (f*g) := by
  intro i
  rw [coeff_mul]
  exact sum_mem fun _ _ => mul_mem (hf _) (hg _)

theorem add (hf : Over B f) (hg : Over B g) : Over B (f+g) := by
  intro i
  rw [coeff_add]
  exact add_mem (hf _) (hg _)

theorem neg (hf : Over B f) : Over B (-f) := by
  intro i
  rw [coeff_neg]
  exact neg_mem (hf _)

theorem lift (c : ℂ) : Over B (algebraMap ℂ F⸨X⸩ c) := by
  intro i
  rw [constant_map, coeff_single]
  split
  · exact B.algebraMap_mem _
  · exact zero_mem B

theorem delta (hf : Over B f) {L : Derivation ℂ F F} (hl : ∀ a ∈ B, L a = 0) :
    Over B (Fast.delta L f) := by
  intro i
  rw [coeff_delta, hl _ (hf i), add_zero]
  exact mul_mem (intCast_mem _ i) (hf _)

end Over

def Regular (f : F⸨X⸩) := ∀ i : ℤ, i < 0 → f.coeff i = 0

namespace Regular

omit [Algebra ℂ F] in
theorem regular_iff : Regular f ↔ Valued.v f ≤ 1 := by
  have h := valuation_le_iff_coeff_lt_eq_zero F (D := 0) (f := f)
  rw [neg_zero, exp_zero] at h
  exact h.symm

omit [Algebra ℂ F] in
theorem add (hf : Regular f) (hg : Regular g) : Regular (f+g) := by
  intro i hi
  rw [coeff_add, hf i hi, hg i hi, add_zero]

omit [Algebra ℂ F] in
theorem mul (hf : Regular f) (hg : Regular g) : Regular (f*g) := by
  rw [regular_iff] at *
  rw [map_mul]
  exact (mul_le_of_le_one_left zero_le hf).trans hg

omit [Algebra ℂ F] in
theorem product (hf : Regular f) (hg : Regular g) :
    (f*g).coeff 0 = f.coeff 0 * g.coeff 0 := by
  rw [coeff_mul, Finset.sum_eq_single (0,0)]
  · rintro ⟨i,j⟩ hij h
    rw [Finset.mem_antidiagonal] at hij
    obtain ⟨hi,hj,he⟩ := hij
    simp only [HahnSeries.mem_support] at hi hj he
    exfalso
    exact h (by
      have h₁ : 0 ≤ i := le_of_not_gt fun e => hi (hf i e)
      have h₂ : 0 ≤ j := le_of_not_gt fun e => hj (hg j e)
      apply Prod.ext <;> simp only <;> omega)
  · intro h
    simp only [Finset.mem_antidiagonal, HahnSeries.mem_support, zero_add, and_true] at h
    exact mul_eq_zero.mpr (not_and_or.mp h |>.imp not_not.mp not_not.mp)

end Regular

structure Good (B : Subalgebra ℂ F) (f : F⸨X⸩) : Prop where
  regular : Regular f
  over : Over B f

namespace Expansion

variable (e : Expansion N F) (hl : ∀ a ∈ B, e.L a = 0) (hv : Over B e.V)

theorem V_regular : Regular e.V := Regular.regular_iff.mpr e.unit.le

theorem good_mul (x y : ℂ⸨X⸩) (hx : x ∈ orbit N) (hy : y ∈ orbit N)
    (ih : Good B (e.φ ⟨x,hx⟩)) (jh : Good B (e.φ ⟨y,hy⟩)) :
    Good B (e.φ ⟨x*y,mul_mem hx hy⟩) := by
  have he : (⟨x*y,mul_mem hx hy⟩ : orbit N) = (⟨x,hx⟩ : orbit N) * ⟨y,hy⟩ := rfl
  rw [he, map_mul]
  exact ⟨ih.regular.mul jh.regular, ih.over.mul jh.over⟩

include hl hv

theorem next {a : orbit N} (ha : Good B (e.φ a)) : Good B (e.φ (step a)) := by
  have h₁ (i : ℤ) : (e.φ (step a)).coeff i = (-e.V * delta e.L (e.φ a)).coeff (i+1) := by
    rw [← e.D, coeff_single_mul_add, one_mul]
  constructor
  · intro i hi
    rw [h₁, coeff_mul]
    apply Finset.sum_eq_zero
    rintro ⟨u,w⟩ hw
    rw [Finset.mem_antidiagonal] at hw
    have he : u + w = i+1 := hw.2.2
    simp only [coeff_neg, coeff_delta, hl _ (ha.over _), add_zero]
    by_cases hu : u < 0
    · rw [e.V_regular u hu, neg_zero, zero_mul]
    by_cases hz : w < 0
    · rw [ha.regular w hz, mul_zero, mul_zero]
    rw [show w = 0 by omega, Int.cast_zero, zero_mul, mul_zero]
  · intro i
    rw [h₁]
    exact (hv.neg.mul (ha.over.delta hl)) _

def gen (N : ℂ⸨X⸩) (m : ℕ) : orbit N :=
  ⟨(derivative ℂ)^[m] N, Algebra.subset_adjoin ⟨m,rfl⟩⟩

theorem gens (hn : Good B e.n) (m : ℕ) : Good B (e.φ (gen N m)) := by
  induction m with
  | zero => exact hn
  | succ m ih =>
    have he : gen N (m+1) = step (gen N m) := Subtype.ext (Function.iterate_succ_apply' _ m _)
    rw [he]
    exact e.next hl hv ih

theorem all (hn : Good B e.n) (a : orbit N) : Good B (e.φ a) := by
  rcases a with ⟨f,hf⟩
  induction hf using Algebra.adjoin_induction with
  | mem x hx =>
    obtain ⟨m,rfl⟩ := hx
    exact e.gens hl hv hn m
  | algebraMap c =>
    change Good B (e.φ (algebraMap ℂ (orbit N) c))
    rw [e.φ.commutes]
    exact ⟨Regular.regular_iff.mpr (val_const _), Over.lift _⟩
  | add x y hx hy ih jh =>
    change Good B (e.φ (⟨x,hx⟩ + ⟨y,hy⟩))
    rw [map_add]
    exact ⟨ih.regular.add jh.regular, ih.over.add jh.over⟩
  | mul x y hx hy ih jh =>
    exact e.good_mul x y hx hy ih jh

def coeffZero (hl : ∀ a ∈ B, e.L a = 0) (hv : Over B e.V) (hn : Good B e.n) :
    orbit N →ₐ[ℂ] B where
  toFun f := ⟨(e.φ f).coeff 0, (e.all hl hv hn f).over 0⟩
  map_one' := by
    apply Subtype.ext
    change (e.φ 1).coeff 0 = 1
    rw [map_one]
    simp
  map_zero' := by
    apply Subtype.ext
    change (e.φ 0).coeff 0 = 0
    rw [map_zero]
    rfl
  map_mul' f g := by
    apply Subtype.ext
    change (e.φ (f*g)).coeff 0 = (e.φ f).coeff 0 * (e.φ g).coeff 0
    rw [map_mul]
    exact (e.all hl hv hn f).regular.product (e.all hl hv hn g).regular
  map_add' f g := by
    apply Subtype.ext
    change (e.φ (f+g)).coeff 0 = (e.φ f).coeff 0 + (e.φ g).coeff 0
    rw [map_add, coeff_add]
  commutes' c := by
    apply Subtype.ext
    change (e.φ (algebraMap ℂ (orbit N) c)).coeff 0 = algebraMap ℂ F c
    rw [e.φ.commutes, constant_map, coeff_single_same]

end Expansion

end

end QS.ParticularAlg.Fast
