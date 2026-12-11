module

public import QS.Proofs.ThreefoldFibreAxis
public import QS.Proofs.ThreefoldFibreBoundary
public import QS.Lib.ThreefoldFibreAffinePole
public import QS.Lib.ThreefoldFibreRegular
public import QS.Lib.ThreefoldFibreAntidiagonalPole
import QS.Lib.ThreefoldFibreLineExclusion
import Mathlib.Algebra.CharP.Algebra

/-! M148 Props. 2, 4–6. The valuation-theoretic and certificate deductions
are made on the actual function and residue fields. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
open Cert Cert.Data
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem all_poles_in_a_chart (hv : VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1) (P : InfinityPlace I) :
    P.InAChart := by
  by_contra hn
  rcases conic_centres hv k hs hr ht hb hdim P hn with h | h | h
  · exact antidiagonal_pole_excluded k hk hs
      (hr (Ideal.subset_span (show chargedRow k 0 ∈ Set.range (chargedRow k) from ⟨0,rfl⟩))) ht hb P h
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

/-- The scalar equation for the sum of the intercepts and the order-zero
velocity trace rule out both isolated directions. -/
theorem affine_direction_excluded (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (ha : Transcendental (FibreConstants I) (planeVelocity I 0)) (U V u₀ v₀ : FibreConstants I)
    (hu : planeVelocity I 1 = (U : FunctionField I)*planeVelocity I 0 + u₀)
    (hv : planeVelocity I 2 = (V : FunctionField I)*planeVelocity I 0 + v₀)
    (hUV : (U = 0 ∧ V = algebraMap (positionField I) (FibreConstants I) (InfinityPlace.slope k I)) ∨
      (U = algebraMap (positionField I) (FibreConstants I) (InfinityPlace.slope k I) ∧ V = 0)) : False := by
  rcases hUV with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · apply isolated_line_excluded k hk hs ht hb ha true u₀ v₀ hu
    simpa only [LineTrace.v₁,ite_true,line_slope] using hv
  · apply isolated_line_excluded k hk hs ht hb ha false u₀ v₀ _ hv
    simpa only [LineTrace.u₁,Bool.false_eq_true,ite_false,line_slope] using hu

end
end QS.ThreefoldFibreProof
