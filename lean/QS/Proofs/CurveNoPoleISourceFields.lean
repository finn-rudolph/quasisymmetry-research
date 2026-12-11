module

public import QS.Proofs.CurveNoPoleICharts
public import QS.Lib.CertTwistedLetters
import QS.Proofs.PlaceTwisted
import QS.Proofs.Places
import QS.Lib.CertChart
public import QS.Lib.ChartExpressions
import QS.Lib.CertPlaceResidue
import Mathlib.Tactic

/-! Identify the four stored true-jet differential equations with the
frozen chart field before any substitution in a series chart. -/

@[expose] public section
namespace QS.CurveNoPoleIProof.SourceField
open Cert Cert.Place TStar ChartCalc
noncomputable section

def certificate : Fin 4 → Clearing :=
  ![Data.M155ClearingC3.cert,Data.M155ClearingCv.cert,Data.M155ClearingW11.cert,Data.M155ClearingDa.cert]

def component : Fin 4 → Coord := ![.u,.v,.eta,.a]

def lhs : Fin 4 → ChartCalc.Expr :=
  let sub := fun (x y : ChartCalc.Expr) => x.add y.neg
  let v := ChartCalc.Expr.var
  ![sub (v 28) ((v 4).pow 2),sub (v 29) ((v 5).pow 2),
    (.rat (1/2) : ChartCalc.Expr).mul (sub (sub (v 30) ((v 4).mul (v 28)))
      (sub (v 31) ((v 5).mul (v 29)))),v 25]

def identity (i : Fin 4) : ChartCalc.Expr :=
  let s := (certificate i).source
  let p := ChartCalc.Expr.raw .var 38 s.num s.den
  (p.add (lhs i).neg).add (ChartCalc.Expr.chart (fun j => .var j) (fieldTable (component i)))

-- Each identity compares the actual frozen numerator to the chart field, before
-- the derivative symbols are interpreted as elements of the chart ring.
set_option maxHeartbeats 1600000 in
theorem check (i : Fin 4) : (identity i).zeroCheck 0 = true := by fin_cases i <;> decide +kernel

theorem scope_ok (i : Fin 4) : (certificate i).source.num.all (fun t => t.2 < 256^38) = true := by
  fin_cases i <;> decide +kernel

variable {F : Type} [Field F] [CharZero F] [Algebra ℂ F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)

private theorem lhs_value (i : Fin 4) : (lhs i).value (φ ∘ clearingLetters k false) =
    φ (D k (coord (component i))) := by
  fin_cases i
  · change φ (jetR k 2) + -(φ (coord .u)^2) = φ (D k (coord .u))
    rw [show jetR k 2 = D k (coord .u) + coord .u * coord .u by simp [jetR,jetR_one]]
    simp only [map_add,map_mul]
    ring
  · change φ (jetS k 2) + -(φ (coord .v)^2) = φ (D k (coord .v))
    rw [show jetS k 2 = D k (coord .v) + coord .v * coord .v by simp [jetS,jetS_one]]
    simp only [map_add,map_mul]
    ring
  · change (↑(1/2 : ℚ) : F) * ((φ (jetR k 3) + -(φ (coord .u)*φ (jetR k 2))) +
      -(φ (jetS k 3) + -(φ (coord .v)*φ (jetS k 2)))) = φ (D k (coord .eta))
    have H := congrArg (fun f => φ (D k f)) (PlaceTwisted.proof k).2
    simp only [Derivation.leibniz,show D k (2 : ChartRing) = 0 from (D k).map_natCast 2,smul_eq_mul,mul_zero,add_zero,map_sub,
      map_add,map_mul,map_zero,map_ofNat] at H
    rw [show jetR k 3 = D k (jetR k 2) + coord .u * jetR k 2 from rfl,
      show jetS k 3 = D k (jetS k 2) + coord .v * jetS k 2 from rfl]
    simp only [map_add,map_mul,Rat.cast_div,Rat.cast_one,Rat.cast_ofNat]
    linear_combination -H/2
  · rfl

theorem source_zero (i : Fin 4) : φ ((certificate i).source.qeval (clearingLetters k false)) = 0 := by
  let y := φ ∘ clearingLetters k false
  have H := ChartCalc.Expr.value_zero_of_check y (B := 0) (by rw [mono_zero]; exact one_ne_zero) _ (check i)
  simp only [identity,ChartCalc.Expr.value,ChartCalc.Expr.raw_value _ _ _ _ _ (scope_ok i),
    ChartCalc.Expr.chart_value] at H
  have htable : (fieldTable (component i)).eval (fun j => y j) = φ (D k (coord (component i))) := by
    rw [D,chartDerivation_coord,field,proj_specialize,map_mul,TermTable.eval]
    rw [show φ (algebraMap ℚ ChartRing _) = _ from RingHom.map_rat_algebraMap φ.toRingHom _]
    congr 1
    rw [show φ (_ : ChartRing) = φ.toRingHom _ from rfl,numerator_map]
    apply congrArg (fieldTable (component i)).numerator
    funext j
    change φ (clearingLetters k false j) = _
    simp [clearingLetters,j.isLt]
  change _ + -(lhs i).value y + (fieldTable (component i)).eval (fun j => y j) = 0 at H
  rw [htable,lhs_value] at H
  have hmap (p : CPoly) : φ (eval (clearingLetters k false) p) = eval y p := by
    simp [eval,mono,map_list_sum,List.map_map,Function.comp_def,y,map_prod]
  have hm (p : Place.Poly) : φ (p.qeval (clearingLetters k false)) = p.qeval y := by
    unfold Place.Poly.qeval
    rw [map_mul,hmap]
    change φ.toRingHom (algebraMap ℚ ChartRing _) * _ = _
    rw [RingHom.map_rat_algebraMap]
  rw [hm,qeval_eq_value,Place.Poly.value]
  linear_combination H

end
end QS.CurveNoPoleIProof.SourceField
