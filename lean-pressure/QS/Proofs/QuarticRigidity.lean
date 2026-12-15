module

public import QS.Statements.QuarticRigidity
public import QS.Statements.ParticularConics
import QS.Proofs.QuarticRigidityMoving
import QS.Proofs.QuarticRigidityConstant
import QS.Proofs.PressureRows
import QS.Proofs.ParticularConics

/-! Companion 23. Use 22 on the original P5 data. The coefficient
calculations on either branch use the data with degree four removed.
The changes in the four remaining equations are exactly those of 19. -/

namespace QS

open Quartic

public theorem QuarticRigidity_of (h22 : ParticularConics)
    (h19 : ∀ d : PressureData, ∀ J, d.RegularOn J → Pressure.HasIncrementsOn d J) :
    QuarticRigidity := by
  intro d J hJ hj h hp h6
  have hf := forcing h6 (h19 d J h)
  have hc : d.ConstantOn J := by
    by_cases hm : d.MovesOn J
    · obtain ⟨_, _, _, _, ho⟩ := h22 d J hj h hm hp h6.1
      exact (exclude_conic h hj hm hp h6.1 hf ho).elim
    obtain ⟨t, ht⟩ := hJ
    have hk : FixedK (d.without 4) J (d.k t) :=
      ⟨regular_without h, particular_without hp, (lower_P5 d J).mp h6.1, hj, ⟨t, ht⟩,
        fun l hl => by
          change d.k l = d.k t
          exact of_not_not fun hn => hm ⟨l, hl, t, ht, hn⟩⟩
    exact hk.rigidity
  exact ⟨hc, absent_of_constant h hp hf hc⟩

public theorem QuarticRigidity.proof : QuarticRigidity :=
  QuarticRigidity_of ParticularConics.proof PressureRows.proof.2

end QS
