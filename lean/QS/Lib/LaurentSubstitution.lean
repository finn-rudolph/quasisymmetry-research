module

public import QS.Lib.LaurentRegularLead
public import QS.Lib.LaurentDerivative
import Mathlib.RingTheory.PowerSeries.Binomial
import Mathlib.Tactic

/-! Positive-order changes of parameter in a Laurent field. -/

public section
namespace QS.LaurentSubstitution

open LaurentSeries HahnSeries
variable {K : Type*} [Field K] [CharZero K]

private theorem subst_apply {q : PowerSeries K} (hq : PowerSeries.HasSubst q) (P : PowerSeries K) :
    PowerSeries.substAlgHom hq P = PowerSeries.subst q P := congrFun (PowerSeries.coe_substAlgHom hq) P

/-- A unit with constant term one has a root with constant term one. -/
theorem unit_root (P : PowerSeries K) (hP : P.constantCoeff = 1) (n : ℕ) (hn : n ≠ 0) :
    ∃ Q : PowerSeries K, Q.constantCoeff = 1 ∧ Q ^ n = P := by
  let b (r : ℚ) := PowerSeries.binomialSeries K r
  have add (r : ℚ) (i : ℕ) : b r ^ i = b (i*r) := by
    induction i with
    | zero => simp [b]
    | succ i ih => rw [pow_succ,ih,Nat.cast_succ,add_mul,one_mul]; exact (PowerSeries.binomialSeries_add ..).symm
  have hpow : b (n : ℚ)⁻¹ ^ n = 1 + PowerSeries.X := by
    rw [add,mul_inv_cancel₀ (by exact_mod_cast hn)]
    simpa [b] using PowerSeries.binomialSeries_nat (R := ℚ) (A := K) 1
  let S := P-1
  have hz : S.constantCoeff = 0 := by simp [S,hP]
  let σ : PowerSeries K →ₐ[K] PowerSeries K :=
    PowerSeries.substAlgHom (PowerSeries.HasSubst.of_constantCoeff_zero' hz)
  refine ⟨σ (b (n : ℚ)⁻¹),?_,?_⟩
  · dsimp only [σ]
    rw [subst_apply]
    change MvPowerSeries.constantCoeff (PowerSeries.subst S (b (n : ℚ)⁻¹)) = _
    rw [PowerSeries.constantCoeff_subst_of_constantCoeff_zero hz]
    simp [b]
  · rw [← map_pow,hpow,map_add,map_one]
    dsimp only [σ]
    rw [subst_apply]
    rw [PowerSeries.subst_X (PowerSeries.HasSubst.of_constantCoeff_zero' hz)]
    simp [S]

/-- A prescribed root of the leading coefficient lifts to a parameter of order one. -/
theorem parameter_root (f : LaurentSeries K) (m : ℕ) (hm : m ≠ 0)
    (hf : f.orderTop = ((m : ℤ) : WithTop ℤ)) (c : K) (hc : c ^ m = f.leadingCoeff) :
    ∃ q : PowerSeries K, q.constantCoeff = 0 ∧ PowerSeries.coeff 1 q = c ∧
      ofPowerSeries ℤ K q ^ m = f := by
  have hn : f ≠ 0 := orderTop_ne_top.mp (hf ▸ WithTop.coe_ne_top)
  have ho : f.order = (m : ℤ) := WithTop.coe_injective ((order_eq_orderTop_of_ne_zero hn).trans hf)
  have hcn : c ≠ 0 := fun h => leadingCoeff_ne_zero.mpr hn (by simp [← hc,h,hm])
  let a := f.leadingCoeff
  have ha : a ≠ 0 := leadingCoeff_ne_zero.mpr hn
  let P := PowerSeries.C a⁻¹ * f.powerSeriesPart
  have hP : P.constantCoeff = 1 := by
    rw [show P.constantCoeff = a⁻¹ * f.powerSeriesPart.constantCoeff by simp [P],
      ← PowerSeries.coeff_zero_eq_constantCoeff_apply, powerSeriesPart_coeff]
    simpa [a,leadingCoeff_eq] using inv_mul_cancel₀ ha
  obtain ⟨Q,hQ,he⟩ := unit_root P hP m hm
  let q := PowerSeries.X * (PowerSeries.C c * Q)
  refine ⟨q,by simp [q],?_,?_⟩
  · rw [show PowerSeries.coeff 1 q = PowerSeries.coeff 0 (PowerSeries.C c * Q) by
          rw [show q = (PowerSeries.X : PowerSeries K)^1 * (PowerSeries.C c * Q) by simp [q], PowerSeries.coeff_X_pow_mul']; simp,
        PowerSeries.coeff_zero_eq_constantCoeff_apply]
    simp [hQ]
  · rw [← map_pow,show q ^ m = PowerSeries.X ^ m * (PowerSeries.C (c^m) * Q^m) by
          simp only [q,mul_pow,map_pow],he,hc]
    have cancel : PowerSeries.C f.leadingCoeff * P = f.powerSeriesPart := by
      rw [show PowerSeries.C f.leadingCoeff * P = PowerSeries.C (a*a⁻¹) * f.powerSeriesPart by
            rw [map_mul,mul_assoc], mul_inv_cancel₀ ha,map_one,one_mul]
    rw [cancel,map_mul,ofPowerSeries_X_pow,← ho,single_order_mul_powerSeriesPart]

/-- Extend a faithful power-series substitution to Laurent fractions. -/
noncomputable def lift {q : PowerSeries K} (hq : PowerSeries.HasSubst q)
    (hi : Function.Injective (PowerSeries.subst q : PowerSeries K → PowerSeries K)) :
    LaurentSeries K →+* LaurentSeries K :=
  IsFractionRing.lift (g := (ofPowerSeries ℤ K).comp (PowerSeries.substAlgHom hq).toRingHom)
    (fun a b h => hi (by simpa only [RingHom.comp_apply, AlgHom.toRingHom_eq_coe, RingHom.coe_coe,subst_apply,ofPowerSeries_injective.eq_iff] using h))

theorem lift_integral {q : PowerSeries K} (hq : PowerSeries.HasSubst q)
    (hi : Function.Injective (PowerSeries.subst q : PowerSeries K → PowerSeries K))
    (P : PowerSeries K) : lift hq hi (ofPowerSeries ℤ K P) = ofPowerSeries ℤ K (PowerSeries.subst q P) :=
by
  unfold lift
  change IsFractionRing.lift _ (algebraMap (PowerSeries K) (LaurentSeries K) P) = _
  apply (IsFractionRing.lift_algebraMap (K := LaurentSeries K) (g := (ofPowerSeries ℤ K).comp (PowerSeries.substAlgHom hq).toRingHom) _ P).trans
  exact congrArg (ofPowerSeries ℤ K) (subst_apply hq P)

theorem lift_C {q : PowerSeries K} (hq : PowerSeries.HasSubst q)
    (hi : Function.Injective (PowerSeries.subst q : PowerSeries K → PowerSeries K)) (a : K) :
    lift hq hi (HahnSeries.C a) = HahnSeries.C a := by
  rw [← ofPowerSeries_C (Γ := ℤ) a,lift_integral,PowerSeries.subst_C]
  rfl

theorem lift_regular {q : PowerSeries K} (hz : q.constantCoeff = 0)
    (hq : PowerSeries.HasSubst q)
    (hi : Function.Injective (PowerSeries.subst q : PowerSeries K → PowerSeries K))
    {f : LaurentSeries K} {a : K} (h : RegularLead f a) : RegularLead (lift hq hi f) a := by
  obtain ⟨P,rfl,rfl⟩ := h
  exact ⟨_,(lift_integral _ _ _).symm, PowerSeries.constantCoeff_subst_of_constantCoeff_zero hz P⟩

theorem derivative_lift {q : PowerSeries K} (hq : PowerSeries.HasSubst q)
    (hi : Function.Injective (PowerSeries.subst q : PowerSeries K → PowerSeries K))
    (f : LaurentSeries K) :
    derivative K (lift hq hi f) = lift hq hi (derivative K f) * ofPowerSeries ℤ K (PowerSeries.derivative q) := by
  let L := lift hq hi
  let d := laurentDerivation K
  let v := ofPowerSeries ℤ K (PowerSeries.derivative q)
  have H (P : PowerSeries K) : d (L (ofPowerSeries ℤ K P)) = L (d (ofPowerSeries ℤ K P)) * v := by
    change derivative K (lift hq hi (ofPowerSeries ℤ K P)) = lift hq hi (derivative K (ofPowerSeries ℤ K P)) * _
    rw [lift_integral,derivative_ofPowerSeries,derivative_ofPowerSeries,lift_integral,
      PowerSeries.derivative_subst hq,map_mul]
  obtain ⟨a,b,hb,he⟩ := IsFractionRing.div_surjective (PowerSeries K) f
  let A := ofPowerSeries ℤ K a
  let B := ofPowerSeries ℤ K b
  have hBn : B ≠ 0 := (map_ne_zero_iff _ ofPowerSeries_injective).mpr (mem_nonZeroDivisors_iff_ne_zero.mp hb)
  have hf : f * B = A := (eq_div_iff hBn).mp he.symm
  have hrel := congrArg d hf
  have hrel' := congrArg d (congrArg L hf)
  change d (L f) = L (d f) * v
  apply mul_right_cancel₀ ((map_ne_zero L).mpr hBn)
  rw [d.leibniz,smul_eq_mul,smul_eq_mul] at hrel
  rw [show L (f*B) = L f * L B from map_mul ..,d.leibniz,smul_eq_mul,smul_eq_mul,H b,H a] at hrel'
  rw [← hrel,map_add,map_mul,map_mul] at hrel'
  linear_combination hrel'

/-- Expansion in a uniformizer, with the chain-rule factor and residue map. -/
theorem at_parameter (P : PowerSeries K) (h0 : P.constantCoeff = 0)
    (h1 : PowerSeries.coeff 1 P ≠ 0) :
    ∃ (L : LaurentSeries K →+* LaurentSeries K) (v : LaurentSeries K),
      v ≠ 0 ∧ L (ofPowerSeries ℤ K P) = single 1 1 ∧
      (∀ a : K, L (C a) = C a) ∧
      (∀ f a, RegularLead f a → RegularLead (L f) a) ∧
      ∀ f, derivative K (L f) = L (derivative K f) * v := by
  let e := isUnit_iff_ne_zero.mpr h1
  let Q := P.substInvOfIsUnit e
  have hq : PowerSeries.HasSubst Q := PowerSeries.HasSubst.substInvOfIsUnit ..
  have hp := PowerSeries.HasSubst.of_constantCoeff_zero' h0
  have hq0 : Q.constantCoeff = 0 := PowerSeries.constantCoeff_substInvOfIsUnit ..
  have right : PowerSeries.subst Q P = PowerSeries.X := PowerSeries.subst_substInvOfIsUnit_right P h0 e
  have left : PowerSeries.subst P Q = PowerSeries.X := PowerSeries.subst_substInvOfIsUnit_left P h0 e
  have hi : Function.Injective (PowerSeries.subst Q : PowerSeries K → PowerSeries K) := by
    intro a b h
    have H := congrArg (PowerSeries.subst P : PowerSeries K → PowerSeries K) h
    simpa only [PowerSeries.subst_comp_subst_apply hq hp,left,PowerSeries.X_subst] using H
  refine ⟨lift hq hi,ofPowerSeries ℤ K (PowerSeries.derivative Q),?_,?_,lift_C _ _,
    fun _ _ => lift_regular hq0 _ _,derivative_lift _ _⟩
  · apply (map_ne_zero_iff _ ofPowerSeries_injective).mpr
    intro he
    have H := congrArg (PowerSeries.coeff 0) he
    rw [PowerSeries.coeff_derivative,map_zero] at H
    exact h1 (by simpa [Q,PowerSeries.coeff_one_substInvOfIsUnit] using H)
  · rw [lift_integral,right]
    exact PowerSeries.coe_X

theorem RegularLead_nonneg {f : LaurentSeries K} {a : K} (h : RegularLead f a) :
    0 ≤ f.orderTop := by
  obtain ⟨P,rfl,_⟩ := h
  exact le_orderTop_iff_forall.mpr fun i hi => coeff_ofPowerSeries_of_neg P (WithTop.coe_lt_zero.mp hi)

end QS.LaurentSubstitution
