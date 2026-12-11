module

public import QS.Proofs.ThreefoldFibreAxis
public import QS.Proofs.ThreefoldFibreBoundary
public import QS.Lib.ThreefoldFibreAffinePole
public import QS.Lib.ThreefoldFibreRegular
public import QS.Lib.ThreefoldFibreAntidiagonal
import Mathlib.Algebra.CharP.Algebra

/-! M148 Props. 2, 4–6. The valuation-theoretic and certificate deductions
are made on the actual function and residue fields. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
open Cert Cert.Data
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

/-- M148 Lemma 2 and M160 §3. On the antidiagonal, m is quadratic and s
is affine in a. At their leading coefficients E₃ gives the combination
of T₃ and T₅ with denominators cleared. -/
theorem antidiagonal_weighted_input (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (P : InfinityPlace I) (hP : ConicCentre P 1 (-1)) :
    ∃ x : ℕ → positionField I, x 1 ≠ 0 ∧ x 4 = positionParam I 0 ∧
      x 6 = positionParam I 1 ∧ x 8 = positionParam I 2 ∧
      (x 4)^2 * eval x M152StaticM148Prop2WeightsT5.cert.form.num =
        eval x M152StaticM148Prop2WeightsT3.cert.form.num := sorry

theorem all_poles_in_a_chart (hv : VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1) (P : InfinityPlace I) :
    P.InAChart := by
  by_contra hn
  rcases conic_centres hv k hs hr ht hb hdim P hn with h | h | h
  · obtain ⟨x,hm,h4,h6,h8,H⟩ := antidiagonal_weighted_input k hk hs hr ht hb P h
    letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
    have hp (j) : positionParam I j ≠ 0 := fun he => positionImage_ne_zero I j (congrArg Subtype.val he)
    have hz := antidiagonal_sum_zero x hm (h4 ▸ hp 0) (h6 ▸ hp 1) (h8 ▸ hp 2) H
    exact antidiagonal_sum_ne_zero P h (by simpa only [h6,h8] using hz)
  · exact axis_centre_excluded hv k hk hs hr ht hb hdim P false h
  · exact axis_centre_excluded hv k hk hs hr ht hb hdim P true h

/-- M148 Prop. 4, intersection with the position tangent plane. In the
proportional case the antidiagonal tangency gives a polynomial for u-v,
whose degree is at most one since all poles are on the a-chart. -/
theorem affine_velocities_of_algebraic_sum (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (hA : ∀ P : InfinityPlace I, P.InAChart)
    (ha : Transcendental (FibreConstants I) (planeVelocity I 0))
    (hsum : IsAlgebraic (positionField I) (planeVelocity I 1 + planeVelocity I 2 -
      (InfinityPlace.slope k I : FunctionField I)*planeVelocity I 0)) :
    ∃ U V u₀ v₀ : FibreConstants I,
      planeVelocity I 1 = (U : FunctionField I)*planeVelocity I 0 + u₀ ∧
      planeVelocity I 2 = (V : FunctionField I)*planeVelocity I 0 + v₀ :=
  affine_velocities k hk hs ht hb hA ha hsum

/-- M148 §§5–6. The two affine directions give the linear differential
system (5.1). Its exponents at t-infinity bound the intercepts and then
the order-zero part of the field contradicts tangency to the position surface. -/
theorem affine_direction_excluded (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (ha : Transcendental (FibreConstants I) (planeVelocity I 0)) (U V u₀ v₀ : FibreConstants I)
    (hu : planeVelocity I 1 = (U : FunctionField I)*planeVelocity I 0 + u₀)
    (hv : planeVelocity I 2 = (V : FunctionField I)*planeVelocity I 0 + v₀)
    (hUV : (U = 0 ∧ V = algebraMap (positionField I) (FibreConstants I) (InfinityPlace.slope k I)) ∨
      (U = algebraMap (positionField I) (FibreConstants I) (InfinityPlace.slope k I) ∧ V = 0)) : False := sorry

end
end QS.ThreefoldFibreProof
