module

public import QS.Statements.TConstCurvOfLeaves
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
import QS.Lib.CurveParameterPlace
import QS.Lib.PositionField
import QS.Proofs.SurfaceFunctionField
import QS.Proofs.SurfaceParameters
import QS.Proofs.Places
import QS.Proofs.TStarPrimes
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace QS.TStar

public theorem constMod_iff_toFF_mem_bot (I : Ideal ChartRing) [I.IsPrime] (f : ChartRing) :
    ConstMod I f ↔ toFF I f ∈ (⊥ : IntermediateField ℂ (FunctionField I)) := by
  rw [IntermediateField.mem_bot]
  constructor
  · rintro ⟨a, ha⟩
    have he := (toFF_eq_zero_iff_mem I _).2 ha
    rw [map_sub, toFF_complex, sub_eq_zero] at he
    exact ⟨a,he.symm⟩
  · rintro ⟨a,ha⟩
    refine ⟨a, (toFF_eq_zero_iff_mem I _).1 ?_⟩
    rw [map_sub, toFF_complex, ha, sub_self]

public theorem toFF_D_eq_zero_of_const {I : Ideal ChartRing} [I.IsPrime]
    {k : Constants ℂ} (hs : IsDStable k I) {f : ChartRing} (hf : ConstMod I f) :
    toFF I (D k f) = 0 := by
  obtain ⟨b,hb⟩ := hf
  have hd := hs _ hb
  rw [map_sub, Derivation.map_algebraMap, sub_zero] at hd
  exact (toFF_eq_zero_iff_mem I _).2 hd

/-- At fixed nonzero curvature, x = c+d. The slope equation then recovers c from a and Da. -/
public theorem fixed_curvature_sum (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (ht : ConstMod I (coord .t)) :
    toFF I (coord .c) + toFF I (coord .d) = toFF I (xMean k) := by
  let _ : CharZero (FunctionField I) := Algebra.charZero_of_charZero ℂ _
  have e := toFF_D_eq_zero_of_const hs ht
  rw [D_coord_t, map_mul, mul_eq_zero] at e
  have e' := e.resolve_left (positionImage_ne_zero I 0)
  simp only [map_sub, map_mul, map_ofNat, map_add, toFF_complex] at e'
  rw [xMean, map_add, map_mul, toFF_complex, map_div₀, map_ofNat]
  linear_combination e' / 2

/-- At nonzero slope difference, fixed t and x force all chart functions to be constant. -/
public theorem nonconstant_mean_of_moving (k : Constants ℂ) (hk : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hs : IsDStable k I)
    (hm : Moving k I) (ht : ConstMod I (coord .t)) : ¬ ConstMod I (xMean k) := by
  intro hx
  let B : IntermediateField ℂ (FunctionField I) := ⊥
  have htB : toFF I (coord .t) ∈ B := (constMod_iff_toFF_mem_bot ..).mp ht
  have hxB : toFF I (xMean k) ∈ B := (constMod_iff_toFF_mem_bot ..).mp hx
  have ha := B.sub_mem hxB (B.mul_mem (B.algebraMap_mem (k.dl / 2)) htB)
  rw [xMean, map_add, map_mul, toFF_complex, add_sub_cancel_right] at ha
  have htop := differentialField_of_t_a k hk I B (fun f hf => by
    rw [toFF_D_eq_zero_of_const hs ((constMod_iff_toFF_mem_bot ..).mpr hf)]
    exact B.zero_mem) htB ha
  exact not_moving_of_constMod hs (fun i => (constMod_iff_toFF_mem_bot ..).mpr
    (show toFF I (coord i) ∈ B from htop ▸ IntermediateField.mem_top)) hm

end QS.TStar

namespace QS

open TStar

public theorem TConstCurvOfLeaves.proof : TConstCurvOfLeaves := by
  intro algebraic noPole k hk I hI hJ hs ht hm
  have hbound := algebraic k hk I hI hJ hs hm ht
  have hdim : trdegMod I = 1 := by
    apply hbound.antisymm
    by_contra! h
    have hz := Cardinal.lt_one_iff.mp h
    exact not_moving_of_constMod hs (fun _ => constMod_of_trdegMod_eq_zero I hz _) hm
  have hx := transcendental_of_nonconstant I _ (nonconstant_mean_of_moving k hk I hs hm ht)
  obtain ⟨ν,hν,hpos⟩ := exists_curve_parameter_zero I hdim (toFF I (xMean k))⁻¹
    (fun ha => hx (IsAlgebraic.inv_iff.mp ha))
  apply noPole k hk I hI hJ hs hm ht hdim ν hν
  rw [ν.map_inv] at hpos
  simpa [hx.ne_zero] using hpos

end QS
