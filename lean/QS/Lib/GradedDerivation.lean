module

public import QS.Lib.DiscretePlace
import QS.Proofs.Places
import Mathlib.Algebra.CharP.Algebra

/-! Restriction to a valuation ring, descent to its residue field, and the coefficient
formula for derivatives at any order. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}
  {B : Type*} [CommRing B] [Algebra B F]

/-- The restriction to the valuation ring, with integer scalars. -/
@[expose] noncomputable def derivValRing (D : Derivation B F F) (hr : IsDRegular ν D) :
    Derivation ℤ (valRing ν) (valRing ν) where
  toFun f := ⟨D (f : F), (mem_valRing _ _).mpr (hr.1 f ((mem_valRing _ _).mp f.2))⟩
  map_add' _ _ := Subtype.ext (map_add D _ _)
  map_smul' _ _ := Subtype.ext (map_zsmul D _ _)
  map_one_eq_zero' := Subtype.ext D.map_one_eq_zero
  leibniz' _ _ := Subtype.ext (D.leibniz _ _)

/-- A regular derivation induces a derivation on the residue field. -/
theorem exists_residue_derivation (D : Derivation B F F) (hr : IsDRegular ν D) :
    ∃ d : Derivation ℤ (ResField ν) (ResField ν),
      ∀ x : valRing ν, d (resMap ν x) = resMap ν (derivValRing D hr x) := by
  let q := (resMap ν).toIntAlgHom
  have hq : Function.Surjective q := IsLocalRing.residue_surjective
  have hd (x : valRing ν) (h : q x = 0) : q (derivValRing D hr x) = 0 :=
    (resMap_eq_zero_iff _).mpr (hr.2 x ((resMap_eq_zero_iff x).mp h))
  exact ⟨Derivation.liftOfSurjective hq hd, Derivation.liftOfSurjective_apply hq hd⟩

/-- Constants in the valuation ring of a place trivial on the coefficient field. -/
@[expose] noncomputable def placeConstants [Algebra ℂ F] (hp : IsPlace ν) : ℂ →+* valRing ν :=
  (algebraMap ℂ F).codRestrict (valRing ν).toSubring fun c => by
    apply (mem_valRing _ _).mpr
    by_cases hc : c = 0
    · simp [hc]
    · exact (hp.trivial_on_const c hc).ge

theorem charZero_resField [Algebra ℂ F] (hp : IsPlace ν) : CharZero (ResField ν) :=
  charZero_of_injective_ringHom ((resMap ν).comp (placeConstants hp)).injective

variable {z : F} {s : ℤ}

theorem hasShift_iff_regular_scaled (D : Derivation B F F) (hz : ν z = 1) :
    HasShift ν D s ↔ IsDRegular ν (⇑(z ^ (-s) • D)) := by
  rw [isDRegular_iff_hasShift_zero hz]
  apply forall_congr'
  intro f
  change _ ↔ ν f + ((0 : ℤ) : WithTop ℤ) ≤ ν (z ^ (-s) * D f)
  rw [WithTop.coe_zero, add_zero]
  cases hv : ν f using WithTop.recTopCoe with
  | top => simp [(ν.top_iff.mp hv)]
  | coe n =>
    rw [val_uniformizer_mul_le hz, ← WithTop.coe_add, sub_neg_eq_add]

/-- The coefficient formula expressed as an equality of elements of the valuation ring. -/
theorem normalized_deriv_eq (D : Derivation B F F) (hz : ν z = 1) (hs : HasShift ν D s)
    (n : ℤ) (f : F) (hf : (n : WithTop ℤ) ≤ ν f) :
    normalizedAt hz (n+s) (D f) (by
      rw [WithTop.coe_add]; exact (add_le_add hf le_rfl).trans (hs f)) =
    derivValRing (z ^ (-s) • D) ((hasShift_iff_regular_scaled D hz).mp hs) (normalizedAt hz n f hf) +
    (n : valRing ν) * normalizedAt hz (1+s) (D z) (by simpa [hz] using hs z) * normalizedAt hz n f hf := by
  apply Subtype.ext
  change z ^ (-(n+s)) * D f =
    z ^ (-s) * D (z ^ (-n) * f) + (n : F) * (z ^ (-(1+s)) * D z) * (z ^ (-n) * f)
  have h0 := uniformizer_ne_zero hz
  rw [neg_add_rev, zpow_add₀ h0, mul_assoc, deriv_normalized_identity D h0, neg_add_rev,
    zpow_add₀ h0, zpow_neg_one]
  ring

