module

public import QS.Proofs.FrenetFieldExpansion
public import QS.Lib.FrenetLayers
public import QS.Data.RegularSlopeChart
public import QS.Data.SupercriticalSlope

@[expose] public section
namespace QS.TStar.Frenet
open Cert Expansion
def traceChart : Layer.Chart := ⟨false,false,16,3⟩

private def parts := (Layer.split traceChart expandedW11).getD ([],[])

private theorem traceSplit : Layer.split traceChart expandedW11 = some (parts.1,parts.2) := by decide +kernel

private theorem traceFace :
    checkSum [([(2,0)],parts.1),([(-1,0)],SlopeChart.trace.num)] = true := by decide +kernel

theorem trace_equation {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}
    (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) (y : ℕ → F)
    (ha : y 0 = p.t*p.z) (hr : y 1 = (p.t*p.z^2)⁻¹)
    (hs : ∀ i, coords p (i+2) = y (i+2)) :
    ∃ r : CPoly, eval y SlopeChart.trace.num + 2*y 1*eval y r = 0 := by
  have hx := Layer.split_spec traceChart (coords p) y p.t_ne hz ha hr hs
    (p := expandedW11) (f := parts.1) (r := parts.2) traceSplit
  rw [field_trace_zero p hz] at hx
  change 0 = p.t^16*p.z^3*(eval y parts.1 + y 0^0*y 1*eval y parts.2) at hx
  have h := (mul_eq_zero.mp hx.symm).resolve_left (mul_ne_zero (pow_ne_zero _ p.t_ne) (pow_ne_zero _ hz))
  have hf := checkSum_sound y _ traceFace
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,
    eval_nil,mul_one,add_zero,Int.cast_ofNat,Int.cast_neg,Int.cast_one,neg_one_mul] at hf
  simp only [pow_zero,one_mul] at h
  exact ⟨parts.2, by linear_combination 2*h-hf⟩

theorem trace_value {R : Type} [CommRing R] (y : ℕ → R) :
    eval y SlopeChart.trace.num =
      SupercriticalSlope.trace (y 2) (y 3) (y 4) (y 0*y 6) (y 5) (y 8) := by
  simp only [SlopeChart.trace,eval_cons,eval_nil]
  simp only [mono_eq_prod_of_lt y (N := 9) (by decide : 131072 < 256^9)]
  unfold SupercriticalSlope.trace
  repeat' rw [mono_eq_prod_of_lt y (N := 9) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

end QS.TStar.Frenet
