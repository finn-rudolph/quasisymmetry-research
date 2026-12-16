module

public import QS.Proofs.AlgFastConicPrime
import Mathlib.Tactic.Ring

/-! Read rational expressions in a centred valuation. Represent
an element by a fraction with denominator outside the prime. This
allows a change of projective pivot even when the new pivot is not
a unit of the original affine algebra. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg

noncomputable section

variable {A : Subalgebra ℂ Germ} {V : ValuationSubring Germ}
  {F : Type} [Field F] {φ : A.toSubring →+* F}

structure Centre (V : ValuationSubring Germ) {A : Subalgebra ℂ Germ} {F : Type}
    [Field F] [Algebra ℂ F] (φ : A.toSubring →+* F) : Prop where
  bounded : A.toSubring ≤ V.toSubring
  constants : ∀ c : ℂ, φ ⟨algebraMap ℂ Germ c,A.algebraMap_mem c⟩ = algebraMap ℂ F c
  zero : ∀ a : A.toSubring, V.valuation a.val < 1 ↔ φ a = 0

def Seen {A : Subalgebra ℂ Germ} {F : Type} [Field F] (φ : A.toSubring →+* F)
    (u : Germ) (a : F) : Prop :=
  ∃ x d : A.toSubring, φ d ≠ 0 ∧ x.val = u*d.val ∧ φ x = a*φ d

namespace Seen

variable {u v : Germ} {a b : F}

theorem exact_val (x : A.toSubring) : Seen φ x.val (φ x) :=
  ⟨x,1,by simp,by simp,by simp⟩

theorem scalar [Algebra ℂ F] (c : Centre V φ) (k : ℂ) : Seen φ (algebraMap ℂ Germ k) (algebraMap ℂ F k) :=
  ⟨⟨_,A.algebraMap_mem k⟩,1,by simp,by simp,by rw [c.constants,map_one,mul_one]⟩

theorem num (φ : A.toSubring →+* F) (n : ℕ) : Seen φ n n := by
  simpa only [map_natCast,Subring.coe_natCast] using exact_val (φ := φ) (n : A.toSubring)

theorem one (φ : A.toSubring →+* F) : Seen φ 1 1 := by simpa using num φ 1
theorem two (φ : A.toSubring →+* F) : Seen φ 2 2 := by simpa using num φ 2
theorem four (φ : A.toSubring →+* F) : Seen φ 4 4 := by simpa using num φ 4

theorem add (h : Seen φ u a) (k : Seen φ v b) : Seen φ (u+v) (a+b) := by
  obtain ⟨x,d,hd,hx,hf⟩ := h
  obtain ⟨y,e,he,hy,hg⟩ := k
  refine ⟨x*e+y*d,d*e,by rw [map_mul]; exact mul_ne_zero hd he,?_,?_⟩
  · simp only [Subring.coe_add,Subring.coe_mul,hx,hy]; ring
  simp only [map_add,map_mul,hf,hg]; ring

theorem neg (h : Seen φ u a) : Seen φ (-u) (-a) := by
  obtain ⟨x,d,hd,hx,hf⟩ := h
  exact ⟨-x,d,hd,by rw [Subring.coe_neg,hx]; exact (neg_mul u d.val).symm,by rw [map_neg,hf,neg_mul]⟩

theorem sub (h : Seen φ u a) (k : Seen φ v b) : Seen φ (u-v) (a-b) := by
  simpa only [sub_eq_add_neg] using h.add k.neg

theorem mul (h : Seen φ u a) (k : Seen φ v b) : Seen φ (u*v) (a*b) := by
  obtain ⟨x,d,hd,hx,hf⟩ := h
  obtain ⟨y,e,he,hy,hg⟩ := k
  refine ⟨x*y,d*e,by rw [map_mul]; exact mul_ne_zero hd he,?_,?_⟩
  · simp only [Subring.coe_mul,hx,hy]; ring
  simp only [map_mul,hf,hg]; ring

theorem pow (h : Seen φ u a) (n : ℕ) : Seen φ (u^n) (a^n) := by
  obtain ⟨x,d,hd,hx,hf⟩ := h
  exact ⟨x^n,d^n,by rw [map_pow]; exact pow_ne_zero _ hd,by simp [hx,mul_pow],
    by simp [hf,mul_pow]⟩

theorem nz (h : Seen φ u a) (ha : a ≠ 0) : u ≠ 0 := by
  obtain ⟨x,d,hd,hx,hf⟩ := h
  intro hu
  have he : x = 0 := Subtype.ext (by rw [hx,hu,zero_mul];rfl)
  exact mul_ne_zero ha hd (hf.symm.trans (by rw [he,map_zero]))

theorem inv (h : Seen φ u a) (ha : a ≠ 0) : Seen φ u⁻¹ a⁻¹ := by
  have hu := h.nz ha
  obtain ⟨x,d,hd,hx,hf⟩ := h
  exact ⟨d,x,by rw [hf];exact mul_ne_zero ha hd,
    by rw [hx,inv_mul_cancel_left₀ hu],by rw [hf,inv_mul_cancel_left₀ ha]⟩

theorem div (h : Seen φ u a) (k : Seen φ v b) (hb : b ≠ 0) : Seen φ (u/v) (a/b) := by
  simpa only [div_eq_mul_inv] using h.mul (k.inv hb)

variable [Algebra ℂ F]

theorem unit (c : Centre V φ) (d : A.toSubring) (hd : φ d ≠ 0) :
    V.valuation d.val = 1 :=
  le_antisymm ((V.valuation_le_one_iff _).mpr (c.bounded d.property))
    (le_of_not_gt (mt (c.zero d).mp hd))

theorem mem (h : Seen φ u a) (c : Centre V φ) : u ∈ V := by
  obtain ⟨x,d,hd,hx,_⟩ := h
  have hh := (V.valuation_le_one_iff _).mpr (c.bounded x.property)
  rw [hx,map_mul,unit c _ hd,mul_one] at hh
  exact (V.valuation_le_one_iff _).mp hh

theorem small (h : Seen φ u a) (c : Centre V φ) : V.valuation u < 1 ↔ a = 0 := by
  obtain ⟨x,d,hd,hx,hf⟩ := h
  have hh := c.zero x
  rw [hx,map_mul,unit c _ hd,mul_one,hf,mul_eq_zero,or_iff_left hd] at hh
  exact hh

end Seen
end

end QS.Conic20
