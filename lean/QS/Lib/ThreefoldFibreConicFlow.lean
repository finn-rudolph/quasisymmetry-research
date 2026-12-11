module

public import QS.Lib.ThreefoldFibreDescent
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases

/-! On the chart a=0 the time is a first integral. The two quotient
rules for v/u and u/v give the conic differential equations. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

private theorem over_time (P : InfinityPlace I) :
    let L := IsLocalRing.ResidueField P.ring
    let := (P.residueBase.comp (algebraMap ℂ (positionField I))).toAlgebra
    let := P.residueTime.toAlgebra
    ∀ d : Derivation ℂ L L, d (P.residueBase (positionParam I 0)) = 0 →
      ∃ D : Derivation (TimeField I) L L, ∀ y, D y = d y := by
  dsimp only
  let L := IsLocalRing.ResidueField P.ring
  let B := positionField I
  let T := TimeField I
  let f := P.residueBase
  letI : Algebra ℂ L := (f.comp (algebraMap ℂ B)).toAlgebra
  letI : Algebra T L := P.residueTime.toAlgebra
  intro d hd
  have hf (z : B) (hz : z ∈ T) : d (f z) = 0 := by
    induction hz using IntermediateField.adjoin_induction with
    | mem x hx => obtain rfl := Set.mem_singleton_iff.mp hx; exact hd
    | algebraMap z => exact d.map_algebraMap z
    | add x y _ _ hx hy => rw [map_add,map_add,hx,hy,add_zero]
    | mul x y _ _ hx hy => rw [map_mul,Derivation.leibniz,hx,hy,smul_zero,smul_zero,add_zero]
    | inv x _ hx => rw [map_inv₀,Derivation.leibniz_inv,hx,smul_zero]
  have hT (c : T) : d (algebraMap T L c) = 0 := hf c c.property
  refine ⟨{ toFun := d
            map_add' := map_add d
            map_smul' := ?_
            map_one_eq_zero' := d.map_one_eq_zero
            leibniz' := d.leibniz },fun _ => rfl⟩
  intro c a
  change d (algebraMap T L c*a) = algebraMap T L c*d a
  rw [d.leibniz,hT,smul_zero,add_zero,smul_eq_mul]

-- The calculation identifies the chart algebra, its embedded generators, and their residues.
set_option maxHeartbeats 1400000 in
theorem conic_flow (k : Constants ℂ) (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (h : P.ring) (x : Fin 3 → P.ring) (e : P.ring)
    (hh : P.residue h = 0) (hx : ∀ j, (x j : Closure I) = (h : Closure I)*velocity I j)
    (he : (e : Closure I) = (h : Closure I)^2*chartCoord I .eta)
    (ha : P.residue (x 0) = 0) (hunit : ∃ j, x j = 1) : P.HasConicFlow x e := by
  let B := positionField I
  let L := IsLocalRing.ResidueField P.ring
  let H : Closure I := h
  let S := chartAlgebra I H
  letI : Algebra ℂ L := (P.residueBase.comp (algebraMap ℂ B)).toAlgebra
  letI : Algebra (TimeField I) L := P.residueTime.toAlgebra
  let φ := chartResidue P h (chart_eval_integral P h x e hx he)
  obtain ⟨j,hj⟩ := hunit
  obtain ⟨δ,d,hδ,hd⟩ := exists_chart_derivation k hs hdim P h x e hh hx he j hj
  let V := scaledV I H
  let q := chartP I H
  let E := scaledE I H
  let r := scaledD k I H
  have xV (i) : φ (V i) = P.residue (x i) := congrArg P.residue (Subtype.ext (hx i).symm)
  have xE : φ E = P.residue e := congrArg P.residue (Subtype.ext he.symm)
  have xQ (i) : φ (q i) = P.residueBase (positionParam I i) := rfl
  have xH : φ (chartH I H) = 0 := hh
  have top (i) : φ (r i) = φ (chartTop k I H i) := by
    obtain ⟨z,hz⟩ := scaledD_mod k H i
    exact sub_eq_zero.mp (by rw [← map_sub,hz,map_mul,xH,zero_mul])
  have ht' (i) : d (φ (q i)) = φ (r (position i)) := hd _ _ (by
    fin_cases i <;> change H^(0+1)*_ = H*δ (chartCoord I _) <;> rw [hδ,pow_one])
  have h1 (a : Fin 3) (hu : x a = 1) : H*velocity I a = 1 :=
    (hx a).symm.trans (congrArg Subtype.val hu)
  have divide (i a : Fin 3) (hu : x a = 1) :
      d (φ (V i)) = φ (r (![Coord.a,.u,.v] i)) - φ (V i)*φ (r (![Coord.a,.u,.v] a)) := by
    rw [← map_mul,← map_sub]
    apply hd
    change H^(coordVelocityWeight _+1)*_ - (H*velocity I i)*(H^(coordVelocityWeight _+1)*_) =
      H*δ (H*velocity I i)
    have hm := rescaled_h_field δ (h1 a hu)
    change H*δ H = H*(-(H^2*δ (velocity I a))) at hm
    have wi (l : Fin 3) : coordVelocityWeight (![Coord.a,.u,.v] l) = 1 := by fin_cases l <;> rfl
    rw [wi,wi,← hδ,← hδ,Derivation.leibniz,smul_eq_mul,smul_eq_mul]
    change H^2*δ (velocity I i) - H*velocity I i*(H^2*δ (velocity I a)) = H*(H*δ (velocity I i)+velocity I i*δ H)
    linear_combination -(velocity I i)*hm
  let c := P.residueBase ∘ positionParam I
  let u := P.residue (x 1)
  let v := P.residue (x 2)
  let η := P.residue e
  have hq0 : d (c 0) = 0 := by
    rw [← show φ (q 0) = c 0 from xQ 0,ht',top]
    change φ (-2*V 0*q 0) = 0
    rw [map_mul,map_mul,xV,ha,mul_zero,zero_mul]
  obtain ⟨D,hD⟩ := over_time P d hq0
  refine ⟨P.residue_time_dimension ht hb hdim,D,?_,?_,?_,?_⟩
  · simp only [Function.comp_apply]
    rw [hD,← xQ 1,ht',top]
    change φ (q 1*V 1) = _; rw [map_mul,xV,mul_comm]
  · simp only [Function.comp_apply]
    rw [hD,← xQ 2,ht',top]
    change φ (q 2*V 2) = _; rw [map_mul,xV,mul_comm]
  · intro hu
    have hu' : φ (V 1) = 1 := (xV 1).trans ((congrArg P.residue hu).trans (map_one _))
    rw [hD,← xV 2,divide 2 1 hu,top,top]
    dsimp only [chartTop,leadingField,Matrix.cons_val]
    change φ (scaledV I H 1) = 1 at hu'
    change φ (scaledE I H) = _ at xE
    dsimp only [V]
    simp only [map_add,map_sub,map_mul,map_pow,hu',show φ (scaledV I H 0) = 0 from (xV 0).trans ha,xE]
    ring
  · intro hv
    have hv' : φ (V 2) = 1 := (xV 2).trans ((congrArg P.residue hv).trans (map_one _))
    rw [hD,← xV 1,divide 1 2 hv,top,top]
    dsimp only [chartTop,leadingField,Matrix.cons_val]
    change φ (scaledV I H 2) = 1 at hv'
    change φ (scaledE I H) = _ at xE
    dsimp only [V]
    simp only [map_add,map_sub,map_mul,map_pow,hv',show φ (scaledV I H 0) = 0 from (xV 0).trans ha,xE]
    ring

end
end QS.ThreefoldFibreProof
