module

public import QS.Proofs.ZeroJoinHighSecond

/-! Finite jets of the four tests in the differential reduction. -/

public section

namespace QS.Meridian.High.Join

theorem tests {b : Join} {x : E3} (hx : x ∈ b.S) : Tests b.f x :=
  ⟨J_visible hx,delta_visible hx,quad_visible hx,obs_visible hx⟩

end QS.Meridian.High.Join
