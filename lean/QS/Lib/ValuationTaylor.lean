module

public import QS.Defs.Places
public import Mathlib.RingTheory.LaurentSeries
import Mathlib.RingTheory.HahnSeries.Valuation
public import QS.Proofs.Places

public section

namespace QS.TStar

variable {F : Type} [Field F] (ν : AddValuation F (WithTop ℤ))

theorem residue_zero_iff_pos (a : valRing ν) : resMap ν a = 0 ↔ 0 < ν (a : F) :=
  (IsLocalRing.residue_eq_zero_iff a).trans (ν.toValuation.mem_maximalIdeal_iff)

variable {C : Type} [Field C] [Algebra C F]

/-- Constants lifted to the valuation ring of a valuation trivial on the base. -/
@[expose] noncomputable def valuationRingConstants
    (hc : ∀ c : C, c ≠ 0 → ν (algebraMap C F c) = 0) : C →+* valRing ν :=
  (algebraMap C F).codRestrict _ fun c => (mem_valRing ν _).mpr (by
    by_cases h : c = 0
    · simp [h]
    · exact (hc c h).ge)

private theorem ord_unit_taylor {T : valRing ν →+* PowerSeries (ResField ν)}
    (hc : ∀ a, PowerSeries.constantCoeff (T a) = resMap ν a) (a : valRing ν)
    (hu : ν (a : F) = 0) :
    ((T a : PowerSeries _) : LaurentSeries (ResField ν)).orderTop = 0 := by
  apply le_antisymm
  · apply HahnSeries.orderTop_le_of_coeff_ne_zero (g := (0 : ℤ))
    simp [PowerSeries.coeff_coe, hc, residue_zero_iff_pos, hu]
  · apply HahnSeries.le_orderTop_iff_forall.mpr
    intro i hi
    simp [PowerSeries.coeff_coe, WithTop.coe_lt_zero.mp hi]

/-- If a power-series homomorphism reduces to the residue map and sends a uniformizer to X,
it preserves the valuation on every element of the valuation ring. -/
theorem taylor_order_of_uniformizer {T : valRing ν →+* PowerSeries (ResField ν)}
    (hc : ∀ a, PowerSeries.constantCoeff (T a) = resMap ν a)
    (p : valRing ν) (hp : ν (p : F) = 1) (hX : T p = PowerSeries.X) (a : valRing ν) :
    ((T a : PowerSeries _) : LaurentSeries (ResField ν)).orderTop = ν (a : F) := by
  by_cases ha : (a : F) = 0
  · have h : a = 0 := Subtype.ext ha
    simp [h]
  obtain ⟨m, hm⟩ := WithTop.ne_top_iff_exists.mp ((ν.ne_top_iff).mpr ha)
  have hn : 0 ≤ m := WithTop.coe_nonneg.mp (hm ▸ (mem_valRing ν _).mp a.property)
  lift m to ℕ using hn with n
  have hpow : ν ((p : F) ^ n) = ((n : ℤ) : WithTop ℤ) := by
    rw [ν.map_pow, hp]
    change n • ((1 : ℤ) : WithTop ℤ) = _
    rw [← WithTop.coe_nsmul]
    simp
  have hunit : ν ((a : F) / (p : F) ^ n) = 0 := by
    rw [ν.map_div, ← hm, hpow]
    change (((n : ℤ) - n : ℤ) : WithTop ℤ) = 0
    simp
  let u : valRing ν := ⟨(a : F) / (p : F) ^ n, (mem_valRing ν _).mpr hunit.ge⟩
  have hpne : (p : F) ≠ 0 := (ν.ne_top_iff).mp (hp ▸ by decide)
  have hau : a = p ^ n * u := Subtype.ext (by
    change (a : F) = (p : F) ^ n * ((a : F) / (p : F) ^ n)
    field_simp)
  rw [← hm, hau, map_mul, map_pow, hX, PowerSeries.coe_mul, PowerSeries.coe_pow,
    PowerSeries.coe_X, HahnSeries.orderTop_mul, ord_unit_taylor ν hc u hunit, add_zero,
    HahnSeries.single_pow]
  simp [HahnSeries.orderTop_single]

/-- Extend the order-preserving map on the valuation ring to its fraction field. -/
theorem exists_laurent_lift {T : valRing ν →+* PowerSeries (ResField ν)}
    (ho : ∀ a : valRing ν, ((T a : PowerSeries _) : LaurentSeries (ResField ν)).orderTop = ν (a : F)) :
    ∃ Ψ : F →+* LaurentSeries (ResField ν),
      (∀ a : valRing ν, Ψ (a : F) = (T a : PowerSeries _)) ∧
      ∀ f, (Ψ f).orderTop = ν f := by
  let e := (HahnSeries.ofPowerSeries ℤ _).comp T
  have inj : Function.Injective e := (injective_iff_map_eq_zero e).mpr (by
    intro a ha
    have hz : ((T a : PowerSeries _) : LaurentSeries (ResField ν)) = 0 := ha
    have hv := ho a
    rw [hz, HahnSeries.orderTop_zero] at hv
    exact Subtype.ext ((ν.top_iff.mp hv.symm)))
  let Ψ : F →+* LaurentSeries (ResField ν) := IsFractionRing.lift inj
  have he (a : valRing ν) : Ψ (a : F) = (T a : PowerSeries _) :=
    IsFractionRing.lift_algebraMap inj a
  refine ⟨Ψ, he, fun f => ?_⟩
  obtain ⟨a, b, _, rfl⟩ := IsFractionRing.div_surjective (valRing ν) f
  change (Ψ ((a : F) / b)).orderTop = _
  rw [map_div₀, ← HahnSeries.addVal_apply, AddValuation.map_div, he, he,
    HahnSeries.addVal_apply, HahnSeries.addVal_apply, ho, ho, AddValuation.map_div]
  rfl

end QS.TStar
