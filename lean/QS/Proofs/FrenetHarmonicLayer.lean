module

public import QS.Proofs.FrenetPolarLayer
public import QS.Proofs.FrenetH03Check
public import QS.Proofs.FrenetH04Check

@[expose] public section
namespace QS.TStar.Frenet.Polar
open Cert Expansion

def harmonicChart : Layer.Chart := ⟨true,true,16,0⟩
def numerator (quartic : Bool) := if quartic then expandedH04 else expandedH03
def harmonicParts (q : Bool) := (Layer.split harmonicChart (numerator q)).getD ([],[])

def harmonicFace (q : Bool) := (harmonicParts q).1

private theorem harmonicSplit (q : Bool) :
    Layer.split harmonicChart (numerator q) = some (harmonicFace q,(harmonicParts q).2) := by
  cases q <;> decide +kernel

private theorem cubicCheck : checkSum [
    ([(2,0)],harmonicFace false),([(-1,0)],h30),([(3,1)],c3),([(6,1)],w11)] = true := by
  decide +kernel

private theorem quarticCheck : checkSum [
    ([(4,0)],harmonicFace true),([(-1,0)],h40),([(6,1)],h30),([(48,1),(-15,2)],c3),
    ([(24,1)],w30),([(-240,1),(24,2)],w11)] = true := by decide +kernel

-- Unpack the powers of up to 31 coordinates in the cubic face.
set_option maxHeartbeats 1500000 in
theorem h30_value {R : Type} [CommRing R] (dl : R) (y : ℕ → R) :
    eval y h30 = PolarFace.h30 (jetOf dl y) := by
  simp only [h30,h30_0,List.flatten_cons,List.flatten_nil,List.append_nil,eval_cons,eval_nil,
    PolarFace.h30,jetOf]
  repeat' rw [mono_eq_prod_of_lt y (N := 31) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

-- The quartic face has over a hundred terms in 31 coordinates.
set_option maxHeartbeats 3500000 in
theorem h40_value {R : Type} [CommRing R] (dl : R) (y : ℕ → R) :
    eval y h40 = PolarFace.h40 (jetOf dl y) := by
  simp only [h40,h40_0,List.flatten_cons,List.flatten_nil,List.append_nil,eval_cons,eval_nil,
    PolarFace.h40,jetOf]
  repeat' rw [mono_eq_prod_of_lt y (N := 31) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

theorem cubic_formula {R : Type} [CommRing R] (y : ℕ → R) :
    eval y h30 = 2*eval y (harmonicFace false) + 3*y 0*eval y c3 + 6*y 0*eval y w11 := by
  have e := checkSum_sound y _ cubicCheck
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,
    show mono y 1 = y 0 from mono_unit y 0,eval_nil,mul_one,add_zero,
    Int.cast_ofNat,Int.cast_neg,Int.cast_one,neg_one_mul] at e
  linear_combination -e

theorem quartic_formula {R : Type} [CommRing R] (y : ℕ → R) :
    eval y h40 = 4*eval y (harmonicFace true) + 6*y 0*eval y h30 +
      (48*y 0-15*y 0^2)*eval y c3 + 24*y 0*eval y w30 + (24*y 0^2-240*y 0)*eval y w11 := by
  have e := checkSum_sound y _ quarticCheck
  have m : mono y 2 = y 0^2 := by
    rw [mono_eq_prod_of_lt y (N := 1) (by decide)]
    simp [Finset.prod_range_succ,digit]
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,
    show mono y 1 = y 0 from mono_unit y 0,m,eval_nil,mul_one,add_zero,Int.cast_ofNat,
    Int.cast_neg,Int.cast_one,neg_one_mul] at e
  linear_combination -e

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

theorem difference_zero (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) :
    eval (coords p) expandedW31 = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  exact expanded_zero _ _ (image_eq p hz) _ _ _ _ _ W31Division W31Bound (mixed_at_zero p true)

private theorem harmonic_zero (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) (q : Bool) :
    eval (coords p) (numerator q) = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  cases q
  · exact expanded_zero _ _ (image_eq p hz) _ _ _ _ _ H03Division H03Bound (raw_at_zero p 0)
  · exact expanded_zero _ _ (image_eq p hz) _ _ _ _ _ H04Division H04Bound (raw_at_zero p 3)