theorem exists_graded_of_hasShift (D : Derivation B F F) (hz : ν z = 1) (hs : HasShift ν D s) :
    ∃ (d : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν), IsGraded ν D s z d φ := by
  let E := z ^ (-s) • D
  have hr : IsDRegular ν E := (hasShift_iff_regular_scaled D hz).mp hs
  obtain ⟨d, hd⟩ := exists_residue_derivation E hr
  let p := normalizedAt hz (1+s) (D z) (by simpa [hz] using hs z)
  refine ⟨d, resMap ν p, ?_, ?_, ?_⟩
  · intro g h hh
    rw [hd]
    exact congrArg _ (Subtype.ext hh.symm)
  · intro h hh
    apply congrArg (resMap ν)
    apply Subtype.ext
    simpa [p, normalizedAt, show -(1+s) = -s-1 by omega] using hh.symm
  · intro f n hf g h hg hh
    let g' := normalizedAt hz n f hf.ge
    have hgg : g = g' := Subtype.ext hg
    subst g
    let h' := normalizedAt hz (n+s) (D f) (by simpa [hf] using hs f)
    have hhh : h = h' := Subtype.ext (by simpa [h', normalizedAt, neg_add, sub_eq_add_neg, add_comm] using hh)
    subst h
    rw [show h' = _ from normalized_deriv_eq D hz hs n f hf.ge, map_add, map_mul, map_mul,
      map_intCast, ← hd]
    simp [p, g', zsmul_eq_mul, mul_assoc]


variable {D : Derivation B F F} {d : Derivation ℤ (ResField ν) (ResField ν)} {φ : ResField ν}

theorem IsGraded.uniformizer_coeff (hz : ν z = 1) (hs : HasShift ν D s)
    (h : IsGraded ν D s z d φ) : φ = resMap ν (normalizedAt hz (1+s) (D z) (by simpa [hz] using hs z)) :=
  h.2.1 _ (by change z ^ _ * _ = _; congr 2; omega)

/-- The coefficient formula extends to every lower bound for the order, including elements
whose coefficient at that bound vanishes. -/
theorem IsGraded.coeff_of_le (hz : ν z = 1) (hs : HasShift ν D s) (h : IsGraded ν D s z d φ)
    (n : ℤ) (f : F) (hf : (n : WithTop ℤ) ≤ ν f) :
    resMap ν (normalizedAt hz (n+s) (D f) (by
      rw [WithTop.coe_add]; exact (add_le_add hf le_rfl).trans (hs f))) =
    d (resMap ν (normalizedAt hz n f hf)) + n • (φ * resMap ν (normalizedAt hz n f hf)) := by
  rw [normalized_deriv_eq D hz hs n f hf, map_add, map_mul, map_mul, map_intCast,
    ← h.uniformizer_coeff hz hs, ← h.1 _ _ rfl, zsmul_eq_mul, mul_assoc]

theorem normalizedAt_residue_ne_zero_iff (hz : ν z = 1) (n : ℤ) (x : F) (hx : (n : WithTop ℤ) ≤ ν x) :
    resMap ν (normalizedAt hz n x hx) ≠ 0 ↔ ν x = (n : WithTop ℤ) := by
  rw [ne_eq, normalizedAt_residue_zero_iff, not_lt]
  exact ⟨fun h => h.antisymm hx, fun h => h.le⟩

theorem IsGraded.deriv_zero_iff (hz : ν z = 1) (hs : HasShift ν D s) (h : IsGraded ν D s z d φ) :
    d = 0 ↔ ∀ f : F, ν f = 0 → (s : WithTop ℤ) < ν (D f) := by
  have aux (g : valRing ν) : d (resMap ν g) = resMap ν (normalizedAt hz s (D (g : F)) (by
      calc (s : WithTop ℤ) = 0 + (s : WithTop ℤ) := (zero_add _).symm
           _ ≤ _ := (add_le_add ((mem_valRing _ _).mp g.2) le_rfl).trans (hs g))) :=
    h.1 _ _ rfl
  constructor
  · intro hd f hf
    let g : valRing ν := ⟨f, (mem_valRing _ _).mpr hf.ge⟩
    exact (normalizedAt_residue_zero_iff _ _ _ _).mp ((aux g).symm.trans (by simp [hd]))
  · intro H
    ext x
    obtain ⟨g, rfl⟩ := IsLocalRing.residue_surjective (R := valRing ν) x
    by_cases hg : ν (g : F) = 0
    · exact (aux g).trans ((normalizedAt_residue_zero_iff _ _ _ _).mpr (H g hg))
    · have hzero : resMap ν g = 0 := by
        by_contra hn
        exact hg ((resMap_ne_zero_iff g).mp hn)
      change d (resMap ν g) = 0
      simp [hzero]

theorem isTransversal_iff_graded [Algebra ℂ F] (hp : IsPlace ν) (hz : ν z = 1)
    (hs : HasShift ν D s) (h : IsGraded ν D s z d φ) :
    IsTransversal ν D s ↔ d = 0 ∧ φ ≠ 0 := by
  let : CharZero (ResField ν) := charZero_resField hp
  constructor
  · intro ht
    refine ⟨(h.deriv_zero_iff hz hs).mpr ht.2, ?_⟩
    rw [h.uniformizer_coeff hz hs, normalizedAt_residue_ne_zero_iff]
    simpa [hz] using ht.1 z (by simp [hz]) (by simp [hz])
  · rintro ⟨hd, hφ⟩
    refine ⟨?_, (h.deriv_zero_iff hz hs).mp hd⟩
    intro f hf hfin
    obtain ⟨n, hn⟩ := WithTop.ne_top_iff_exists.mp hfin
    have hn0 : n ≠ 0 := by rintro rfl; exact hf hn.symm
    rw [← hn, ← WithTop.coe_add]
    apply (normalizedAt_residue_ne_zero_iff hz (n+s) (D f) _).mp
    rw [h.coeff_of_le hz hs n f hn.le, hd, zero_apply, zero_add, zsmul_eq_mul]
    exact mul_ne_zero (Int.cast_ne_zero.mpr hn0) (mul_ne_zero hφ
      ((normalizedAt_residue_ne_zero_iff _ _ _ _).mpr hn.symm))

end QS.TStar
