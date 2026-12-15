module

public import QS.Statements.PressureP6Rigidity
public import QS.Statements.QuarticRigidity
public import QS.Statements.ClockCurveExclusion
public import QS.Statements.CubicFirstExclusion
public import QS.Statements.IndependentClockExclusion
import QS.Proofs.CubicFirstExclusionTaylor
import QS.Proofs.QuarticRigidity
import QS.Proofs.ClockCurveExclusion
import QS.Proofs.CubicFirstExclusion
import QS.Proofs.IndependentClockExclusion

/-! Companion 29, X162/disk §4. The two clock tests apply to the same real
Taylor center, as in the interface check of X181. The cubic and quartic
tests then apply on the entire original interval. -/

namespace QS

open Pressure

/-- A linear or quadratic pair active at any center would make the curvature
series both algebraic (28) and transcendental (25) over the arclength clock. -/
private theorem particularThroughTwo (curve : ClockCurveExclusion)
    (indep : IndependentClockExclusion) {d : PressureData} {J : Set ℝ}
    (reg : d.RegularOn J) (compat : d.CompatibleOn J) (h : P6 d J) :
    d.ParticularThrough J 2 := by
  intro j m hj slot s hs
  have rows := h.taylorRowsThrough reg hs
  have p4 : TaylorRowsThrough d s 2 :=
    ⟨rows.1, fun a ha hb => rows.2 a ha (hb.trans (by decide))⟩
  have c43 := (rows.2 4 (by decide) (by decide)).2 3 (by decide) (by decide)
  apply sq_add_sq_eq_zero.mp
  refine le_antisymm (le_of_not_gt ?_) (add_nonneg (sq_nonneg _) (sq_nonneg _))
  intro active
  have alg := indep d J reg compat s hs p4 c43 ⟨j, m, hj, slot, active⟩
  exact curve d J reg compat s hs rows ⟨j, m, hj.trans (by decide), slot, active⟩ alg.2

/-- Rigidity from the four exclusions, allowing free shear when no pair is active. -/
public theorem PressureP6Rigidity.of_companions (quartic : QuarticRigidity)
    (curve : ClockCurveExclusion) (cubic : CubicFirstExclusion)
    (indep : IndependentClockExclusion) : PressureP6Rigidity := by
  intro d J ne conn reg compat h
  have low := particularThroughTwo curve indep reg compat h
  have throughThree := cubic d J ne conn reg compat low h
  exact (quartic d J ne conn reg throughThree h).1

public theorem PressureP6Rigidity.proof : PressureP6Rigidity :=
  PressureP6Rigidity.of_companions QuarticRigidity.proof ClockCurveExclusion.proof
    CubicFirstExclusion.proof IndependentClockExclusion.proof

end QS
