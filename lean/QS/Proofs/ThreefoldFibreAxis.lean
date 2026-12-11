module

public import QS.Lib.ThreefoldFibreFlow
public import QS.Lib.ThreefoldFibreBranches
import QS.Lib.ThreefoldFibreAxisPole
import QS.Lib.ThreefoldFibreAxisExceptionalPole
import QS.Proofs.PlaceInduced
import QS.Lib.ThreefoldFibreSlope
public import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.LinearCombination

/-! From the Newton polygon at a coordinate-axis pole to the two algebraic
differential equations in M148 Prop. 3. All three bands use their own
checked reduction, for both choices of the polar velocity. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

abbrev TimeCurve (I : Ideal ChartRing) [I.IsPrime] := algebraicClosure (TimeField I) (positionField I)

/-- Equation (3.6) and the six second-order certificate conclusions exclude
all the nonexceptional Newton bands. M may contain ramified residues. -/
theorem axis_jet_impossible {F M : Type} [Field F] [CharZero F] [Algebra ℂ F]
    [Field M] [CharZero M] (f : F →+* M) (D : Derivation ℂ F F) (t c u : F)
    (ht : Transcendental ℂ t) (hc : c ≠ 0) (hdim : Algebra.trdeg ℂ F ≤ 1)
    (hDt : D t = t) (hDc : D c = (-u/2)*c) (mirror : Bool) (band : Fin 3) (x : ℕ → M)
    (ha : x 1 = 1) (hμ : polarVelocity mirror x ≠ 0) (h4 : x 4 ≠ 0) (h6 : x 6 ≠ 0) (h8 : x 8 ≠ 0)
    (hs : axisSlope mirror x = f u)
    (h36 : band = 0 → 8*(1-f u)*polarVelocity mirror x*freePosition mirror x = 9+20*f u+16*f (D u))
    (hf : ∀ p ∈ (axisCert mirror band).equations, Cert.eval x p = 0) : False := by
  have h := axis_relation_of_forms mirror band x ha hμ h4 h6 h8 hf
  unfold axisRelation at h
  dsimp only at h
  rw [hs] at h
  by_cases hb : band = 0
  · rw [if_pos hb] at h
    apply cubic_slope_excluded D t c u ht hc hdim hDt hDc
    apply f.injective
    simp only [map_mul,map_add,map_sub,map_pow,map_ofNat]
    linear_combination (1-f u)*h - (32*f u+41)*(h36 hb)
  · rw [if_neg hb,add_zero] at h
    exact quadratic_slope_excluded D t c u ht hc hdim hDt hDc
      (f.injective (by simpa only [map_add,map_mul,map_sub,map_pow,map_ofNat,map_zero] using h))

@[expose] def axisCentre (P : InfinityPlace I) (mirror : Bool) : Prop :=
  if mirror then ConicCentre P 1 0 else ConicCentre P 0 1

@[expose] def exceptionalAxis (I : Ideal ChartRing) [I.IsPrime] (mirror : Bool) : Prop :=
  positionImage I 0*(positionImage I (if mirror then 2 else 1))^2 ∈
    (⊥ : IntermediateField ℂ (FunctionField I))

/-- The two seed rows exclude the polar chart at all nonexceptional slopes.
At slope one the same comparison at a pole of a excludes the exceptional surface. -/
theorem axis_centre_excluded (hv : VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (mirror : Bool) (hP : axisCentre P mirror) : False := by
  obtain ⟨δ,hδ₀,_⟩ := QS.PlaceInduced.proof k I inferInstance hs (FunctionField I)
  have hδ (g : ChartRing) : δ (toFF I g)=toFF I (D k g) := by simpa [toExt] using hδ₀ g
  obtain ⟨M⟩ := axis_model k δ hδ ht mirror (axis_algebraic_coordinate P mirror hP ht hb)
  by_cases hu : M.U=1
  · exact M.exceptional_excluded P hP (left_ne_zero_of_mul hk) hs hδ hr ht hb hu
  · exact M.nonexception_excluded P hP hδ hr ht hu

end
end QS.ThreefoldFibreProof
