module

import QS.Statements.PressureP5Rigidity
import QS.Statements.PressureP5Rigidity_witness

/-! Check the two witnesses against 29′ with the paper statements as hypotheses. -/

namespace QS

-- The helical data meet all hypotheses on the entire real line.
example (rigid : PressureP5Rigidity) (test : PressureP5Rigidity_witness) :
    ∃ d : PressureData, d.ConstantOn Set.univ ∧ d.τ 0 = 1 := by
  obtain ⟨d, reg, compat, _, h, _, _, _, _, _, _, helix⟩ := test.1
  exact ⟨d, rigid d _ Set.univ_nonempty isPreconnected_univ reg compat h, (helix 0).2.1⟩

-- Delete only Π from the frozen claim.
example (test : PressureP5Rigidity_witness) :
    ¬ (∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J →
      d.RegularOn J → d.CompatibleOn J → Pressure.P5 d J → d.ConstantOn J) := by
  intro rigid
  obtain ⟨d, reg, compat, h, _, _, varies, _⟩ := test.2
  exact varies (rigid d _ Set.univ_nonempty isPreconnected_univ reg compat h)

end QS
