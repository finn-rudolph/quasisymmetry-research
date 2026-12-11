module

public import QS.Defs.IsGerm
public import QS.Data.M155Alt3FiniteSeries
public import QS.Defs.CertPlaceMeaning
import QS.Proofs.Places
import QS.Lib.CertBranchEval
import QS.Lib.LaurentDerivative
import Mathlib.Tactic

/-! The chart letters and their seven-coefficient windows in the parameter p = √t. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof
open TStar HahnSeries Cert.Place Cert.Data

noncomputable section
abbrev L := LaurentSeries ℂ
def p : L := single 1 1

theorem p_ne_zero : p ≠ 0 := single_ne_zero one_ne_zero

/-- Values of X, M and W after multiplication by p. -/
def inputsAt (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] L) (i : ℕ) : L :=
  match i with
  | 0 => p * φ (xMean k)
  | 1 => p * φ (ell k)
  | 2 => p * φ (coord .c - coord .d)
  | _ => 0

def profiles (k : Constants ℂ) : Fin 14 → ℂ :=
  ![k.dl,k.hF,k.hFF,k.hFFF,k.hFFFF,k.omF,k.omG,k.lFF,k.lFG,k.lGG,k.mFFF,k.mFFG,k.mFGG,k.mGGG]

/-- X₀..X₆, M₀..M₆, W₀..W₆ followed by the fourteen profile constants. -/
def point (k : Constants ℂ) (a : ℕ → L) (j : ℕ) : ℂ :=
  if j < 21 then (a (j/7)).coeff ((j%7 : ℕ) : ℤ)
  else if hj : j < 35 then profiles k ⟨j-21, by omega⟩ else 0

def slot (i : ℕ) : Cert.Place.Poly := ⟨Cert.Branch.coord i, 1⟩

theorem slot_value {F : Type*} [Field F] (x : ℕ → F) (i : ℕ) : (slot i).value x = x i := by
  simp [slot, Cert.Place.Poly.value, Cert.Branch.eval_coord]

private def window (j : ℕ) : Window :=
  ⟨(List.range 7).map (fun (i : ℕ) => ((i : ℤ), slot (j*7+i))), some 7⟩

private theorem window_shape :
    M155Alt3FiniteSeries.inputs = [window 0, window 1, window 2] := by rfl

theorem windows (k : Constants ℂ) (a : ℕ → L) (ha : ∀ i < 3, 0 ≤ (a i).orderTop)
    (j : ℕ) (w : Window) (hj : M155Alt3FiniteSeries.inputs[j]? = some w) :
    HasCoefficients (point k a) w (a j) := by
  rw [window_shape] at hj
  have h3 : j < 3 := (List.getElem?_eq_some_iff.mp hj).choose
  have heq : w = window j := by interval_cases j <;> simpa using hj.symm
  subst w
  intro i hi
  have h7 : i < 7 := hi 7 rfl
  by_cases h0 : i < 0
  · have hz := le_orderTop_iff_forall.mp (ha j h3) i (WithTop.coe_lt_zero.mpr h0)
    rw [hz]
    simp [Window.coefficient,window,List.range_succ,ite_eq_right (show i ≠ 0 by omega),
      ite_eq_right (show i ≠ 1 by omega),ite_eq_right (show i ≠ 2 by omega),ite_eq_right (show i ≠ 3 by omega),
      ite_eq_right (show i ≠ 4 by omega),ite_eq_right (show i ≠ 5 by omega),ite_eq_right (show i ≠ 6 by omega)]
  · have hslot (m : ℕ) (hm : m < 7) : (point k a) (j*7+m) = (a j).coeff m := by
      simp only [point, ite_eq_left (show j*7+m<21 by omega)]
      congr 2 <;> omega
    interval_cases i <;>
      norm_num [Window.coefficient,window,List.range_succ,slot_value] <;> first | exact (hslot 0 (by decide)).symm | apply Eq.symm; apply hslot; decide

theorem constValue (z : ℂ) : algebraMap ℂ L z = C z := by
  rw [HahnSeries.algebraMap_apply', PowerSeries.algebraMap_apply, ofPowerSeries_C, Algebra.algebraMap_self_apply]

theorem speed_eq (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] L) (V : L) (hg : IsGerm k φ V)
    (ht : φ (coord .t) = p^2) : V = -(p*φ (ell k))/2 := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  have he : φ (D k (coord .t)) = -(φ (coord .t) * φ (ell k)) := by
    rw [← map_mul, ← map_neg]
    apply congrArg φ
    rw [ell]
    linear_combination -(D k (coord .t))*coord_t_mul_curv
  rw [hg.2.1,ht] at he
  have hp : LaurentSeries.derivative ℂ (p^2) = 2*p := by
    change laurentDerivation ℂ (p^2) = _
    rw [Derivation.leibniz_pow]
    simp [p, laurentDerivation_apply,LaurentSeries.derivative_apply,LaurentSeries.hasseDeriv_single]
  rw [hp] at he
  apply mul_left_cancel₀ p_ne_zero
  linear_combination he/2

theorem speed_value (k : Constants ℂ) (a : ℕ → L) (V : L)
    (h : V = -(a 1)/2) : curveValue (point k a) a V M155Alt3FiniteSeries.speed = V := by
  change -(a 1) * (Cert.Place.Poly.value (fun j => C ((point k a) j)) ⟨[(1,0)],2⟩) = V
  simp [Cert.Place.Poly.value,Cert.mono_zero,h,div_eq_mul_inv]

end
end QS.CurveNoPoleIIIProof
