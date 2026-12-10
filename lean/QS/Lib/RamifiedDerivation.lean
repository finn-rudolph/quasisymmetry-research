module

public import QS.Lib.ValuedFieldExtension
public import QS.Lib.PlaceShiftBounds
import Mathlib.FieldTheory.Perfect

/-! A proof of tame preservation of the shift using residue derivations. -/

public section

namespace QS.TStar

variable {F L : Type} [Field F] [Field L] [Algebra F L]
  {ν : AddValuation F (WithTop ℤ)} {μ : AddValuation L (WithTop ℤ)} {e : ℕ}

theorem LiesOver.val_eq_mul (h : LiesOver μ ν e) {x : F} {n : ℤ} (hn : ν x = n) :
    μ (algebraMap F L x) = ((e : ℤ) * n : ℤ) := by
  rw [h.2,hn,← WithTop.coe_nsmul, nsmul_eq_mul]

theorem LiesOver.val_mul_le (h : LiesOver μ ν e) {x : F} {n : ℤ} (hn : (n : WithTop ℤ) ≤ ν x) :
    (((e : ℤ) * n : ℤ) : WithTop ℤ) ≤ μ (algebraMap F L x) := by
  obtain htop | ⟨m,hm⟩ := eq_or_ne (ν x) ⊤ |>.imp_right WithTop.ne_top_iff_exists.mp
  · have hx : x = 0 := by by_contra hn; exact (ν.ne_top_iff.mpr hn) htop
    simp [hx]
  · rw [h.val_eq_mul hm.symm,WithTop.coe_le_coe]
    rw [← hm,WithTop.coe_le_coe] at hn
    exact mul_le_mul_of_nonneg_left hn (Int.natCast_nonneg _)

theorem LiesOver.val_mul_lt (h : LiesOver μ ν e) {x : F} {n : ℤ} (hn : (n : WithTop ℤ) < ν x) :
    (((e : ℤ) * n : ℤ) : WithTop ℤ) < μ (algebraMap F L x) := by
  obtain htop | ⟨m,hm⟩ := eq_or_ne (ν x) ⊤ |>.imp_right WithTop.ne_top_iff_exists.mp
  · have hx : x = 0 := by by_contra hn; exact (ν.ne_top_iff.mpr hn) htop
    simpa only [hx, map_zero, μ.map_zero] using (WithTop.coe_lt_top ((e : ℤ)*n))
  · rw [h.val_eq_mul hm.symm,WithTop.coe_lt_coe]
    rw [← hm,WithTop.coe_lt_coe] at hn
    exact mul_lt_mul_of_pos_left hn (by exact_mod_cast h.1)

theorem HasShift.of_le {D : F → F} {s t : ℤ} (ht : HasShift ν D t) (h : s ≤ t) : HasShift ν D s :=
  fun x => (add_le_add le_rfl (WithTop.coe_le_coe.mpr h)).trans (ht x)

theorem IsExactShift.exists_attained {B : Type*} [CommRing B] [Algebra B F] {D : Derivation B F F}
    {s : ℤ} (hs : IsExactShift ν D s) :
    ∃ (x : F) (n : ℤ), ν x = n ∧ ν (D x) = (n+s : ℤ) := by
  have hf := hs.2
  rw [HasShift, Classical.not_forall] at hf
  obtain ⟨x,hx⟩ := hf
  have hx0 : x ≠ 0 := fun H => hx (by simp [H])
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hx0)
  refine ⟨x,n,hn.symm,?_⟩
  have H := hs.1 x
  cases hv : ν (D x) using WithTop.recTopCoe with
  | top => simp [hv] at hx
  | coe m =>
    rw [← hn, hv, ← WithTop.coe_add, WithTop.coe_le_coe] at hx H
    exact congrArg _ (show m = n + s by omega)

