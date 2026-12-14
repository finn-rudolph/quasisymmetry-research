module

public import QS.Defs.IndependentClock
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

@[expose] public section

namespace QS

open Pressure

/-- [c85d154f], X165 norm §§1–3 and REVIEW_1 §1.
At a real P4 center with early transport the clocks give the same
independence test. Under independence the full differential field is
finite over two or three independent coordinates, with x third. -/
def IndependentClockDimension : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, TaylorRowsThrough d s 2 → d.ActiveThroughAt s 2 →
      let k := taylorAt d.k s
      let ξ := d.pairClockAt s
      let x := taylorAt d.x s
      let E := d.pairStateField s
      let r := Algebra.trdeg ℂ E
      let B := IntermediateField.adjoin ℂ {k, ξ}
      let T := IntermediateField.adjoin ℂ {k, ξ, x}
      (∃ (p : ℤ) (h : ℕ), IsReducedSpeed (d.profiles.g * d.profiles.n) p h ∧
        (h = 1 ∨ h = 2) ∧ ξ ^ h = d.clockAt s ^ p.natAbs) ∧
      (Transcendental (d.clockField s) k ↔ Transcendental (d.pairClockField s) k) ∧
      (Transcendental (d.pairClockField s) k →
        (taylorAt d.Gc s = 0 → r = 2) ∧
        ((r = 2 ∧ ∃ h : B ≤ E, FiniteDimensional B (IntermediateField.extendScalars h)) ∨
         (r = 3 ∧ Transcendental B x ∧
           ∃ h : T ≤ E, FiniteDimensional T (IntermediateField.extendScalars h))))

end QS
