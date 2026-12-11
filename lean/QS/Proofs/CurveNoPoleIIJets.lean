module

public import QS.Proofs.CurveNoPoleIIField
public import QS.Proofs.CurveNoPoleIIRowEvaluation
public import QS.Proofs.ChartJetRing
import QS.Proofs.PlaceTwisted
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open TStar Cert.Place Cert.Data.M152CurveIiAlt2Series ChartRows

noncomputable section
variable {k : Constants ℂ} (c : Canonical k) [CharZero (LaurentSeries ℂ)]

theorem Models.derivative {e : Expr} {z : ChartRing} (h : Models c e (c.φ z)) :
    Models c (.deriv e) (c.φ (D k z)) := by
  change c.W * LaurentSeries.derivative ℂ (value c e) = _
  rw [h,← c.germ.2.1]

private theorem coord_jet₂ :
    Models c chart_r2 (c.φ (ringJet k false 2)) ∧
      Models c chart_s2 (c.φ (ringJet k true 2)) := by
  have h := congrArg c.φ (PlaceTwisted.proof k).2
  simp only [jetR,jetS,Derivation.map_one_eq_zero,map_zero,mul_one,zero_add,
    map_add,map_sub,map_mul,map_ofNat] at h
  constructor
  · apply Eq.trans (show value c chart_r2 = _ from Models.add (average_value c) (chart_e_value c))
    simp only [ringJet,Bool.false_eq_true,ite_false,map_add,map_mul]
    ring
  · apply Eq.trans (show value c chart_s2 = _ from Models.add (average_value c) (Models.neg (chart_e_value c)))
    simp only [ringJet,ite_true,map_add,map_mul]
    linear_combination -h

private theorem next_jet (b : Bool) (j : ℕ) {s e : Expr}
    (hs : Models c s (c.φ (coord (if b then .v else .u))))
    (he : Models c e (c.φ (ringJet k b (j+1)))) :
    Models c (.add (.deriv e) (.mul s e)) (c.φ (ringJet k b (j+2))) := by
  apply Eq.trans ((he.derivative c).add (hs.mul he))
  rw [ringJet,map_add,map_mul]

def rawValue (i : ℕ) : LaurentSeries ℂ :=
  if h : i < 24 then StationaryRows.inputs k c.φ ⟨i,h⟩ else
  if i < 26 then 0 else c.φ (ringJet k (i % 2 == 1) ((i-26)/2+1))

theorem images_value (i : Fin images.length) : value c images[i] = rawValue c i := by
  simp only [Fin.getElem_fin]
  by_cases h : i.val < 24
  · rw [rawValue,dif_pos h]
    have e := image_model c ⟨i,h⟩
    simpa only [Models,image,List.getElem?_eq_getElem i.isLt,Option.getD_some] using e
  have hu : Models c chart_u (c.φ (coord .u)) := chart_u_value c
  have hv : Models c chart_v (c.φ (coord .v)) := chart_v_value c
  have ⟨r2,s2⟩ := coord_jet₂ c
  have r3 : Models c chart_r3 (c.φ (ringJet k false 3)) := next_jet c false 1 hu r2
  have s3 : Models c chart_s3 (c.φ (ringJet k true 3)) := next_jet c true 1 hv s2
  have r4 : Models c chart_r4 (c.φ (ringJet k false 4)) := next_jet c false 2 hu r3
  have s4 : Models c chart_s4 (c.φ (ringJet k true 4)) := next_jet c true 2 hv s3
  have r5 : Models c chart_r5 (c.φ (ringJet k false 5)) := next_jet c false 3 hu r4
  have s5 : Models c chart_s5 (c.φ (ringJet k true 5)) := next_jet c true 3 hv s4
  have r6 : Models c chart_r6 (c.φ (ringJet k false 6)) := next_jet c false 4 hu r5
  have s6 : Models c chart_s6 (c.φ (ringJet k true 6)) := next_jet c true 4 hv s5
  have zero : Models c (.coeff .zero) 0 := by
    simp [Models,value,curveValue,Expr.value,Cert.Place.Poly.zero,Cert.Place.Poly.value,Cert.eval]
  rcases i with ⟨i,hi⟩
  change i < 38 at hi
  simp only at h
  have lo : 24 ≤ i := by omega
  interval_cases i
  · exact zero
  · exact zero
  · change value c chart_u = _
    norm_num [rawValue,ringJet]
    exact hu
  · change value c chart_v = _
    norm_num [rawValue,ringJet]
    exact hv
  · change value c chart_r2 = _
    norm_num [rawValue]
    exact r2
  · change value c chart_s2 = _
    norm_num [rawValue]
    exact s2
  · change value c chart_r3 = _
    norm_num [rawValue]
    exact r3
  · change value c chart_s3 = _
    norm_num [rawValue]
    exact s3
  · change value c chart_r4 = _
    norm_num [rawValue]
    exact r4
  · change value c chart_s4 = _
    norm_num [rawValue]
    exact s4
  · change value c chart_r5 = _
    norm_num [rawValue]
    exact r5
  · change value c chart_s5 = _
    norm_num [rawValue]
    exact s5
  · change value c chart_r6 = _
    norm_num [rawValue]
    exact r6
  · change value c chart_s6 = _
    norm_num [rawValue]
    exact s6

end
end QS.CurveNoPoleIIProof
