module

public import QS.Lib.LaurentParameter
import Mathlib.RingTheory.PowerSeries.Inverse
import Mathlib.Tactic

/-! Integral Laurent series with a prescribed constant coefficient. Multiplication
by the parameter followed by differentiation kills this coefficient. -/

public section
namespace LaurentSeries

open HahnSeries

variable {K : Type*} [Field K] [CharZero K]

@[expose] def RegularLead (f : LaurentSeries K) (a : K) : Prop :=
  ∃ P : PowerSeries K, ofPowerSeries ℤ K P = f ∧ PowerSeries.constantCoeff P = a

theorem regularLead_of_order (f : LaurentSeries K) (h : 0 ≤ f.orderTop) : RegularLead f (f.coeff 0) := by
  let P := PowerSeries.mk (fun n => f.coeff n)
  refine ⟨P,?_,by simp [P,← PowerSeries.coeff_zero_eq_constantCoeff_apply]⟩
  ext i
  cases i with
  | ofNat n => exact (ofPowerSeries_apply_coeff P n).trans (PowerSeries.coeff_mk _ _)
  | negSucc n =>
    rw [coeff_ofPowerSeries_of_neg _ (by omega),coeff_eq_zero_of_lt_orderTop
      ((WithTop.coe_lt_coe.mpr (show Int.negSucc n < 0 by omega)).trans_le h)]

theorem RegularLead.coeff_eq {f : LaurentSeries K} {a : K} (h : RegularLead f a) : f.coeff 0 = a := by
  obtain ⟨P,rfl,rfl⟩ := h
  exact (ofPowerSeries_apply_coeff P 0).trans (PowerSeries.coeff_zero_eq_constantCoeff_apply _)

theorem regularLead_const (a : K) : RegularLead (HahnSeries.C a) a :=
  ⟨PowerSeries.C a, ofPowerSeries_C _, PowerSeries.constantCoeff_C _⟩

theorem regularLead_p : RegularLead (single (1 : ℤ) (1 : K)) 0 :=
  ⟨PowerSeries.X,PowerSeries.coe_X,PowerSeries.constantCoeff_X⟩

theorem RegularLead.add {f g : LaurentSeries K} {a b : K} (hf : RegularLead f a) (hg : RegularLead g b) :
    RegularLead (f+g) (a+b) := by
  obtain ⟨p,rfl,rfl⟩ := hf
  obtain ⟨q,rfl,rfl⟩ := hg
  exact ⟨p+q,map_add ..,map_add ..⟩

theorem RegularLead.sub {f g : LaurentSeries K} {a b : K} (hf : RegularLead f a) (hg : RegularLead g b) :
    RegularLead (f-g) (a-b) := by
  obtain ⟨p,rfl,rfl⟩ := hf
  obtain ⟨q,rfl,rfl⟩ := hg
  exact ⟨p-q,map_sub ..,map_sub ..⟩

theorem RegularLead.mul {f g : LaurentSeries K} {a b : K} (hf : RegularLead f a) (hg : RegularLead g b) :
    RegularLead (f*g) (a*b) := by
  obtain ⟨p,rfl,rfl⟩ := hf
  obtain ⟨q,rfl,rfl⟩ := hg
  exact ⟨p*q,map_mul ..,map_mul ..⟩

theorem RegularLead.inv {f : LaurentSeries K} {a : K} (hf : RegularLead f a) (ha : a ≠ 0) :
    RegularLead f⁻¹ a⁻¹ := by
  obtain ⟨p,rfl,rfl⟩ := hf
  refine ⟨p⁻¹,?_,?_⟩
  · apply (inv_eq_of_mul_eq_one_right _).symm
    rw [← map_mul,PowerSeries.mul_inv_cancel _ ha,map_one]
  · have h := congrArg (PowerSeries.constantCoeff : PowerSeries K →+* K) (PowerSeries.mul_inv_cancel p ha)
    rw [map_mul,map_one] at h
    exact (inv_eq_of_mul_eq_one_right h).symm

theorem RegularLead.euler {f : LaurentSeries K} {a : K} (hf : RegularLead f a) :
    RegularLead (single (1 : ℤ) 1 * derivative K f) 0 := by
  obtain ⟨p,rfl,rfl⟩ := hf
  exact ⟨PowerSeries.X*PowerSeries.derivative p,by rw [map_mul,← derivative_ofPowerSeries, show ofPowerSeries ℤ K PowerSeries.X = single 1 1 from PowerSeries.coe_X],by simp⟩

theorem zpow_scaled_derivative {p : LaurentSeries K} (hp : p = single 1 1)
    (m : ℤ) (f : LaurentSeries K) :
    p^(m+1)*derivative K f = p*derivative K (p^m*f) - (m : LaurentSeries K)*(p^m*f) := by
  subst p
  rw [← RatFunc.single_zpow,← RatFunc.single_zpow,derivative_single_mul,mul_add,← mul_assoc,
    mul_left_comm (single 1 1) (m : LaurentSeries K),← mul_assoc (single 1 1)]
  simp only [single_mul_single,one_mul]
  rw [show 1+(m-1) = m by omega, show 1+m=m+1 by omega]
  ring

end LaurentSeries
