module

public import QS.Proofs.ClockCurveExclusionBranch
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-! The final tests after comparing poles. No extra real points or
choice of origin for the phase are part of these hypotheses. -/

public section

namespace QS.ClockCurve.Curve

open TaylorField
open scoped ComplexConjugate

variable {u : Curve} {r L U : ℂ}

/-- A §§4–5, R=1/2. Include the forced (4,2) and both phases of (3,1). -/
theorem Half.filter (h : u.Half) (hc : u.Conic (1/2)) (hp : 1 < u.meanAt)
    (hn : U ≠ 0) (hv : u.V = c U * u.z ^ 1)
    (hm : U * conj U = (u.meanAt : ℂ)^2 - 1) :
    u.meanAt^2 + 9/4 = 0 := sorry

/-- A §§4–5, R=1. The (2,2) and (4,2) pairs are allowed. -/
theorem Matched.filter (h : u.Matched) (hc : u.Conic 0) (hp : 1 < u.meanAt)
    (hn : U ≠ 0) (hv : u.V = c U * u.z ^ 2)
    (hm : U * conj U = (u.meanAt : ℂ)^2 - 1) :
    u.meanAt^2 + 1 = 0 := sorry

theorem Half.exclude (h : u.Half) (hb : ∀ v : EndPlace u, BoundedAt v (1/2)) : False := by
  have hk := u.small_regular (Or.inl h.1) h.2.1.1
  have hc := u.bounded_conic hb hk u.finite_bounds h.2.1.1
  obtain ⟨_,hn,hv,hm⟩ := hc.wave (m := 1) (by norm_num)
  nlinarith [h.filter hc hc.positive hn hv hm]

theorem Matched.exclude (h : u.Matched) (hb : ∀ v : EndPlace u, BoundedAt v 0) : False := by
  have hk := u.small_regular (Or.inr (Or.inr h.1)) h.2.1
  have hc := u.bounded_conic hb hk u.finite_bounds h.2.1
  obtain ⟨_,hn,hv,hm⟩ := hc.wave (m := 2) (by norm_num)
  nlinarith [h.filter hc hc.positive hn hv hm]

/-- J §3, X151 J with fixed spin g=−1. -/
theorem Slow.filter (h : u.Slow) (hk : u.NoPole) (ho : u.Clean)
    (hg : Ordinary u.z u.G) : False := sorry

/-- J §3, X151 J with ratio one. The (3,1) contribution is below
the tested orders even when active. -/
theorem Full.filter (h : u.Full) (ha : u.NoEarly) (hk : u.NoPole)
    (ho : u.Clean) (hg : Ordinary u.z u.G) : False := sorry

/-- O nonreal calculation, from Q,C. -/
theorem Chart.nonreal_filter (h : u.Chart r L) (hg : conj u.g ≠ u.g) : False := sorry

/-- O real calculation, from Q,C,M. The formula for the first sine
also specializes to zero, covering K. -/
theorem Chart.real_filter (h : u.Chart r L) (hb : u.B = 0) (hc : u.C₂₁ = 0) :
    False := sorry

theorem Full.exclude (h : u.Full) : False := by
  by_cases ha : u.present 1 1 ∨ u.present 2 2
  · obtain ⟨r',L',hc⟩ := h.shared ha
    have ht := hc.chart hc.clean
    by_cases hg : conj u.g = u.g
    · exact ht.real_filter (u.real_g.mp hg) (hc.coeff.real_C hg)
    exact ht.nonreal_filter hg
  obtain ⟨_,_,hc⟩ := h (Classical.choice u.infinity)
  have h₁ : ¬ u.present 1 1 := fun hh => ha (.inl hh)
  have h₂ : ¬ u.present 2 2 := fun hh => ha (.inr hh)
  have ho := h.regular.clean u.finite_bounds fun _ _ he => (h₁ he.1).elim
  exact h.filter ⟨h₁,h₂,mt hc.toCoeff.paired.mpr h₂⟩ h.regular ho
    (h.regular.G_ord u.finite_bounds)

theorem exclude (u : Curve) (hi : Pressure.HasIncrementsOn u.d u.J) : False := by
  rcases u.classification (fun v => v.local_type hi) with ⟨h,hb⟩ | ⟨h,hb⟩ | h | h
  · exact h.exclude hb
  · exact h.exclude hb
  · have hk := u.small_regular (Or.inr (Or.inl h.1)) h.2.1.1
    have ho := hk.clean u.finite_bounds fun _ _ he => (h.2.1.1 he.1).elim
    exact h.filter hk ho (hk.G_ord u.finite_bounds)
  · exact h.exclude

end QS.ClockCurve.Curve
