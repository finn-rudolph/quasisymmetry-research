module

public import QS.Proofs.ZeroJoinHighFirst

/-! Finite jets of the four tests in the differential reduction. -/

public section

namespace QS.Meridian.High.Join

variable {b : Join} {x : E3}


theorem obs_visible (hx : x ∈ b.S) :
    Visible b.f x ((terms b.f).obs (along b.f.T)) := sorry

theorem tests (hx : x ∈ b.S) : Tests b.f x :=
  ⟨J_visible hx,delta_visible hx,quad_visible hx,obs_visible hx⟩

end QS.Meridian.High.Join
