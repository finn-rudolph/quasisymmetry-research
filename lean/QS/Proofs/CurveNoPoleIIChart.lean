module

public import QS.Proofs.CurveNoPoleIIWindows
import QS.Proofs.Places
public import QS.Proofs.TypeIICanonicalBounds
import QS.Lib.CertChart
import QS.Lib.LaurentDerivative
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic



@[expose] public section
namespace QS.CurveNoPoleIIProof

open TStar HahnSeries Cert.Place Cert.Data.M152CurveIiAlt2Series

noncomputable section
variable {k : Constants ℂ} (c : Canonical k)

def value := curveValue (letters c) (args c) c.W

/-- A stored expression evaluates to the specified actual germ element. -/
def Models (e : Expr) (z : LaurentSeries ℂ) : Prop := value c e = z

variable {c} in
theorem Models.add {e f : Expr} {z w : LaurentSeries ℂ} (a : Models c e z)
    (b : Models c f w) : Models c (.add e f) (z+w) := congrArg₂ (·+·) a b
variable {c} in
theorem Models.mul {e f : Expr} {z w : LaurentSeries ℂ} (a : Models c e z)
    (b : Models c f w) : Models c (.mul e f) (z*w) := congrArg₂ (·*·) a b
variable {c} in
theorem Models.neg {e : Expr} {z : LaurentSeries ℂ} (a : Models c e z) :
    Models c (.neg e) (-z) := congrArg Neg.neg a
variable {c} in
theorem Models.pow {e : Expr} {z : LaurentSeries ℂ} (a : Models c e z) (n : ℕ) :
    Models c (.pow e n) (z^n) := congrArg (·^n) a

theorem integer (z : ℤ) (d : ℕ) :
    value c (.coeff ⟨[(z,nat_lit 0)],d⟩) = (z : LaurentSeries ℂ) / d := by
  simp [value, curveValue, Expr.value, Cert.Place.Poly.value, Cert.eval, Cert.mono_zero]

theorem letter (n : ℕ) :
    value c (.coeff (.variable n)) = HahnSeries.C (letters c n) :=
  variable_value _ n

theorem const_eq (z : ℂ) : HahnSeries.C z = c.φ (algebraMap ℂ ChartRing z) := by
  rw [AlgHom.commutes,HahnSeries.algebraMap_apply' ℤ,PowerSeries.algebraMap_apply,
    HahnSeries.ofPowerSeries_C]
  simp

theorem parameter_position :
    c.W = TypeIIJets.par ℂ * (c.φ (coord .c) + c.φ (coord .d) - c.φ (xMean k)) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  let p := TypeIIJets.par ℂ
  have h := c.germ.2.1 (coord .t)
  rw [D_coord_t,map_mul,map_sub,map_mul,map_sub,map_add,map_mul,map_ofNat] at h
  rw [TypeIIJets.differential_t_canonical c.curvature,TypeIIJets.t_canonical c.curvature] at h
  have hx := congrArg c.φ (xMean_eq k)
  simp only [map_mul,map_add,map_ofNat] at hx
  rw [TypeIIJets.t_canonical c.curvature] at hx
  apply mul_left_cancel₀ (TypeIIJets.par_ne_zero (K := ℂ))
  linear_combination 2 * h + (TypeIIJets.par ℂ)^2 / 2 * hx

theorem chart_t_value : value c chart_t = c.φ (coord .t) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  change -(value c (.coeff ⟨[(1,0)],1⟩)) * value c (.coeff ⟨[(1,0)],4⟩) *
    (TypeIIJets.par ℂ)^2 = _
  rw [integer,integer,TypeIIJets.t_canonical c.curvature]
  norm_num <;> ring

theorem chart_c_value : value c chart_c = c.φ (coord .c) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  change (c.W*(TypeIIJets.par ℂ)⁻¹ + c.φ (xMean k) + c.φ (coord .c - coord .d)) *
    value c (.coeff ⟨[(1,0)],2⟩) = _
  rw [parameter_position,integer,map_sub]
  field_simp [TypeIIJets.par_ne_zero]
  ring