theorem harmonic_remainder (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0)
    (y : ℕ → valRing ν) (ha : (y 0:F) = p.t*p.z^2) (hv : (y 1:F) = p.z⁻¹)
    (hs : ∀ i, coords p (i+2) = (y (i+2):F)) (q : Bool) :
    ∃ u : valRing ν, eval y (harmonicFace q) = y 0*y 1*u := by
  let f := (valRing ν).subtype
  have hx := Layer.split_spec harmonicChart (coords p) (fun i => f (y i)) p.t_ne hz ha hv hs
    (p := numerator q) (f := harmonicFace q) (r := (harmonicParts q).2) (harmonicSplit q)
  rw [harmonic_zero p hz] at hx
  have he := (mul_eq_zero.mp hx.symm).resolve_left (mul_ne_zero (pow_ne_zero _ p.t_ne) (pow_ne_zero _ hz))
  refine ⟨-eval y (harmonicParts q).2,?_⟩
  apply Subtype.ext
  change f (eval y (harmonicFace q)) = f (y 0*y 1*(-eval y (harmonicParts q).2))
  simp only [map_mul,map_neg,ChartRowCert.map_eval]
  change _ + f (y 0)^1*f (y 1)*_ = 0 at he
  rw [pow_one] at he
  linear_combination he

theorem core_remainder (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0)
    (y : ℕ → valRing ν) (ha : (y 0:F) = p.t*p.z^2) (hv : (y 1:F) = p.z⁻¹)
    (hs : ∀ i, coords p (i+2) = (y (i+2):F)) (w : FieldRow)
    (hw : eval (coords p) w.expanded = 0) :
    ∃ u : valRing ν, eval y w.face = y 0^w.chart.ampFactor*y 1*u := by
  rw [face_value w (placeConstants p.place k.dl)]
  exact integral_remainder p hz y ha hv hs w hw (placeConstants p.place k.dl)

theorem h30_remainder (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0)
    (y : ℕ → valRing ν) (ha : (y 0:F) = p.t*p.z^2) (hv : (y 1:F) = p.z⁻¹)
    (hs : ∀ i, coords p (i+2) = (y (i+2):F)) :
    ∃ u : valRing ν, eval y h30 = y 0*y 1*u := by
  obtain ⟨u,hu⟩ := harmonic_remainder p hz y ha hv hs false
  obtain ⟨c,hc⟩ := core_remainder p hz y ha hv hs .radial (field_radial_zero p hz)
  obtain ⟨w,hw⟩ := core_remainder p hz y ha hv hs .trace (field_trace_zero p hz)
  change eval y c3 = y 0^1*y 1*c at hc
  change eval y w11 = y 0^0*y 1*w at hw
  refine ⟨2*u+3*y 0*c+6*w,?_⟩
  rw [cubic_formula,hu,hc,hw]
  ring

theorem h40_remainder (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0)
    (y : ℕ → valRing ν) (ha : (y 0:F) = p.t*p.z^2) (hv : (y 1:F) = p.z⁻¹)
    (hs : ∀ i, coords p (i+2) = (y (i+2):F)) :
    ∃ u : valRing ν, eval y h40 = y 0*y 1*u := by
  obtain ⟨u,hu⟩ := harmonic_remainder p hz y ha hv hs true
  obtain ⟨v,hv'⟩ := h30_remainder p hz y ha hv hs
  obtain ⟨c,hc⟩ := core_remainder p hz y ha hv hs .radial (field_radial_zero p hz)
  obtain ⟨w,hw⟩ := core_remainder p hz y ha hv hs .trace (field_trace_zero p hz)
  obtain ⟨m,hm⟩ := core_remainder p hz y ha hv hs .mixed (mixed_zero p hz)
  change eval y c3 = y 0^1*y 1*c at hc
  change eval y w11 = y 0^0*y 1*w at hw
  change eval y w30 = y 0^0*y 1*m at hm
  refine ⟨4*u + 6*y 0*v + (48*y 0-15*y 0^2)*c + 24*m + (24*y 0-240)*w,?_⟩
  rw [quartic_formula,hu,hv',hc,hw,hm]
  ring

end QS.TStar.Frenet.Polar
