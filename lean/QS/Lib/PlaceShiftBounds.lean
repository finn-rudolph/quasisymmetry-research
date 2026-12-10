module

public import QS.Lib.GradedDerivation
public import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Order.Int.LeastGreatest

/-! Lower bounds on the derivative at an essentially finite type valuation ring, and
classification at the largest such bound. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}
  {B : Type*} [CommRing B] [Algebra B F] {z : F} (D : Derivation B F F)

theorem exists_exactShift_of_hasShift (h : ∃ s, HasShift ν D s) (hne : ∃ f, D f ≠ 0) :
    ∃ s, IsExactShift ν D s := by
  obtain ⟨f, hf⟩ := hne
  have hf' : f ≠ 0 := fun h0 => hf (by simp [h0])
  obtain ⟨n, hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hf')
  obtain ⟨m, hm⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hf)
  obtain ⟨s, hs, hmax⟩ := Int.exists_greatest_of_bdd (P := HasShift ν D) (by
    refine ⟨m-n, ?_⟩
    intro j hj
    have H := hj f
    rw [← hn, ← hm, ← WithTop.coe_add, WithTop.coe_le_coe] at H
    omega) h
  exact ⟨s, hs, fun h' => by have := hmax _ h'; omega⟩

theorem HasShift.succ_of_zero_graded {s : ℤ} (hs : HasShift ν D s)
    (hz : ν z = 1) (hg : IsGraded ν D s z 0 0) : HasShift ν D (s+1) := by
  intro f
  by_cases hf : f = 0
  · simp [hf]
  obtain ⟨n, hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hf)
  have H := hg.coeff_of_le hz hs n f hn.le
  simp only [zero_apply, zero_mul, smul_zero, add_zero] at H
  have H' := (normalizedAt_residue_zero_iff ..).mp H
  rw [← hn, ← WithTop.coe_add]
  cases hv : ν (D f) using WithTop.recTopCoe with
  | top => exact le_top
  | coe m =>
    rw [hv, WithTop.coe_lt_coe] at H'
    exact WithTop.coe_le_coe.mpr (by omega)

theorem exactShift_types [Algebra ℂ F] (hp : IsPlace ν) {s : ℤ} (hs : IsExactShift ν D s) :
    IsTransversal ν D s ∨ ∃ g, ν g = 0 ∧ ν (D g) = (s : WithTop ℤ) := by
  obtain ⟨z, hz⟩ := hp.normalized
  obtain ⟨d, φ, hg⟩ := exists_graded_of_hasShift D hz hs.1
  by_cases hd : d = 0
  · left
    apply (isTransversal_iff_graded hp hz hs.1 hg).mpr
    refine ⟨hd, ?_⟩
    rintro rfl
    subst d
    exact hs.2 (HasShift.succ_of_zero_graded D hs.1 hz hg)
  · right
    rw [hg.deriv_zero_iff hz hs.1] at hd
    push Not at hd
    obtain ⟨g, hu, hle⟩ := hd
    exact ⟨g, hu, hle.antisymm (by simpa [hu] using hs.1 g)⟩

/-- A finite family of field elements has a common finite lower valuation bound. -/
theorem exists_val_lower_bound_finset {ι : Type*} (x : ι → F) (a : Finset ι) :
    ∃ m : ℤ, ∀ i ∈ a, (m : WithTop ℤ) ≤ ν (x i) := by
  classical
  induction a using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | insert i a hi ih =>
    obtain ⟨m, hm⟩ := ih
    obtain ⟨n, hn⟩ : ∃ n : ℤ, (n : WithTop ℤ) ≤ ν (x i) := by
      cases ν (x i) using WithTop.recTopCoe with
      | top => exact ⟨0, le_top⟩
      | coe k => exact ⟨k, le_rfl⟩
    refine ⟨min m n, fun j hj => ?_⟩
    rcases Finset.mem_insert.mp hj with rfl | hj
    · exact (WithTop.coe_le_coe.mpr (min_le_right ..)).trans hn
    · exact (WithTop.coe_le_coe.mpr (min_le_left ..)).trans (hm _ hj)

/-- Finite generation of the differentials of the valuation ring gives a uniform lower
bound on the images of its elements. One extra power of the uniformizer gives a regular
scaled derivation. -/
theorem exists_hasShift_of_essFiniteType (hz : ν z = 1)
    [Algebra B (valRing ν)] [IsScalarTower B (valRing ν) F] [Algebra.EssFiniteType B (valRing ν)] :
    ∃ s, HasShift ν D s := by
  classical
  let O := valRing ν
  let d := D.compAlgebraMap O
  let L := d.liftKaehlerDifferential
  obtain ⟨a, ha⟩ := Module.Finite.fg_top (R := O) (M := KaehlerDifferential B O)
  obtain ⟨m, hm⟩ := exists_val_lower_bound_finset (ν := ν) L a
  have H (u : KaehlerDifferential B O) : (m : WithTop ℤ) ≤ ν (L u) := by
    have hu : u ∈ Submodule.span O (a : Set (KaehlerDifferential B O)) := ha.symm ▸ Submodule.mem_top
    induction hu using Submodule.span_induction with
    | mem i hi => exact hm i hi
    | zero => simp
    | add p q _ _ hp hq => simpa using ν.map_le_add hp hq
    | smul r v _ ih =>
      rw [map_smul, Algebra.smul_def, ν.map_mul]
      exact le_trans ih (le_add_of_nonneg_left ((mem_valRing _ _).mp r.2))
  have HD (f : F) (hf : 0 ≤ ν f) : (m : WithTop ℤ) ≤ ν (D f) := by
    let u : O := ⟨f, (mem_valRing _ _).mpr hf⟩
    exact (d.liftKaehlerDifferential_comp_D u) ▸ H (KaehlerDifferential.D B O u)
  refine ⟨m - 1, (hasShift_iff_regular_scaled D hz).mpr ?_⟩
  have hpos (f : F) (hf : 0 ≤ ν f) : 0 < ν (z ^ (-(m-1)) * D f) := by
    apply (val_uniformizer_mul_lt hz 0 _ _).mpr
    exact (WithTop.coe_lt_coe.mpr (show 0 - -(m-1) < m by omega)).trans_le (HD f hf)
  exact ⟨fun f hf => (hpos f hf).le, fun f hf => hpos f hf.le⟩

end QS.TStar
