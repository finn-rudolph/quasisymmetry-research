module

public import QS.Lib.CurveIntegralSeries
public import QS.Lib.LaurentParameter

/-! Embedding a complex curve field into its Laurent expansion at a uniformizer. -/

public section

namespace QS.TStar

open HahnSeries

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)} {p : F}

theorem exists_laurent_parameter (hp : IsPlace ν) (htr : Algebra.trdeg ℂ F = 1)
    (hz : ν p = 1) {D : Derivation ℂ F F} {s : ℤ} (hs : IsTransversal ν D s) :
    ∃ φ : F →+* LaurentSeries ℂ, Function.Injective φ ∧
      (∀ c : ℂ, φ (algebraMap ℂ F c) = C c) ∧ φ p = single 1 1 ∧
      (∀ x, (φ x).orderTop = ν x) ∧
      (∀ (g : LaurentSeries ℂ) (j : ℤ), ∃ x : F, (j : WithTop ℤ) ≤ (g - φ x).orderTop) ∧
      ∀ x, φ (D x) = φ (D p) * LaurentSeries.derivative ℂ (φ x) := by
  obtain ⟨d,hdp,hd,hD⟩ := transversal_parameter_derivation hz hs
  obtain ⟨H,hu,hc,hpH,hdH⟩ := exists_integral_parameter_series hp htr hz d hdp hd
  let pO : valRing ν := ⟨p, (mem_valRing _ _).mpr (by simp [hz])⟩
  let J := (ofPowerSeries ℤ ℂ).comp H
  have hJ : J pO = single 1 1 := (congrArg (ofPowerSeries ℤ ℂ) hpH).trans ofPowerSeries_X
  have huJ (u : valRing ν) (h : ν (u : F) = 0) : (J u).orderTop = 0 :=
    LaurentSeries.orderTop_ofPowerSeries_of_unit _ ((hu u).mpr h)
  have hinj : Function.Injective J := by
    apply (injective_iff_map_eq_zero J).mpr
    intro x he
    by_contra hne
    obtain ⟨n,u,hn,hunit,hx⟩ := exists_uniformizer_mul_unit hz
      (show (x : F) ≠ 0 from fun h => hne (Subtype.ext h))
    have hnn : 0 ≤ n := WithTop.coe_le_coe.mp (hn ▸ (mem_valRing _ _).mp x.2)
    lift n to ℕ using hnn with m
    have hxu : x = pO^m * u := Subtype.ext (by simpa using hx)
    rw [hxu, map_mul, map_pow, hJ] at he
    have hnunit : J u ≠ 0 := fun h => by have H := huJ u hunit; simp [h] at H
    exact (mul_ne_zero (pow_ne_zero _ (by simp)) hnunit) he
  let φ : F →+* LaurentSeries ℂ := IsFractionRing.lift hinj
  have hφ (u : valRing ν) : φ (u : F) = J u := IsFractionRing.lift_algebraMap hinj u
  have hφc (c : ℂ) : φ (algebraMap ℂ F c) = C c := by
    refine (hφ (placeConstants hp c)).trans ?_
    exact (congrArg (ofPowerSeries ℤ ℂ) (hc c)).trans (ofPowerSeries_C c)
  have hφp : φ p = single 1 1 := (hφ pO).trans hJ
  have hφpow (n : ℤ) : φ (p^n) = single n 1 := by rw [map_zpow₀, hφp, ← RatFunc.single_zpow]
  have hφd (u : valRing ν) : φ (d (u : F)) = LaurentSeries.derivative ℂ (J u) := by
    let y : valRing ν := ⟨d (u : F), (mem_valRing _ _).mpr (hd _ ((mem_valRing _ _).mp u.2))⟩
    exact (hφ y).trans ((congrArg (ofPowerSeries ℤ ℂ) (hdH u y rfl)).trans
      (LaurentSeries.derivative_ofPowerSeries _).symm)
  refine ⟨φ, φ.injective, hφc, hφp, ?_, LaurentSeries.dense_of_parameter φ hφc hφp, ?_⟩
  · intro x
    by_cases hx : x = 0
    · simp [hx, orderTop_zero]
    obtain ⟨n,u,hn,hu,hx⟩ := exists_uniformizer_mul_unit hz hx
    rw [hn,hx,map_mul,hφpow,hφ, orderTop_mul, orderTop_single one_ne_zero,huJ u hu,add_zero]
  · intro x
    rw [hD x,map_mul]
    apply congrArg (φ (D p) * ·)
    by_cases hx : x = 0
    · simp [hx]
    obtain ⟨n,u,_,_,hx⟩ := exists_uniformizer_mul_unit hz hx
    rw [hx, d.leibniz, d.leibniz_zpow, hdp, smul_eq_mul, smul_eq_mul,
      zsmul_eq_mul, smul_eq_mul, mul_one, map_add, map_mul, map_mul, map_mul,
      map_intCast, hφd, hφ, hφpow, hφpow, map_mul, hφpow, hφ, LaurentSeries.derivative_single_mul]
    ring

end QS.TStar
