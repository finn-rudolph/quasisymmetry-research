module

public import QS.Data.ClockHarmonicHalfLow
public import QS.Data.ClockHarmonicHalfEnd
public import QS.Data.ClockHarmonicMatchedLow
public import QS.Data.ClockHarmonicMatchedEnd
public import QS.Lib.ClockHarmonicReduced
import QS.Lib.ClockDiskInputQ4Compare
import QS.Lib.ClockDiskInputSupport

/-! The two Laurent unit certificates from gen/clock_harmonic.py.
Every row used in the elimination comes from one of the checked panels.
The remaining arguments are direct comparisons of the larger panels and
the common fifth-order input. -/

public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed RowLift PressurePlace.Quartic PressurePlace.Quintic

variable {u : Curve} {U : ℂ}

private theorem readable {p : Packed} {a : ℕ} {l : Panel}
    (h : comparePanel p a l = true) : verified p = true :=
  (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1).1

private theorem half_inputs (h : Setup u U false) : Fits u U false := by
  have h31 := pair_ok (i := 28) (j := 3) (m := 1) (by decide)
    (by unfold TransportPairs.slot; decide) h.conic h.nonzero h.wave rfl rfl
  intro i hi
  by_cases hz : i = 23 ∨ i = 40
  · rcases hz with rfl|rfl
    · rw [agrees48 _ _ _ (by decide)]; exact h31.1
    · rw [agrees48 _ _ _ (by decide)]; exact h31.2
  exact h.slot i hi (by omega) (by omega)

/-- At half speed the two phases of (3,1) remain independent.
The omission of degree four from C₅₂ is justified in `Fits.last`. -/
theorem half_end (h : Setup u U false) (hp : 1 < u.meanAt)
    (h5 : checkFive = true)
    (h42 : comparePanel (packed false 48 row42) 120 Half.C42 = true)
    (h43 : comparePanel (packed false 48 row) 360 Half.C43 = true)
    (hq4 : comparePanel (packed false 50 rowQ4) 60 Half.Q4 = true)
    (h52 : comparePanel (packed false 66 row52) 4320 Half.C52 = true) :
    False := by
  have hf := half_inputs h
  have a := compare_ok h.conic hp hf.low.1 Half.checkQ2
  have b := compare_ok h.conic hp hf.low.2.1 Half.checkC32
  have c := compare_ok h.conic hp hf.low.2.2 Half.checkQ3
  have d := compare_ok h.conic hp hf.columns.1 h42
  have e := compare_ok h.conic hp hf.columns.2 h43
  have f := compare_ok h.conic hp (hf.wide checked_q4 checked_support) hq4
  have g := compare_ok h.conic hp (hf.last h.six checked_support h5 h.no44).1 h52
  have hz : Zeros (params u U) Half.initial :=
    (((((a.append b).append c).append d).append e).append f).append g
  exact impossible (guards hp U) hz Half.checkunit

/-- At matched speed `Setup.complete` eliminates (3,1) by antiperiodicity.
The C₅₄ and Q₅ rows use both phases of (2,2) and (4,2). -/
theorem matched_end (h : Setup u U true) (hp : 1 < u.meanAt)
    (h5 : checkFive = true)
    (h42 : comparePanel (packed true 48 row42) 120 Matched.C42 = true)
    (h43 : comparePanel (packed true 48 row) 360 Matched.C43 = true)
    (hq4 : comparePanel (packed true 50 rowQ4) 60 Matched.Q4 = true)
    (h52 : comparePanel (packed true 66 row52) 4320 Matched.C52 = true)
    (h54 : comparePanel (packed true 66 row54) 8640 Matched.C54 = true)
    (hq5 : comparePanel (Fifth.value Fifth.reduced) (Fifth.denom Fifth.reduced) Matched.Q5 = true) :
    False := by
  have hf : Fits u U true := h.complete (readable h43)
  have a := compare_ok h.conic hp hf.low.1 Matched.checkQ2
  have b := compare_ok h.conic hp hf.low.2.1 Matched.checkC32
  have c := compare_ok h.conic hp hf.low.2.2 Matched.checkQ3
  have d := compare_ok h.conic hp hf.columns.1 h42
  have e := compare_ok h.conic hp hf.columns.2 h43
  have f := compare_ok h.conic hp (hf.wide checked_q4 checked_support) hq4
  have g := compare_ok h.conic hp (hf.last h.six checked_support h5 h.no44).1 h52
  have i := compare_ok h.conic hp ((hf.last h.six checked_support h5 h.no44).2 rfl) h54
  have j := compare_ok h.conic hp (Fifth.reduced_gives h.six h.conic hf) hq5
  have hz : Zeros (params u U) Matched.initial :=
    (((((((a.append b).append c).append d).append e).append f).append g).append i).append j
  exact impossible (guards hp U) hz Matched.checkunit

end QS.ClockCurve.Curve.Harmonic
