module

public import QS.Lib.ClockHarmonicJets
public import QS.Lib.ClockDiskInputBaseFive
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! Mapping the 66 arclength jets to one chart. At matched speed,
first use the column omitting degree three. At half speed only the
last C₅₂ projection omits degree four, by the exact increment. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed LaurentSeries TaylorField Pressure

noncomputable section

def inputs (r : Bool) : ℕ → Packed
  | 0 => v 1
  | 1 => v 2
  | 2 => nu
  | 3 => par 1
  | 4 => til
  | 5 => p₀ r
  | 6 => (forward r)^[1] (p₀ r)
  | 7 => (forward r)^[2] (p₀ r)
  | 8 => (forward r)^[3] (p₀ r)
  | 9 => (forward r)^[4] (p₀ r)
  | 10 => (forward r)^[5] (p₀ r)
  | 11 => (forward r)^[6] (p₀ r)
  | 12 => y₀ r
  | 13 => (forward r)^[1] (y₀ r)
  | 14 => (forward r)^[2] (y₀ r)
  | 15 => (forward r)^[3] (y₀ r)
  | 16 => (forward r)^[4] (y₀ r)
  | 17 => (forward r)^[5] (y₀ r)
  | 18 => (forward r)^[6] (y₀ r)
  | 19 | 20 | 24 | 41 | 63 | 64 | 31 | 32 | 33 | 34 => empty
  | 21 => if r then dx 26 else empty
  | 22 => if r then dy 26 else empty
  | 23 => if r then empty else dx 28
  | 40 => if r then empty else dy 28
  | 25 => par 7
  | 26 => par 8
  | 27 => par 9
  | 28 => par 10
  | 29 => par 11
  | 30 => par 12
  | 35 => par 3
  | 36 => par 4
  | 37 => par 5
  | 38 => par 6
  | 39 => par 13
  | 42 => (forward r)^[7] (p₀ r)
  | 43 => (forward r)^[7] (y₀ r)
  | 44 => par 14
  | 45 => par 15
  | 46 => par 16
  | 47 => par 17
  | 48 => (forward r)^[8] (p₀ r)
  | 49 => (forward r)^[8] (y₀ r)
  | 50 => (forward r)^[9] (p₀ r)
  | 51 => (forward r)^[9] (y₀ r)
  | 52 => (forward r)^[10] (p₀ r)
  | 53 => (forward r)^[10] (y₀ r)
  | 54 => par 18
  | 55 => par 19
  | 56 => par 20
  | 57 => par 21
  | 58 => par 22
  | 59 => par 23
  | 60 => par 24
  | 61 => if r then dx 30 else empty
  | 62 => if r then dy 30 else empty
  | 65 => par 25
  | _ => empty

def actual (u : Curve) (r : Bool) := if r then u.diskVars10 else omit4 u.diskVars10

structure Setup (u : Curve) (U : ℂ) (r : Bool) : Prop where
  six : u.lvl = 4
  conic : u.Conic (slope r)
  nonzero : U ≠ 0
  wave : u.V = c U * u.z ^ (if r then 2 else 1 : ℕ)
  no11 : ¬u.present 1 1
  no22 : r = false → ¬u.present 2 2
  no33 : ¬u.present 3 3
  no44 : ¬u.present 4 4

variable {u : Curve} {U : ℂ} {r : Bool}

theorem pair_ok {b : ℂ} {i j m : ℕ} (hj : j ≤ 4) (hm : TransportPairs.slot j m)
    (h : u.Conic b) (hn : U ≠ 0) (hv : u.V = c U * u.z ^ m)
    (h₁ : param u U i = re u U j m) (h₂ : param u U (i+1) = im u U j m) :
    Gives (point u U) (dx i) (u.cosMode j m) ∧ Gives (point u U) (dy i) (u.sinMode j m) := by
  obtain ⟨ha,hb⟩ := resolve hj hm h hn hv
  have ht := (var (point u U) 1).square.add (par_ok u U 2).neg
  have hy := (var (point u U) 1).square.mul (var _ 0)
  rw [ha,hb,← h₁,← h₂,sub_eq_add_neg,sub_eq_add_neg]
  exact ⟨((par_ok u U i).mul ht).add ((par_ok u U (i+1)).mul hy),
    ((par_ok u U (i+1)).mul ht).add ((par_ok u U i).mul hy).neg⟩

namespace Setup

variable (h : Setup u U r)
include h

theorem second :
    Gives (point u U) (inputs r 21) (u.cosMode 2 2) ∧
    Gives (point u U) (inputs r 22) (u.sinMode 2 2) := by
  cases r
  · obtain ⟨ha,hb⟩ := inactive (by decide) (by unfold TransportPairs.slot; decide) (h.no22 rfl)
    rw [ha,hb]
    exact ⟨empty_ok _ _,empty_ok _ _⟩
  · exact pair_ok (i := 26) (by decide) (by unfold TransportPairs.slot; decide)
      h.conic h.nonzero h.wave rfl rfl

