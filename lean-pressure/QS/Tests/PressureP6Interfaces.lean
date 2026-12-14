module

import QS.Statements.PressureP6Rigidity
import QS.Statements.PressureP6Rigidity_witness
import QS.Statements.ClockCurveExclusion
import QS.Statements.ClockCurveExclusion_witness
import QS.Statements.IndependentClockExclusion
import QS.Statements.CubicFirstExclusion
import QS.Statements.QuarticRigidity
import QS.Lib.TaylorFieldLaurent
import Mathlib.Tactic.IntervalCases

/-! Interface checks for 29. All paper theorems and witnesses are supplied explicitly. -/

namespace QS

open Pressure TaylorField Filter Topology

-- Check the full passage from 19's open-set identities at one arbitrary center.
private theorem rowsAt {d : PressureData} {J : Set ℝ} (ho : IsOpen J) (h : P6 d J)
    (s : ℝ) (hs : s ∈ J) : TaylorRowsThrough d s 4 := by
  have zero (f : ℝ → ℝ) (hf : ∀ t ∈ J, f t = 0) : taylorAt f s = 0 := by
    have eq : f =ᶠ[𝓝 s] fun _ => 0 := eventually_of_mem (ho.mem_nhds hs) hf
    change realToLaurent (taylorSeries f s) = 0
    rw [taylorSeries_congr eq, taylorSeries_zero, map_zero]
  refine ⟨zero _ (fun t ht => sub_eq_zero.mpr (h.1.1.1 t ht)), ?_⟩
  intro m lo hi
  change m ≤ 5 at hi
  refine ⟨zero _ ?_, fun i hlo hhi => zero _ ?_⟩
  · intro t ht
    interval_cases m
    · exact (h.1.1.2 t ht).1
    · exact (h.1.1.2 t ht).2.2
    · exact (h.1.2 t ht).2.2
    · exact (h.2 t ht).2.2.2
  · intro t ht
    interval_cases m <;> interval_cases i
    · exact (h.1.1.2 t ht).2.1
    · exact (h.1.2 t ht).1
    · exact (h.1.2 t ht).2.1
    · exact (h.2 t ht).1
    · exact (h.2 t ht).2.1
    · exact (h.2 t ht).2.2.1

-- No algebraic, analytic or particular-branch premise at entry to 29.
example (curve : ClockCurveExclusion) (indep : IndependentClockExclusion)
    (cubic : CubicFirstExclusion) (quartic : QuarticRigidity) : PressureP6Rigidity := by
  intro d J ne conn reg compat h
  have low : d.ParticularThrough J 2 := by
    intro j m hj slot s hs
    have all := rowsAt reg.isOpen h s hs
    have p4 : TaylorRowsThrough d s 2 :=
      ⟨all.1, fun a ha hb => all.2 a ha (hb.trans (by decide))⟩
    have c43 := (all.2 4 (by decide) (by decide)).2 3 (by decide) (by decide)
    apply sq_add_sq_eq_zero.mp
    refine le_antisymm (le_of_not_gt ?_) (add_nonneg (sq_nonneg _) (sq_nonneg _))
    intro active
    have alg := indep d J reg compat s hs p4 c43 ⟨j, m, hj, slot, active⟩
    exact curve d J reg compat s hs all ⟨j, m, hj.trans (by decide), slot, active⟩ alg.2
  have throughThree := cubic d J ne conn reg compat low h
  exact (quartic d J ne conn reg throughThree h).1

-- Spatial closure cannot be read off the finite conclusion.
example (rigid : PressureP6Rigidity) (test : PressureP6Rigidity_witness) :
    ∃ d : PressureData, d.ConstantOn Set.univ ∧ d.τ 0 = 1 := by
  obtain ⟨d, reg, compat, h, _, _, _, _, _, helix⟩ := test.1
  exact ⟨d, rigid d _ Set.univ_nonempty isPreconnected_univ reg compat h, (helix 0).2.1⟩

-- Given the X87 control in gauge, project 25's witness to the P5 part of 29.
example (test : ClockCurveExclusion_witness) (helix : PressureData)
    (hr : helix.RegularOn Set.univ) (hc : helix.CompatibleOn Set.univ)
    (h6 : P6 helix Set.univ)
    (data : helix.profiles.g = 1 ∧ helix.profiles.n = 1 ∧ helix.profiles.I₂ = 2 ∧
      helix.profiles.pp = 1 ∧ helix.profiles.j₂ * helix.profiles.j₄ ≠ 0 ∧
      ∀ l, helix.k l = 1 ∧ helix.τ l = 1 ∧ helix.σ l = 0) : PressureP6Rigidity_witness := by
  obtain ⟨d, reg, compat, _, moving, h, pos, speed, pp, pp2, modes⟩ := test
  exact ⟨⟨helix, hr, hc, h6, data⟩,
    ⟨d, reg, compat, h, moving, pos, speed, pp, pp2, fun l => (modes l).2⟩⟩

end QS
