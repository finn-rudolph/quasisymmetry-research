module

public import QS.Defs.Places
public import QS.Proofs.Places

/-! Normalizing elements by powers of a uniformizer, and detecting their residues. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)} {z : F}

theorem uniformizer_ne_zero (hz : ν z = 1) : z ≠ 0 := by
  rintro rfl
  simp at hz

theorem val_uniformizer_zpow (hz : ν z = 1) (n : ℤ) : ν (z ^ n) = (n : WithTop ℤ) := by
  have h (m : ℕ) : ν (z ^ m) = ((m : ℤ) : WithTop ℤ) := by
    rw [ν.map_pow, hz]
    change m • ((1 : ℤ) : WithTop ℤ) = _
    rw [← WithTop.coe_nsmul]
    simp
  cases n with
  | ofNat n => simpa only [Int.ofNat_eq_natCast, zpow_natCast] using h n
  | negSucc n =>
    rw [zpow_negSucc, ν.map_inv, h]
    rfl

theorem val_uniformizer_mul_le (hz : ν z = 1) (a b : ℤ) (x : F) :
    (a : WithTop ℤ) ≤ ν (z ^ b * x) ↔ ((a - b : ℤ) : WithTop ℤ) ≤ ν x := by
  rw [ν.map_mul, val_uniformizer_zpow hz]
  cases ν x using WithTop.recTopCoe with
  | top => simp only [add_top, le_top]
  | coe n => simp only [← WithTop.coe_add, WithTop.coe_le_coe]; omega

theorem val_uniformizer_mul_lt (hz : ν z = 1) (a b : ℤ) (x : F) :
    (a : WithTop ℤ) < ν (z ^ b * x) ↔ ((a - b : ℤ) : WithTop ℤ) < ν x := by
  rw [ν.map_mul, val_uniformizer_zpow hz]
  cases ν x using WithTop.recTopCoe with
  | top => simp only [add_top, WithTop.coe_lt_top]
  | coe n => simp only [← WithTop.coe_add, WithTop.coe_lt_coe]; omega

theorem resMap_eq_zero_iff (x : valRing ν) : resMap ν x = 0 ↔ 0 < ν (x : F) :=
  (IsLocalRing.residue_eq_zero_iff _).trans (AddValuation.toValuation ν).mem_maximalIdeal_iff

theorem resMap_ne_zero_iff (x : valRing ν) : resMap ν x ≠ 0 ↔ ν (x : F) = 0 := by
  rw [ne_eq, resMap_eq_zero_iff, not_lt]
  exact ⟨fun h => h.antisymm ((mem_valRing _ _).mp x.2), fun h => h.le⟩

/-- The integral representative of the coefficient at a specified lower bound on the order. -/
@[expose] noncomputable def normalizedAt (hz : ν z = 1) (n : ℤ) (x : F) (hx : (n : WithTop ℤ) ≤ ν x) :
    valRing ν :=
  ⟨z ^ (-n) * x, (mem_valRing _ _).mpr <| (val_uniformizer_mul_le hz 0 (-n) x).mpr
    (by simpa using hx)⟩

theorem normalizedAt_residue_zero_iff (hz : ν z = 1) (n : ℤ) (x : F) (hx : (n : WithTop ℤ) ≤ ν x) :
    resMap ν (normalizedAt hz n x hx) = 0 ↔ (n : WithTop ℤ) < ν x := by
  rw [resMap_eq_zero_iff]
  change (0 : WithTop ℤ) < ν (z ^ (-n) * x) ↔ _
  simpa using val_uniformizer_mul_lt hz 0 (-n) x


variable {B : Type*} [CommRing B] [Algebra B F]

/-- The derivative after removing a prescribed power of the uniformizer.
The identity holds even if the prescribed order is below the valuation of the element. -/
theorem deriv_normalized_identity (D : Derivation B F F) (hz : z ≠ 0) (n : ℤ) (x : F) :
    z ^ (-n) * D x =
      D (z ^ (-n) * x) + (n : F) * (z⁻¹ * D z) * (z ^ (-n) * x) := by
  rw [D.leibniz, D.leibniz_zpow, zpow_sub₀ hz, zpow_one]
  simp only [smul_eq_mul, zsmul_eq_mul, Int.cast_neg, div_eq_mul_inv]
  ring

theorem isDRegular_iff_hasShift_zero (hz : ν z = 1) (D : Derivation B F F) :
    IsDRegular ν D ↔ HasShift ν D 0 := by
  constructor
  · intro h x
    by_cases hx : x = 0
    · simp [hx]
    obtain ⟨n, hn⟩ := WithTop.ne_top_iff_exists.mp ((ν.ne_top_iff).mpr hx)
    rw [← hn, WithTop.coe_zero, add_zero]
    have hu : 0 ≤ ν (z ^ (-n) * x) := by
      apply (val_uniformizer_mul_le hz 0 _ _).mpr
      simp [← hn]
    have hd : 0 ≤ ν (z⁻¹ * D z) := by
      have H := h.2 z (by simp [hz])
      rw [ν.map_mul, ν.map_inv, hz]
      cases hv : ν (D z) using WithTop.recTopCoe with
      | top => simp
      | coe v =>
        rw [hv] at H
        change (0 : WithTop ℤ) ≤ ((-1 + v : ℤ) : WithTop ℤ)
        exact WithTop.coe_le_coe.mpr (by have hpos : 0 < v := WithTop.coe_lt_coe.mp H; omega)
    have hm : (n : F) * (z⁻¹ * D z) * (z ^ (-n) * x) ∈ valRing ν :=
      mul_mem (mul_mem (intCast_mem (valRing ν) n)
        ((mem_valRing _ _).mpr hd)) ((mem_valRing _ _).mpr hu)
    have H := ν.map_le_add (h.1 _ hu) ((mem_valRing _ _).mp hm)
    rw [← deriv_normalized_identity D (uniformizer_ne_zero hz)] at H
    simpa using (val_uniformizer_mul_le hz 0 (-n) (D x)).mp H
  · intro h
    have H (x : F) : ν x ≤ ν (D x) := by simpa using h x
    exact ⟨fun x hx => hx.trans (H x), fun x hx => hx.trans_le (H x)⟩

end QS.TStar
