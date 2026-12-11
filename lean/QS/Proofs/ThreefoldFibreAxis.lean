module

public import QS.Lib.ThreefoldFibreFlow
public import QS.Lib.ThreefoldFibreBranches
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

/-- The chart substitution (3.1–3.5), its Newton polygon, and comparison
of the next row coefficients. The exceptional branch is tc² or td² constant. -/
theorem axis_weighted_input (k : Constants ℂ) (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (mirror : Bool) (hP : axisCentre P mirror) :
    exceptionalAxis I mirror ∨
    let F := TimeCurve I
    let f := P.residueBase.comp F.val.toRingHom
    ∃ (D : Derivation ℂ F F) (t c u : F),
      Transcendental ℂ t ∧ c ≠ 0 ∧ Algebra.trdeg ℂ F ≤ 1 ∧ D t = t ∧ D c = (-u/2)*c ∧
      ∃ (band : Fin 3) (x : ℕ → IsLocalRing.ResidueField P.ring),
        x 1 = 1 ∧ polarVelocity mirror x ≠ 0 ∧ x 4 ≠ 0 ∧ x 6 ≠ 0 ∧ x 8 ≠ 0 ∧
        axisSlope mirror x = f u ∧
        (band = 0 → 8*(1-f u)*polarVelocity mirror x*freePosition mirror x = 9+20*f u+16*f (D u)) ∧
        ∀ p ∈ (axisCert mirror band).equations, Cert.eval x p = 0 := sorry

/-- M148 Prop. 3, exceptional exponent λ = -1/2. The plane relation forces
a regular at all poles. Differentiating Da in the free position contradicts
the nonconstancy of time, in the two charts separately. -/
theorem exceptional_axis_excluded (hv : VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (mirror : Bool) (hP : axisCentre P mirror) (he : exceptionalAxis I mirror) :
    False := sorry

theorem axis_centre_excluded (hv : VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (mirror : Bool) (hP : axisCentre P mirror) : False := by
  letI : Algebra (positionField I) (IsLocalRing.ResidueField P.ring) := P.residueBase.toAlgebra
  letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
  letI : CharZero (IsLocalRing.ResidueField P.ring) := Algebra.charZero_of_charZero (positionField I) _
  letI : CharZero (TimeCurve I) := Algebra.charZero_of_charZero ℂ _
  rcases axis_weighted_input k hs hr ht hb hdim P mirror hP with h | h
  · exact exceptional_axis_excluded hv k hk hs hr ht hb hdim P mirror hP h
  obtain ⟨D,t,c,u,h1,h2,h3,h4,h5,band,x,ha,hμ,ht',hc,hd,hs',h36,hf⟩ := h
  exact axis_jet_impossible (P.residueBase.comp (TimeCurve I).val.toRingHom) D t c u h1 h2 h3 h4 h5
    mirror band x ha hμ ht' hc hd hs' h36 hf

end
end QS.ThreefoldFibreProof
