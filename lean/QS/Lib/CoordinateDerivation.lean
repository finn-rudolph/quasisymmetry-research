module

public import QS.Lib.RationalCoordinatePlace
public import QS.Lib.PlaceShiftBounds

/-! Testing negative shifts when the residue field is represented by a coefficient subfield. -/

public section
namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
  (D : Derivation ℂ F F)

theorem deriv_integral_on_adjoined_field (S : Set F)
    (hK : ∀ x ∈ IntermediateField.adjoin ℂ S, 0 ≤ ν x)
    (hS : ∀ x ∈ S, 0 ≤ ν (D x)) (x : F) (hx : x ∈ IntermediateField.adjoin ℂ S) :
    0 ≤ ν (D x) := by
  apply (mem_valRing _ _).mp
  have hb {x : F} (h : x ∈ IntermediateField.adjoin ℂ S) : x ∈ valRing ν :=
    (mem_valRing _ _).mpr (hK x h)
  induction hx using IntermediateField.adjoin_induction with
  | mem x h => exact (mem_valRing _ _).mpr (hS x h)
  | algebraMap x => simp
  | add x y _ _ hx hy => rw [map_add]; exact (valRing ν).toSubring.add_mem hx hy
  | inv x hx hD =>
    rw [D.leibniz_inv,smul_eq_mul]
    exact (valRing ν).toSubring.mul_mem ((valRing ν).toSubring.neg_mem ((valRing ν).pow_mem (hb (inv_mem hx)) _)) hD
  | mul x y hx hy hDx hDy =>
    rw [D.leibniz, smul_eq_mul, smul_eq_mul]
    exact (valRing ν).toSubring.add_mem ((valRing ν).toSubring.mul_mem (hb hx) hDy) ((valRing ν).toSubring.mul_mem (hb hy) hDx)

/-- An exact negative shift is transversal when the derivation is integral on representatives
of a coefficient field mapping onto the full residue field. -/
theorem transversal_of_negative_shift (hp : IsPlace ν) (K : IntermediateField ℂ F)
    (hi : ∀ c : K, 0 ≤ ν (c : F))
    (hD : ∀ c : K, 0 ≤ ν (D (c : F)))
    (hres : ∀ x : F, 0 ≤ ν x → ∃ c : K, 0 < ν (x - (c : F)))
    {s : ℤ} (hs : IsExactShift ν D s) (hneg : s < 0) : IsTransversal ν D s := by
  obtain ⟨p,hp'⟩ := hp.normalized
  obtain ⟨d,φ,hg⟩ := exists_graded_of_hasShift D hp' hs.1
  have hd : d = 0 := by
    ext x
    obtain ⟨u,rfl⟩ := IsLocalRing.residue_surjective (R := valRing ν) x
    obtain ⟨c,hc⟩ := hres u ((mem_valRing _ _).mp u.2)
    let b : valRing ν := ⟨(c : F), (mem_valRing _ _).mpr (hi c)⟩
    have he : resMap ν u = resMap ν b := sub_eq_zero.mp (by
      rw [← map_sub]; exact (resMap_eq_zero_iff _).mpr hc)
    have hlt : (s : WithTop ℤ) < ν (D (c : F)) := (WithTop.coe_lt_coe.mpr hneg).trans_le (hD c)
    change d (resMap ν u) = 0
    rw [he,hg.1 b (normalizedAt hp' s _ hlt.le) rfl]
    exact (normalizedAt_residue_zero_iff ..).mpr hlt
  exact (isTransversal_iff_graded hp hp' hs.1 hg).mpr
    ⟨hd,fun hφ => hs.2 (HasShift.succ_of_zero_graded D hs.1 hp' (hφ ▸ hd ▸ hg))⟩

end QS.TStar