theorem last :
    Gives (point u U) (inputs r 61) (actual u r 61) ∧
    Gives (point u U) (inputs r 62) (actual u r 62) := by
  cases r
  · exact ⟨empty_ok _ _,empty_ok _ _⟩
  · exact pair_ok (i := 30) (j := 4) (m := 2) le_rfl (by unfold TransportPairs.slot; decide)
      h.conic h.nonzero h.wave rfl rfl

theorem lowP (i : ℕ) (hi : i < 7) :
    Gives (point u U) (inputs r (5+i)) (jetVars u.d u.s (5+i)) := by
  rw [jet_p _ _ _ (by omega),← Tilt.taylor_iter]
  have he : inputs r (5+i) = (forward r)^[i] (p₀ r) := by interval_cases i <;> rfl
  rw [he]
  exact jets_ok h.conic (p_ok h.conic U) _

theorem lowY (i : ℕ) (hi : i < 7) :
    Gives (point u U) (inputs r (12+i)) (jetVars u.d u.s (12+i)) := by
  rw [jet_Y _ _ _ (by omega),← Tilt.taylor_iter]
  have he : inputs r (12+i) = (forward r)^[i] (y₀ r) := by interval_cases i <;> rfl
  rw [he]
  exact jets_ok h.conic (y_ok h.conic U) _

/-- All but the (3,1) pair, still before testing antiperiodicity. -/
theorem slot (i : ℕ) (hi : i < 66) (h23 : i ≠ 23) (h40 : i ≠ 40) :
    Gives (point u U) (inputs r i) (actual u r i) := by
  have ha := inactive (by decide) (by unfold TransportPairs.slot; decide) h.no11
  have hb := inactive (by decide) (by unfold TransportPairs.slot; decide) h.no33
  have hd := inactive (by decide) (by unfold TransportPairs.slot; decide) h.no44
  by_cases hh : i = 61 ∨ i = 62
  · rcases hh with rfl|rfl
    · exact h.last.1
    · exact h.last.2
  by_cases hh' : i = 63 ∨ i = 64
  · cases r
    · rcases hh' with rfl|rfl <;> exact empty_ok _ _
    · rcases hh' with rfl|rfl
      · change Gives _ _ (u.cosMode 4 4)
        rw [hd.1]; exact empty_ok _ _
      · change Gives _ _ (u.sinMode 4 4)
        rw [hd.2]; exact empty_ok _ _
  rw [show actual u r i = u.diskVars10 i by
    cases r
    · unfold actual omit4; simp only [Bool.false_eq_true,↓reduceIte]
      rw [ite_eq_right (by omega)]
    · rfl]
  by_cases hp : 5 ≤ i ∧ i < 12
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hp.1
    have hj : j < 7 := by omega
    have he : u.diskVars10 (5+j) = jetVars u.d u.s (5+j) := by interval_cases j <;> rfl
    rw [he]; exact h.lowP _ hj
  by_cases hy : 12 ≤ i ∧ i < 19
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hy.1
    have hj : j < 7 := by omega
    have he : u.diskVars10 (12+j) = jetVars u.d u.s (12+j) := by interval_cases j <;> rfl
    rw [he]; exact h.lowY _ hj
  have hp' := jets_ok h.conic (p_ok h.conic U)
  have hy' := jets_ok h.conic (y_ok h.conic U)
  by_cases high : i = 42 ∨ i = 43 ∨ i = 48 ∨ i = 49 ∨ i = 50 ∨ i = 51 ∨ i = 52 ∨ i = 53
  · rcases high with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
    · exact hp' 7
    · exact hy' 7
    · exact hp' 8
    · exact hy' 8
    · exact hp' 9
    · exact hy' 9
    · exact hp' 10
    · exact hy' 10
  interval_cases i <;> try contradiction
  · exact var _ 1
  · change Gives _ _ (jetVars u.d u.s 1)
    rw [jet_k_inv u.hr u.hs]; exact var _ 2
  · change Gives _ _ (jetVars u.d u.s 2)
    rw [jet_n]; exact nu_ok _ _
  · change Gives _ _ (jetVars u.d u.s 3)
    rw [jet_n_inv,← map_inv₀]; exact par_ok u U 1
  · exact til_ok _ _
  · change Gives _ _ (u.cosMode 1 1)
    rw [ha.1]; exact empty_ok _ _
  · change Gives _ _ (u.sinMode 1 1)
    rw [ha.2]; exact empty_ok _ _
  · exact h.second.1
  · exact h.second.2
  · change Gives _ _ (u.cosMode 3 3)
    rw [hb.1]; exact empty_ok _ _
  all_goals try exact empty_ok _ _
  all_goals try
    change Gives _ _ (u.sinMode 3 3)
    rw [hb.2]; exact empty_ok _ _
  all_goals
    simp only [diskVars10,diskVars8,diskVars,jetVars,PressureRowModel.vars,inputs,
      taylor_const]
    norm_num only [↓reduceIte]; exact par_ok _ _ _

end Setup

end
end QS.ClockCurve.Curve.Harmonic
