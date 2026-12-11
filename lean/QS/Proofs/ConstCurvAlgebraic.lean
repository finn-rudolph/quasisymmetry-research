module

public import QS.Statements.ConstCurvAlgebraic
import QS.Proofs.ConstantCurvatureChart
import QS.Lib.ConstantCurvatureFibre
import Mathlib.Tactic.FinCases
import QS.Proofs.TConstCurvOfLeaves
import QS.Proofs.SurfaceFunctionField
import QS.Proofs.SurfaceParameters
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import QS.Lib.AlgebraicDerivative
import QS.Lib.PositionField
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Algebra.CharP.IntermediateField

namespace QS.TStar.FixedCurvature

open scoped IntermediateField

/-- On a fixed-curvature prime the normalized position c/x, once algebraic over
the mean parameter, determines the entire differential function field algebraically. -/
theorem trdeg_of_algebraic_ratio (k : Constants ℂ) (hk : k.dl ≠ 0)
    (I : Ideal ChartRing) [hI : I.IsPrime] (hs : IsDStable k I) (ht : ConstMod I (coord .t))
    (hx : toFF I (xMean k) ≠ 0)
    (hq : IsAlgebraic ℂ⟮(toFF I (xMean k))⁻¹⟯ (toFF I (coord .c) / toFF I (xMean k))) :
    trdegMod I ≤ 1 := by
  let F := FunctionField I
  let π := toFF I
  let x := π (xMean k)
  let h := x⁻¹
  let B := ℂ⟮h⟯
  let K := (algebraicClosure B F).restrictScalars ℂ
  have mem (z : F) : z ∈ K ↔ IsAlgebraic B z := mem_algebraicClosure_iff
  have base (b : B) : (b : F) ∈ K := (algebraicClosure B F).algebraMap_mem b
  have hm : h ∈ K := base ⟨_, IntermediateField.mem_adjoin_simple_self ℂ h⟩
  have xm : x ∈ K := by simpa [h] using K.inv_mem hm
  have tm : π (coord .t) ∈ K := (bot_le : (⊥ : IntermediateField ℂ F) ≤ K)
    ((constMod_iff_toFF_mem_bot ..).mp ht)
  have am := K.sub_mem xm (K.mul_mem (K.algebraMap_mem (k.dl / 2)) tm)
  change π (coord .a + _ * _) - _ ∈ K at am
  rw [map_add,map_mul,toFF_complex,add_sub_cancel_right] at am
  have cm : π (coord .c) ∈ K := by simpa [x, π, hx] using K.mul_mem ((mem _).2 hq) xm
  obtain ⟨δ,hδ,_⟩ := PlaceInduced.proof k I hI hs F
  have hd (f : ChartRing) : δ (π f) = π (D k f) := hδ f
  have dt : δ (π (coord .t)) = 0 := (hd _).trans (toFF_D_eq_zero_of_const hs ht)
  have dx : δ x ∈ K := by
    change δ (π (coord .a + _ * _)) ∈ K
    rw [map_add,map_mul,toFF_complex,map_add,δ.leibniz,dt,δ.map_algebraMap,
      smul_zero,smul_zero,add_zero,add_zero,hd,D_coord_a]
    simp only [map_sub,map_pow,map_mul,map_ofNat,toFF_complex]
    exact K.sub_mem (K.sub_mem (K.algebraMap_mem _) (pow_mem am 2))
      (K.mul_mem (K.mul_mem (K.mul_mem (natCast_mem K 2) (K.algebraMap_mem k.dl)) tm) cm)
  have dh : δ h ∈ K := by
    change δ x⁻¹ ∈ K
    rw [δ.leibniz_inv, smul_eq_mul]
    exact K.mul_mem (K.neg_mem (K.pow_mem hm 2)) dx
  have db (b : B) : δ (b : F) ∈ K := by
    let u : Unit → F := fun _ => h
    have hu : Set.range u = {h} := Set.range_const
    exact derivative_mem_adjoin δ K u (fun _ => hm) (fun _ => dh) ⟨_,hu.symm ▸ b.2⟩
  have htop := differentialField_of_t_a k hk I K (fun f hf => by
    rw [← hd]
    exact derivative_mem_of_algebraic δ K.toSubfield base db hf ((mem _).1 hf)) tm am
  let : Algebra.IsAlgebraic (Algebra.adjoin ℂ ({h} : Set F)) F :=
    ⟨fun z => IntermediateField.isAlgebraic_adjoin_iff.mp ((mem _).1 (htop ▸ IntermediateField.mem_top))⟩
  simpa [trdegMod] using Algebra.IsAlgebraic.trdeg_le_cardinalMk ℂ ({h} : Set F)

end QS.TStar.FixedCurvature

namespace QS
open TStar TStar.FixedCurvature
open scoped IntermediateField

public theorem ConstCurvAlgebraic.proof : ConstCurvAlgebraic := by
  intro k hk I hI hJ hs hm ht
  let π := toFF I
  let X := π (xMean k)
  let c := π (coord .c)
  let d := π (coord .d)
  have hx := transcendental_of_nonconstant I _ (nonconstant_mean_of_moving k hk I hs hm ht)
  have hx' : X ≠ 0 := hx.ne_zero
  have hsum : c+d = X := fixed_curvature_sum k I hs ht
  apply trdeg_of_algebraic_ratio k hk I hs ht hx'
  by_contra hq
  have hi := independent_pair_of_transcendental (c/X) X⁻¹
    (fun ha => hx (IsAlgebraic.inv_iff.mp ha)) hq
  obtain ⟨τ,hτ⟩ := IntermediateField.mem_bot.mp ((constMod_iff_toFF_mem_bot ..).mp ht)
  have hτ' : τ ≠ 0 := fun h => positionImage_ne_zero I 0 (hτ.symm.trans (h ▸ map_zero _))
  let C := algebraMap ℂ (FunctionField I)
  have ha : π (coord .a) = c+d-C (k.dl*τ/2) := by
    have he := hsum
    change c+d = π (coord .a + _ * _) at he
    rw [map_add,map_mul,toFF_complex,← hτ,← map_mul] at he
    rw [show k.dl / 2 * τ = k.dl * τ / 2 by ring] at he
    exact eq_sub_of_add_eq he.symm
  let v := π ∘ Cert.chartSymbols k
  have hz : v = point C k τ c d (π (coord .u)) (π (coord .v)) (π (coord .eta)) := by
    funext i
    fin_cases i <;> first | exact hτ.symm | exact ha | rfl | skip
    · change π (proj (xi 0)) = C τ⁻¹
      rw [toFF_xi,positionImage,show position 0 = .t from rfl,← hτ,map_inv₀]
    · exact toFF_xi I 1
    · exact toFF_xi I 2
  have eqs := chart_equations k I hs ht hJ
  change Equations _ 1 1 v at eqs
  apply dependent_positions k τ hτ' c d _ _ _ (hsum.trans_ne hx') (hz ▸ eqs)
  rwa [hsum]

end QS
