module

import QS.Statements.IndependentClockDimension
import QS.Statements.IndependentClockExclusion
import QS.Statements.ActiveClockField
import QS.Statements.ClockCurveExclusion
import QS.Statements.CubicFirstExclusion
import QS.Statements.QuarticRigidity
import QS.Lib.TaylorFieldClock
import Mathlib.Algebra.Order.Group.Abs
import Mathlib.Algebra.Order.Ring.Basic

/-! Checks for the independent branch of 29. All paper statements are premises. -/

namespace QS

open Pressure

-- Same Taylor embedding and phase as the clock library at frequency |n|.
example (d : PressureData) (s : ℝ) :
    d.pairClockAt s = TaylorField.taylorLaurent
      (fun l : ℝ => Complex.exp (Complex.I * |d.profiles.n| * l)) s := rfl

-- At negative n the signed imaginary unit is −i, and conjugation still inverts ξ.
example (d : PressureData) (s : ℝ) (hn : d.profiles.n < 0) :
    LaurentSeries.derivative ℂ (d.pairClockAt s) =
      HahnSeries.C (-Complex.I * d.profiles.n) * d.pairClockAt s ∧
    TaylorField.laurentConj (d.pairClockAt s) = (d.pairClockAt s)⁻¹ := by
  refine ⟨?_, TaylorField.laurentConj_clock |d.profiles.n|⟩
  have hd := TaylorField.derivative_taylorLaurent_clock (s₀ := s) |d.profiles.n|
  change LaurentSeries.derivative ℂ (d.pairClockAt s) =
    HahnSeries.C (Complex.I * |d.profiles.n|) * d.pairClockAt s at hd
  rwa [abs_of_neg hn, Complex.ofReal_neg, mul_neg, ← neg_mul] at hd

-- Both finite fields for the proof of 28 come from 27 with just the P4 rows.
example (h27 : IndependentClockDimension) (d : PressureData) (J : Set ℝ)
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (s : ℝ) (hs : s ∈ J)
    (h4 : TaylorRowsThrough d s 2) (act : d.ActiveThroughAt s 2)
    (hu : Transcendental (d.clockField s) (taylorAt d.k s)) :
    let E := d.pairStateField s
    let B := IntermediateField.adjoin ℂ {taylorAt d.k s, d.pairClockAt s}
    let T := IntermediateField.adjoin ℂ {taylorAt d.k s, d.pairClockAt s, taylorAt d.x s}
    (∃ h : B ≤ E, FiniteDimensional B (IntermediateField.extendScalars h)) ∨
    (Transcendental B (taylorAt d.x s) ∧
      ∃ h : T ≤ E, FiniteDimensional T (IntermediateField.extendScalars h)) := by
  obtain ⟨_, cmp, cases⟩ := h27 d J hr hc s hs h4 act
  rcases (cases (cmp.mp hu)).2 with two | three
  · exact Or.inl two.2
  · exact Or.inr three.2

-- The exact four-row application, with no assumption about the higher rows.
example (h28 : IndependentClockExclusion) (d : PressureData) (J : Set ℝ)
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (s : ℝ) (hs : s ∈ J)
    (h4 : TaylorRowsThrough d s 2) (h43 : taylorAt (C d 4 3) s = 0)
    (hξ : Transcendental (d.pairClockField s) (taylorAt d.k s)) :
    ¬ d.ActiveThroughAt s 2 :=
  fun act => hξ (h28 d J hr hc s hs h4 h43 act).1

-- Corollary of [f7336e11] via the P4 clause of 24.
example (h24 : ActiveClockField) (h28 : IndependentClockExclusion)
    (d : PressureData) (J : Set ℝ) (hr : d.RegularOn J) (hc : d.CompatibleOn J)
    (s : ℝ) (hs : s ∈ J) (h4 : TaylorRowsThrough d s 2)
    (h43 : taylorAt (C d 4 3) s = 0) (act : d.ActiveThroughAt s 2) :
    d.FiniteClockStateAt s 2 :=
  (h24 d J hr hc s hs 2 (by decide) (by decide) h4 act).2.2.2.2.2.2
    (h28 d J hr hc s hs h4 h43 act).2

-- ClockInterfaces.atP6 checks the open-set to Taylor step used here.
-- The identical center and identical data serve 25 and 28, then 26 and 23.
example (h25 : ClockCurveExclusion) (h28 : IndependentClockExclusion)
    (h26 : CubicFirstExclusion) (h23 : QuarticRigidity)
    (d : PressureData) (J : Set ℝ) (hne : J.Nonempty) (hi : IsPreconnected J)
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (h6 : P6 d J)
    (atP6 : ∀ s ∈ J, TaylorRowsThrough d s 4) : d.ConstantOn J := by
  have hp : d.ParticularThrough J 2 := by
    intro j m hj hm s hs
    have ht := atP6 s hs
    have h4 : TaylorRowsThrough d s 2 :=
      ⟨ht.1, fun a ha hb => ht.2 a ha (hb.trans (by decide))⟩
    have h43 := (ht.2 4 (by decide) (by decide)).2 3 (by decide) (by decide)
    have absent : ¬ d.modes.ActiveAt s j m := fun ha =>
      h25 d J hr hc s hs ht ⟨j, m, hj.trans (by decide), hm, ha⟩
        (h28 d J hr hc s hs h4 h43 ⟨j, m, hj, hm, ha⟩).2
    constructor
    · by_contra ha
      exact absent (add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero ha) (sq_nonneg _))
    · by_contra hb
      exact absent (add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero hb))
  exact (h23 d J hne hi hr (h26 d J hne hi hr hc hp h6) h6).1

end QS