theorem chart_d_value : value c chart_d = c.φ (coord .d) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  change (c.W*(TypeIIJets.par ℂ)⁻¹ + c.φ (xMean k) + -c.φ (coord .c - coord .d)) *
    value c (.coeff ⟨[(1,0)],2⟩) = _
  rw [parameter_position,integer,map_sub]
  field_simp [TypeIIJets.par_ne_zero]
  ring

private theorem dl_value : value c (.coeff ⟨[(Int.ofNat (nat_lit 1), nat_lit 24519928653854221733733552434404946937899825954937634816)],1⟩) =
    c.φ (algebraMap ℂ ChartRing k.dl) := (letter c 23).trans (const_eq c k.dl)

private theorem hF_value : value c (.coeff ⟨[(Int.ofNat (nat_lit 1), nat_lit 6277101735386680763835789423207666416102355444464034512896)],1⟩) =
    c.φ (algebraMap ℂ ChartRing k.hF) := (letter c 24).trans (const_eq c k.hF)

theorem chart_a_value : value c chart_a = c.φ (coord .a) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  have x : Models c (.input 1) (c.φ (xMean k)) := rfl
  have rhs := x.add ((Models.mul (Models.mul (dl_value c) (chart_t_value c))
    (integer c (Int.ofNat (nat_lit 1)) 2)).neg)
  apply Eq.trans (show value c chart_a = _ from rhs)
  have h := congrArg c.φ (xMean_eq k)
  simp only [map_mul,map_add,map_ofNat] at h
  norm_num only [Int.cast_ofNat, Nat.cast_one, Nat.cast_ofNat] 
  linear_combination h / 2

theorem chart_sigma_value : value c chart_sigma = c.φ (sigma k) := by
  have e := (Models.mul (dl_value c) (chart_t_value c)).add
    (Models.mul (integer c (Int.ofNat (nat_lit 2)) 1)
      (Models.add (chart_c_value c) (Models.neg (chart_d_value c))))
  apply Eq.trans (show value c chart_sigma = _ from e)
  simp only [sigma,map_add,map_mul,map_ofNat,map_sub,sub_eq_add_neg]
  norm_num

theorem chart_u_value : value c chart_u = c.φ (coord .u) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  change (c.W * LaurentSeries.derivative ℂ (value c chart_c)) * (value c chart_c)⁻¹ +
    -(value c chart_sigma) = _
  rw [chart_c_value,chart_sigma_value,← c.germ.2.1,D_coord_c,map_mul,map_add]
  field_simp [(Cert.isUnit_coord_c.map c.φ).ne_zero]
  ring

theorem chart_v_value : value c chart_v = c.φ (coord .v) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  change (c.W * LaurentSeries.derivative ℂ (value c chart_d)) * (value c chart_d)⁻¹ +
    value c chart_sigma = _
  rw [chart_d_value,chart_sigma_value,← c.germ.2.1,D_coord_d,map_mul,map_sub]
  field_simp [(Cert.isUnit_coord_d.map c.φ).ne_zero]
  ring

theorem chart_D_a_value : value c chart_D_a = c.φ (D k (coord .a)) := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  have e := (Models.add (Models.neg (Models.pow (chart_a_value c) 2))
    (Models.neg (Models.mul (Models.mul (Models.mul (integer c (Int.ofNat (nat_lit 2)) 1)
      (chart_c_value c)) (dl_value c)) (chart_t_value c)))).add (hF_value c)
  apply Eq.trans (show value c chart_D_a = _ from e)
  rw [D_coord_a,map_sub,map_sub,map_mul,map_mul,map_mul,map_pow,map_ofNat]
  norm_num only [Int.cast_ofNat, Nat.cast_one, Nat.cast_ofNat,div_one]
  ring

end
end QS.CurveNoPoleIIProof