theorem IsTransversal.exactShift {B : Type*} [CommRing B] [Algebra B F] {D : Derivation B F F}
    {s : ℤ} {z : F} (hz : ν z = 1) (hs : IsTransversal ν D s) : IsExactShift ν D s := by
  constructor
  · intro f
    by_cases hf : f = 0
    · simp [hf]
    by_cases hu : ν f = 0
    · simpa [hu] using (hs.2 f hu).le
    · exact (hs.1 _ hu (ν.ne_top_iff.mpr hf)).ge
  · intro H
    have hz' := hs.1 z (by simp [hz]) (by simp [hz])
    have h := H z
    rw [hz', hz] at h
    change (((1+(s+1) : ℤ) : WithTop ℤ)) ≤ ((1+s : ℤ) : WithTop ℤ) at h
    exact (by have := WithTop.coe_le_coe.mp h; omega)

variable [Algebra ℂ F] [Algebra ℂ L] [Algebra.IsAlgebraic F L]
  (D : Derivation ℂ L L) {d₀ : Derivation ℂ F F}
  {t s : ℤ} {w : L} {d : Derivation ℤ (ResField μ) (ResField μ)} {φ : ResField μ}

/-- The upstairs residue derivation vanishes if it kills residues of all downstairs units. -/
theorem LiesOver.graded_eq_zero (h : LiesOver μ ν e) (hp : IsPlace ν)
    (hw : μ w = 1) (ht : HasShift μ D t) (hg : IsGraded μ D t w d φ)
    (hu : ∀ g : F, ν g = 0 → (t : WithTop ℤ) < μ (D (algebraMap F L g))) : d = 0 := by
  let := h.resFieldMap.toAlgebra
  let : CharZero (ResField ν) := charZero_resField hp
  let : Algebra.IsAlgebraic (ResField ν) (ResField μ) := h.isAlgebraic_resField
  apply derivation_eq_zero_of_separable (k := ResField ν) d
  intro c
  obtain ⟨g,rfl⟩ := IsLocalRing.residue_surjective (R := valRing ν) c
  change d (h.resFieldMap (resMap ν g)) = 0
  by_cases h0 : resMap ν g = 0
  · simp [h0]
  have hν := (resMap_ne_zero_iff g).mp h0
  have hμ : μ (algebraMap F L (g : F)) = 0 := by simp [h.2,hν]
  have H : (t : WithTop ℤ) ≤ μ (D (algebraMap F L (g : F))) := by simpa [hμ] using ht (algebraMap F L (g : F))
  rw [h.resFieldMap_resMap, hg.1 _ (normalizedAt hw t _ H) rfl]
  exact (normalizedAt_residue_zero_iff ..).mpr (hu _ hν)

/-- If the upstairs exact shift were too small, its residue derivation would vanish and
transversality would force equality on a downstairs uniformizer, violating the downstairs bound. -/
theorem LiesOver.hasShift_mul (h : LiesOver μ ν e) (hp : IsPlace ν) (hp' : IsPlace μ)
    (hd : ∀ x : F, D (algebraMap F L x) = algebraMap F L (d₀ x))
    (hb : ∃ t, HasShift μ D t) (hs : HasShift ν d₀ s) : HasShift μ D (e*s) := by
  by_cases hD : ∃ x, D x ≠ 0
  swap
  · push Not at hD
    intro x
    simp [hD]
  obtain ⟨t,ht⟩ := exists_exactShift_of_hasShift D hb hD
  apply ht.1.of_le
  by_contra! hsmall
  obtain ⟨w,hw⟩ := hp'.normalized
  obtain ⟨d,φ,hg⟩ := exists_graded_of_hasShift D hw ht.1
  have hzero := h.graded_eq_zero D hp hw ht.1 hg (fun g hg' => by
    rw [hd]
    exact (WithTop.coe_lt_coe.mpr hsmall).trans_le (h.val_mul_le (by simpa [hg'] using hs g)))
  have htrans : IsTransversal μ D t := (isTransversal_iff_graded hp' hw ht.1 hg).mpr
    ⟨hzero, fun hφ => ht.2 (HasShift.succ_of_zero_graded D ht.1 hw (hφ ▸ hzero ▸ hg))⟩
  obtain ⟨z,hz⟩ := hp.normalized
  have hv : μ (algebraMap F L z) = ((e : ℤ) : WithTop ℤ) := by
    simpa using h.val_eq_mul (n := 1) hz
  have H := htrans.1 (algebraMap F L z) (by simpa [hv] using h.1.ne') (by simp [hv])
  have hlo := h.val_mul_le (n := 1+s) (x := d₀ z) (by simpa [hz] using hs z)
  rw [← hd, H, hv, ← WithTop.coe_add, WithTop.coe_le_coe] at hlo
  rw [mul_add,mul_one] at hlo
  omega

theorem LiesOver.exactShift_mul (h : LiesOver μ ν e) (hp : IsPlace ν) (hp' : IsPlace μ)
    (hd : ∀ x : F, D (algebraMap F L x) = algebraMap F L (d₀ x))
    (hb : ∃ t, HasShift μ D t) (hs : IsExactShift ν d₀ s) : IsExactShift μ D (e*s) := by
  refine ⟨h.hasShift_mul D hp hp' hd hb hs.1, ?_⟩
  intro H
  obtain ⟨x,n,hn,hm⟩ := hs.exists_attained
  have H' := H (algebraMap F L x)
  rw [hd,h.val_eq_mul hn,h.val_eq_mul hm,← WithTop.coe_add,WithTop.coe_le_coe,mul_add] at H'
  omega

theorem LiesOver.transversal_mul (h : LiesOver μ ν e) (hp : IsPlace ν) (hp' : IsPlace μ)
    (hd : ∀ x : F, D (algebraMap F L x) = algebraMap F L (d₀ x))
    (hb : ∃ t, HasShift μ D t) (hs : IsTransversal ν d₀ s) : IsTransversal μ D (e*s) := by
  obtain ⟨z,hz⟩ := hp.normalized
  have ht := h.exactShift_mul D hp hp' hd hb (hs.exactShift hz)
  obtain ⟨w,hw⟩ := hp'.normalized
  obtain ⟨d,φ,hg⟩ := exists_graded_of_hasShift D hw ht.1
  have hzero := h.graded_eq_zero D hp hw ht.1 hg (fun g hν => by rw [hd]; exact h.val_mul_lt (hs.2 _ hν))
  exact (isTransversal_iff_graded hp' hw ht.1 hg).mpr
    ⟨hzero, fun hφ => ht.2 (HasShift.succ_of_zero_graded D ht.1 hw (hφ ▸ hzero ▸ hg))⟩

end QS.TStar
