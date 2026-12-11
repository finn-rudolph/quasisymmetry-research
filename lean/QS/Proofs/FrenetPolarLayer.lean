module

public import QS.Proofs.FrenetMixedLayer
public import QS.Proofs.FrenetW31Check
public import QS.Data.FrenetPolarLayers
public import QS.Data.RegularPolarFaces

@[expose] public section
namespace QS.TStar.Frenet.Polar
open Cert Expansion

inductive FieldRow where
  | radial | trace | mixed | difference

def FieldRow.row : FieldRow → PolarFace.Row
  | .radial => .c3 | .trace => .w11 | .mixed => .w30 | .difference => .w31

def FieldRow.chart : FieldRow → Layer.Chart
  | .radial => ⟨true,true,14,0⟩
  | .trace | .mixed => ⟨true,false,15,1⟩
  | .difference => ⟨true,true,15,0⟩

def FieldRow.expanded : FieldRow → CPoly
  | .radial => expandedC3 | .trace => expandedW11 | .mixed => expandedW30 | .difference => expandedW31

def FieldRow.face : FieldRow → CPoly
  | .radial => c3 | .trace => w11 | .mixed => w30 | .difference => w31

private def parts (w : FieldRow) := (Layer.split w.chart w.expanded).getD ([],[])

private theorem split_rows (w : FieldRow) :
    Layer.split w.chart w.expanded = some ((parts w).1,(parts w).2) := by
  cases w <;> decide +kernel

private theorem faces (w : FieldRow) :
    checkSum [([(1,0)],(parts w).1),([(-2,0)],w.face)] = true := by
  cases w <;> decide +kernel

def jetOf {R : Type} (dl : R) (y : ℕ → R) : PolarFace.Jet R :=
  ⟨y 0,y 2,y 3,y 4,y 7,y 9,y 8,y 10,
    ⟨dl,y 5,y 19,y 20,y 21,y 22,y 23,y 24,y 25,y 26,y 27,y 28,y 29,y 30⟩⟩

-- Decode the four face polynomials, including the 48-term difference row.
set_option maxHeartbeats 1200000 in
theorem face_value {R : Type} [CommRing R] (w : FieldRow) (dl : R) (y : ℕ → R) :
    eval y w.face = PolarFace.value (jetOf dl y) w.row := by
  cases w
  all_goals
    simp only [FieldRow.face,FieldRow.row,c3,w11,w30,w31,c3_0,w11_0,w30_0,w31_0,
      List.flatten_cons,List.flatten_nil,List.append_nil,eval_cons,eval_nil,
      PolarFace.value,PolarFace.c3,PolarFace.w11,PolarFace.w30,PolarFace.w31,jetOf]
    repeat' rw [mono_eq_prod_of_lt y (N := 24) (by decide +kernel)]
    norm_num [Finset.prod_range_succ,digit] <;> ring

theorem equation {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)} (p : RegularChartPoint k δ ν)
    (hz : p.z ≠ 0) (y : ℕ → F) (ha : y 0 = p.t*p.z^2) (hv : y 1 = p.z⁻¹)
    (hs : ∀ i, coords p (i+2) = y (i+2)) (w : FieldRow) (hzrow : eval (coords p) w.expanded = 0) :
    ∃ r : CPoly, 2*eval y w.face + y 0^w.chart.ampFactor*y 1*eval y r = 0 := by
  have hwall : w.chart.wall = true := by cases w <;> rfl
  have hx := Layer.split_spec w.chart (coords p) y p.t_ne hz
    (by simpa [Layer.amp,hwall,coords] using ha) (by simpa [Layer.small,hwall,coords] using hv)
    hs (p := w.expanded) (f := (parts w).1) (r := (parts w).2) (split_rows w)
  rw [hzrow] at hx
  have h := (mul_eq_zero.mp hx.symm).resolve_left (mul_ne_zero (pow_ne_zero _ p.t_ne) (pow_ne_zero _ hz))
  have hf := checkSum_sound y _ (faces w)
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,
    eval_nil,mul_one,add_zero,Int.cast_ofNat,Int.cast_neg,Int.cast_one,one_mul] at hf
  exact ⟨(parts w).2, by linear_combination h-hf⟩

theorem integral_remainder {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)} (p : RegularChartPoint k δ ν)
    (hz : p.z ≠ 0) (y : ℕ → valRing ν) (ha : (y 0:F) = p.t*p.z^2)
    (hv : (y 1:F) = p.z⁻¹) (hs : ∀ i, coords p (i+2) = (y (i+2):F))
    (w : FieldRow) (hzrow : eval (coords p) w.expanded = 0) (dl : valRing ν) :
    ∃ u : valRing ν, PolarFace.value (jetOf dl y) w.row = y 0^w.chart.ampFactor*y 1*u := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  let half := placeConstants p.place (1/2)
  have hh : 2*half = 1 := by
    apply Subtype.ext
    change (2:F)*algebraMap ℂ F (1/2) = 1
    rw [map_div₀,map_one,map_ofNat]; norm_num
  obtain ⟨r,he⟩ := equation p hz (fun i => (y i:F)) ha hv hs w hzrow
  have e : 2*eval y w.face + y 0^w.chart.ampFactor*y 1*eval y r = 0 := by
    apply Subtype.ext
    let f := (valRing ν).subtype
    change f (2*eval y w.face + y 0^w.chart.ampFactor*y 1*eval y r) = f 0
    simp only [map_add,map_mul,map_ofNat,map_zero,map_pow,ChartRowCert.map_eval]
    exact he
  refine ⟨-half*eval y r,?_⟩
  rw [←face_value]
  linear_combination half*e - eval y w.face*hh

end QS.TStar.Frenet.Polar
