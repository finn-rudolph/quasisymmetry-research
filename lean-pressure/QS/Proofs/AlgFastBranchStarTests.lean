module

public import QS.Proofs.AlgFastBranchSectors

/-! The outstanding series and rank calculations at the first site.
The free slots use powers 2 and 4 of the rate-one parameter.
The relation for W is recovered from the third row, so W is
unnecessary among the generators of the section. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

open Pressure

noncomputable section

variable {w : Polar}

structure TiltCurve (u : Signed w) (P : Ideal u.horizon) : Prop where
  t : u.t₀-1 ∈ P
  y : u.y₀ ∈ P
  a : (4+u.x₀)*u.a₀+u.x₀ ∈ P
  b : u.b₀-(2+u.a₀) ∈ P
  s : (4+u.x₀)^2*(u.s₀+2*u.b₀)+4*u.x₀*(u.x₀+2) ∈ P

structure ExtraCurve (u : Signed w) (P : Ideal u.horizon) : Prop where
  x : u.x₀ ∈ P
  y : u.y₀ ∈ P
  a : (u.t₀+1)*u.a₀-2*(u.t₀-1) ∈ P
  b : (u.t₀+1)*u.b₀-4 ∈ P
  s : (u.t₀+1)^2*u.s₀+8*(3*u.t₀-1) ∈ P

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
  {u : Signed (polar h)} {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular}
  {K : Type} [Field K] [Algebra ℂ K]

namespace Path

variable (p : Path f χ (residual d s) K)

/-- X158 mixed systems through order eleven, including the condition
on W from the squared pressure relation. -/
theorem mixed_products (g : u.Star χ) : p.slots.Products := sorry

/-- The smaller homogeneous systems with X or Y zero. -/
theorem axis_products (g : u.Star χ) : p.slots.Axes := sorry

/-- Uniqueness with the resonant slots x,Y,s,t,a prescribed. The
other free slots b and W are solved by R₂ and R₆ respectively. -/
theorem angular_match (g : u.Star χ) (hx : p.slots.x = 0)
    (ha : 16*p.slots.a+p.slots.y^2 = 0) (hv : p.slots.discr = 0) :
    AngularRows u p.P := sorry

theorem line_match (g : u.Star χ) (hx : p.slots.x = 0)
    (ha : 16*p.slots.a+p.slots.y^2 = 0) (hv : p.slots.v = 0)
    (θ : ℂ) (hc : θ = 1 ∨ θ = 0 ∨ θ = -1)
    (hb : 2*p.slots.b + (1+algebraMap ℂ K θ)*p.slots.y = 0) :
    u.x₀ ∈ p.P ∧ u.t₀-1 ∈ p.P ∧ 4*u.a₀+u.y₀ ∈ p.P ∧
    4*(u.b₀-2)-algebraMap ℂ _ θ*u.y₀ ∈ p.P ∧
    8*(u.s₀-(u.a₀-u.b₀)*u.b₀)-algebraMap ℂ _ θ*(4+u.y₀)*u.y₀ ∈ p.P := sorry

theorem tilt_match (g : u.Star χ) (hy : p.slots.y = 0)
    (ha : 16*p.slots.a+p.slots.x^2 = 0) (hv : p.slots.v = 0) (hb : p.slots.b = 0) :
    u.TiltCurve p.P := sorry

theorem extra_match (g : u.Star χ) (hx : p.slots.x = 0)
    (hy : p.slots.y = 0) (hb : p.slots.b = 0) (ha : p.slots.a = p.slots.v) :
    u.ExtraCurve p.P := sorry

theorem constant_match (g : u.Star χ) (hx : p.slots.x = 0)
    (hy : p.slots.y = 0) (hb : p.slots.b = 0) (hv : p.slots.v = 0) (ha : p.slots.a = 0) :
    ∀ z n, 0 < n → p.coeff n z = 0 := sorry

end Path

/-- The x=1 test on H1 in the tilt chart, X153 L. -/
theorem TiltCurve.exclude {P : Ideal u.horizon} (t : u.TiltCurve P)
    (g : Section f.δ P) (hx : ∀ z, u.x₀-algebraMap ℂ _ z ∉ P) : False := sorry

/-- The rank-six test at t=2 in X153 P_extra. -/
theorem ExtraCurve.exclude {P : Ideal u.horizon} (t : u.ExtraCurve P)
    (g : Section f.δ P) (ht : ∀ z, u.t₀-algebraMap ℂ _ z ∉ P) : False := sorry

end

end QS.ParticularAlg.Fast.Branch.Signed
