module

public import QS.Proofs.AlgFastBranchTilt
public import QS.Proofs.AlgFastBranchExtra
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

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

/-- The b-resonance from R₂ at vanishing tilt. This is the only
extra slot needed for all the angular and linear matches. -/
theorem solve_pivot (k : u.Star χ) (hx : p.slots.x = 0) : p.pivot :=
  p.star_pressure k (core f) (third_row f) (p.point_moving k hx)

theorem angular_match (g : u.Star χ) (hx : p.slots.x = 0)
    (ha : 16*p.slots.a+p.slots.y^2 = 0) (hv : p.slots.discr = 0) :
    AngularRows u p.P :=
  p.on_graph g (core f) (p.solve_pivot g hx) hx ha hv

theorem line_match (g : u.Star χ) (hx : p.slots.x = 0)
    (ha : 16*p.slots.a+p.slots.y^2 = 0) (hv : p.slots.v = 0)
    (θ : ℂ) (hc : θ = 1 ∨ θ = 0 ∨ θ = -1)
    (hb : 2*p.slots.b + (1+algebraMap ℂ K θ)*p.slots.y = 0) :
    u.x₀ ∈ p.P ∧ u.t₀-1 ∈ p.P ∧ 4*u.a₀+u.y₀ ∈ p.P ∧
    4*(u.b₀-2)-algebraMap ℂ _ θ*u.y₀ ∈ p.P ∧
    8*(u.s₀-(u.a₀-u.b₀)*u.b₀)-algebraMap ℂ _ θ*(4+u.y₀)*u.y₀ ∈ p.P :=
  p.on_line θ g (core f) (p.solve_pivot g hx) hx ha hv hc hb

/-- The differential of twice the W-free part of R on the
section Y=0,t=1. -/
theorem tilt_pressure (hy : p.φ u.y₀ = 0) (ht : p.φ u.t₀ = 1) :
    p.φ (f.δ u.tiltRow) = p.φ (u.thirdRate-u.x₀)*p.φ u.tiltRow := by
  have hc : p.φ u.c₀ = 0 := p.curve.c
  have hl : p.φ u.ℓ = 0 := p.curve.ell
  obtain ⟨D,E,g⟩ := section_rows f p.φ hc hl
  have e := map_remainder f p.φ
  rw [hy,ht] at e g
  have m : 2 * p.φ f.remainder = 12 * p.φ u.tiltRow := by
    rw [e,g.tilt]
    simp only [tiltRow,tiltP,tiltQ,tiltT,tiltA,tiltB,tiltS,spin,mTilt,
      sub_image,neg_image,map_mul,map_add,map_pow,map_ofNat,map_one]
  have h₀ := scaled_pressure f p.φ hc hl (by rw [hy,mul_zero]) (fun z hz => p.curve.stable z hz)
    u.tiltRow 2 12 (by push_cast; exact m)
  exact sub_eq_zero.mp ((mul_eq_zero.mp h₀).resolve_left (pos (K := K) 12 (by decide)))

theorem tilt_rows (hy : p.φ u.y₀ = 0) (ht : p.φ u.t₀ = 1) : p.TiltRows := by
  obtain ⟨d,i,j,k,l,ha,hs⟩ := restrictions f
  have h₁ := congrArg p.φ ha
  have h₂ := congrArg p.φ hs
  have hc : p.φ u.c₀ = 0 := p.curve.c
  have hl : p.φ u.ℓ = 0 := p.curve.ell
  refine ⟨?_,?_,p.tilt_pressure hy ht⟩
  · apply mul_left_cancel₀ (pos (K := K) 4 (by decide))
    push_cast
    simp only [qForm,sub_image,map_add,map_mul,map_pow,map_ofNat,map_one,
      hy,ht,hc,hl] at h₁ ⊢
    linear_combination h₁
  apply mul_left_cancel₀ (pos (K := K) 12 (by decide))
  push_cast
  rw [spin,map_add,f.δ.leibniz,show f.δ 2 = 0 from f.δ.map_natCast 2,
    smul_zero,add_zero,smul_eq_mul,f.db]
  simp only [rate₀,qForm,sForm,sub_image,map_add,map_mul,map_pow,map_ofNat,map_one,
    hy,ht,hc,hl] at h₁ h₂ ⊢
  linear_combination h₂ - (6*p.φ u.b₀+12)*h₁

theorem tilt_match (g : u.Star χ) (hy : p.slots.y = 0)
    (ha : 16*p.slots.a+p.slots.x^2 = 0) (hv : p.slots.v = 0) (hb : p.slots.b = 0) :
    u.TiltCurve p.P := by
  have ht := p.atT g hv
  have hz := p.at_rate p.dy (star_y g) hy
  obtain ⟨h₁,h₂,h₃⟩ := p.tilt_unique g (p.tilt_rows hz ht) ht hb ha
  refine ⟨by rw [p.kernel,sub_image,map_one,ht,sub_self],hz,h₁,h₂,?_⟩
  rw [p.kernel]
  simp only [tiltS,tiltA,spin,sub_image,map_add,map_mul,map_pow,map_ofNat,map_one] at h₁ h₃ ⊢
  linear_combination (4+p.φ u.x₀)^2*h₃ +
    (2*(4+p.φ u.x₀)*(1-p.φ u.a₀)+2*p.φ u.x₀)*h₁

theorem extra_match (g : u.Star χ) (hx : p.slots.x = 0)
    (hy : p.slots.y = 0) (hb : p.slots.b = 0) (ha : p.slots.a = p.slots.v) :
    u.ExtraCurve p.P := by
  have hz := p.point_moving g hx
  obtain ⟨h₁,h₂,h₃⟩ := p.extra_unique g (core f) (third_row f) hz hy hb ha
  refine ⟨hz,p.at_rate p.dy (star_y g) hy,h₁,h₂,?_⟩
  rw [p.kernel]
  simp only [extraB,extraS,spin,sub_image,map_add,map_mul,map_pow,map_ofNat,map_one] at h₂ h₃ ⊢
  linear_combination h₃ - 2*(p.φ u.t₀+1)*h₂

theorem constant_match (g : u.Star χ) (hx : p.slots.x = 0)
    (hy : p.slots.y = 0) (hb : p.slots.b = 0) (hv : p.slots.v = 0) (ha : p.slots.a = 0) :
    ∀ z n, 0 < n → p.coeff n z = 0 :=
  p.constant g (core f) (p.solve_pivot g hx) hx hy hb hv ha

end Path

/-- The x=1 test on H1 in the tilt chart, X153 L. -/
theorem TiltCurve.exclude {P : Ideal u.horizon} (t : u.TiltCurve P)
    (g : Section f.δ P) (hx : ∀ z, u.x₀-algebraMap ℂ _ z ∉ P) : False := sorry

end

end QS.ParticularAlg.Fast.Branch.Signed
