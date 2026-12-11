module

public import QS.Proofs.FrenetTraceLayer
public import QS.Proofs.FrenetW30Check

@[expose] public section
namespace QS.TStar.Frenet
open Cert Expansion

def mixedChart : Layer.Chart := ⟨false,false,17,5⟩
private def parts := (Layer.split mixedChart expandedW30).getD ([],[])

private theorem mixedSplit : Layer.split mixedChart expandedW30 = some (parts.1,parts.2) := by decide +kernel

private theorem mixedFace :
    checkSum [([(1,0)],parts.1),([(-2,0)],SlopeChart.mixed.num)] = true := by decide +kernel

theorem raw_at_zero {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}
    (p : RegularChartPoint k δ ν) (j : Fin 4) :
    eval (letters k p.point 1 1) (ChartRowCert.rawTarget j) = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  have h := raw_row k p.point one_ne_zero 1 j
  rw [p.vanishes (row k j) (Ideal.subset_span ⟨(0,j),rfl⟩),mul_zero] at h
  apply (div_eq_zero_iff.mp h).resolve_right
  fin_cases j <;> norm_num [rowDen,JetRows.H03_den,JetRows.W12_den,JetRows.W21_den,JetRows.H04_den]

theorem mixed_at_zero {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}
    (p : RegularChartPoint k δ ν) (b : Bool) :
    eval (letters k p.point 1 1) (mixedRaw b) = 0 :=
  mixedRaw_zero _ (raw_at_zero p 1) (raw_at_zero p 2) b

theorem mixed_zero {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}
    (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) : eval (coords p) expandedW30 = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  exact expanded_zero _ _ (image_eq p hz) _ _ _ _ _ W30Division W30Bound (mixed_at_zero p false)

theorem mixed_equation {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}
    (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) (y : ℕ → F)
    (ha : y 0 = p.t*p.z) (hr : y 1 = (p.t*p.z^2)⁻¹)
    (hs : ∀ i, coords p (i+2) = y (i+2)) :
    ∃ r : CPoly, 2*eval y SlopeChart.mixed.num + y 1*eval y r = 0 := by
  have hx := Layer.split_spec mixedChart (coords p) y p.t_ne hz ha hr hs
    (p := expandedW30) (f := parts.1) (r := parts.2) mixedSplit
  rw [mixed_zero p hz] at hx
  change 0 = p.t^17*p.z^5*(eval y parts.1 + y 0^0*y 1*eval y parts.2) at hx
  have h := (mul_eq_zero.mp hx.symm).resolve_left (mul_ne_zero (pow_ne_zero _ p.t_ne) (pow_ne_zero _ hz))
  have hf := checkSum_sound y _ mixedFace
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,
    eval_nil,mul_one,add_zero,Int.cast_ofNat,Int.cast_neg,Int.cast_one,one_mul] at hf
  simp only [pow_zero,one_mul] at h
  exact ⟨parts.2, by linear_combination h-hf⟩

theorem mixed_value {R : Type} [CommRing R] (y : ℕ → R) :
    eval y SlopeChart.mixed.num =
      SupercriticalSlope.mixed (y 2) (y 3) (y 4) (y 0*y 6) (y 5) (y 7) (y 8) := by
  simp only [SlopeChart.mixed,eval_cons,eval_nil]
  unfold SupercriticalSlope.mixed
  repeat' rw [mono_eq_prod_of_lt y (N := 9) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

end QS.TStar.Frenet
