module

public import FifthFromSources
public import FifthSrc1Finish
public import FifthSrc2Finish

/-! Local verification against the X325 statement. All table equalities
are discharged internally, without adding hypotheses to the public theorem. -/

@[expose] public section

namespace QS.Fifth

open Pressure Quartic Arithmetic SourceJet

noncomputable section

theorem scalar_inputs : SourceCheck := by
  intro d J hne hj hr hco _ a A ω l₀ U V hc hw
  obtain ⟨p,q,t,s,h₁,h₂⟩ := info hne hj hr hco hc hw
  exact ⟨extra d.profiles p q t s, rfl, fun ha => Speed1.readSources (h₁ ha),
    fun ha => Speed2.readSources (h₂ ha)⟩

theorem conic_fifth_slots : ConicFifthSlots := of_sources scalar_inputs

end

end QS.Fifth

#print axioms QS.Fifth.scalar_inputs
#print axioms QS.Fifth.conic_fifth_slots
