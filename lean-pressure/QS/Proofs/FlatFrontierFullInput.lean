module

public import QS.Proofs.FlatFrontierFull

/-! R. Full constraints with the slow column retained, up to row five.
The strong estimate on sources is needed only for the forcing. -/

public section

namespace QS.FrontierOrbit

open Set FlatCollar FrontierStrip FrontierSeq

theorem exists_full (_hC : FlatFrontierEstimates) {d : FlatCollar} (_hv : d.Valid)
    (_hj : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) {ε : ℝ} {G : E3 → E3}
    (_hG : d.IsLevelMap ε G) (_hσ : Gain d (d.sigmaMode G)) (_hh : Gain d (d.sourceMode G)) :
    ∃ W s M, Smooth W ε d.L ∧ Block d ε s W.top W.H M ∧ Forcing W d G := sorry

end QS.FrontierOrbit
