module

public import QS.Proofs.ClockCurveExclusionAngular
public import QS.Proofs.ClockCurveExclusionBranch
public import QS.Lib.ClockCurveExclusionRefineRate
public import QS.Lib.ClockCurveExclusionSlowEnd
public import QS.Lib.ClockCurveExclusionMixedRate
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! J with no early pair. Ordinary estimates and the remaining
indicial calculations are separated from compactness and the
finite projections. -/

@[expose] public section

namespace QS.ClockCurve.Curve

open ActiveClock Rational
open scoped ComplexConjugate

noncomputable section

variable {u : Curve} {r L : ℂ}

/-- X151 J. The two leading minors leave only g=−1/4.
Use the half-power test at order 5/2 there. -/
theorem FullAt.unforced_integral {p : EndPlace u} (hc : FullAt p r L)
    (ha : u.NoEarly) (hn : u.g = -1/4) : IntegralTop p r L := sorry

/-- X151 J after J1. Compare order-two coefficients and exclude
fractional orders strictly between two and three. Only the F constant
must be common, the K constant merely real. -/
theorem NoEarly.order_two (ha : u.NoEarly) (he : u.Affine L)
    (hi : ∀ p : EndPlace u, ∃ r, FullAt p r L ∧ IntegralTop p r L) :
    ∃ B, conj B = B ∧ ∀ p : EndPlace u, ∃ r d, RefineAt p r L B d := sorry

theorem Full.filter (h : u.Full) (ha : u.NoEarly) (hk : u.NoPole)
    (ho : u.Clean) (hg : Ordinary u.z u.G) : False := by
  obtain ⟨r,L,hc⟩ := h (Classical.choice u.infinity)
  obtain ⟨h₁,h₂⟩ := hc.toCoeff.absent_real ha
  have hi (p : EndPlace u) : ∃ r, FullAt p r L ∧ IntegralTop p r L := by
    obtain ⟨s,hs⟩ := hc.toCoeff.absent_common ha h p
    refine ⟨s,hs,?_⟩
    by_cases hn : u.g = -1/4
    · exact hs.unforced_integral ha hn
    exact hs.nonresonant hn
  have hd := u.finite_ord ha.1
  have hj := affine h₁ h₂ ho hg (hd.mixed hk ho) hi
  obtain ⟨B,hB,ht⟩ := ha.order_two hj hi
  have hc' : u.CrossLinear := by
    obtain ⟨x,hx,_⟩ := hj.E
    refine ⟨x,(1-L)/2*u.n^2/2,0,?_⟩
    rw [← hx,defectE,scaledF,f]
    simp only [map_div₀,map_mul,map_pow,map_zero,map_ofNat]
    have hn := two_ne
    field_simp <;> ring
  have hs := full_spin h₁ h₂ hB ht
  have hb := (hc.toCoeff.missing_second ha.2.1).1
  obtain ⟨_,_,_,hm,he⟩ := hs.orbit ho (hs.rates ha.1 hb hc' hk ho hd)
  exact he.full_filter hm h₁ h₂ hc.toCoeff (hc.toCoeff.unforced ha)

def slow_v (u : Curve) := (28*u.W-91*u.d₀+620)/252

def slow_a (u : Curve) := -u.n^2/9

/-- X151 J at r=−2/3. The first lift and unique Q,C order-two
solution, followed by the noninteger power exclusion up to three. -/
theorem Slow.estimates (h : u.Slow) (hp : ∀ w : EndPlace u, w.o u.k < 0) :
    196*(u.d.profiles.b 2 0 : ℂ) = -(70*u.W+160*u.d₀-932) ∧
    ∃ B, u.SpinTop (-2/3) u.slow_a u.slow_v B := sorry

theorem Slow.filter (h : u.Slow) (hk : u.NoPole) (ho : u.Clean)
    (hp : ∀ w : EndPlace u, w.o u.k < 0) : False := by
  obtain ⟨hb,B,ht⟩ := h.estimates hp
  have hd := u.finite_ord h.2.1.1
  have hc := ht.crossLinear ho (hd.mixed hk ho) hp
  obtain ⟨m,t,Z,_,he⟩ := ht.orbit ho (ht.rates h.2.1.1 h.1.1 hc hk ho hd)
  have hh : Low.Model u u.slow_a u.slow_v m t Z := ⟨he,by rw [slow_a]; ring⟩
  apply hh.excluded h hb
  rw [slow_v]
  ring

end

end QS.ClockCurve.Curve
