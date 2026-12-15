module

public import QS.Proofs.ClockCurveExclusionLocal
public import QS.Lib.ClockCurveExclusionIndicial
public import QS.Lib.ClockCurveExclusionIdentify
public import QS.Lib.ClockCurveExclusionMinorRoot
import QS.Proofs.PressureRows

/-! Principal parts and final tests for the two surviving ordinary rows.
Every remaining ordinary pole is a pole of k above a unit of the phase. -/

public section

namespace QS.ClockCurve.Curve

variable {u : Curve} {r L : ℂ}

theorem FullAt.expand {v : EndPlace u} (hc : FullAt v r L) :
    ∃ t, Expansion v r L t := by
  have hk := v.k_pole (PressureRows.proof.2 u.d u.J u.hr)
  have hn : ¬u.SmallType := fun h => h.no_full hc.toCoeff
  by_cases ht : u.T ∈ v.reg
  · rcases v.bounded_pole hk ht with ⟨h,_⟩ | ⟨h,_⟩
    · exact (hn (Or.inl h.1)).elim
    · exact (hn (Or.inr (Or.inr h.1))).elim
  rcases v.divergent_pole hk ht with h | ⟨he,hx,hg,he',t,ht',hy⟩
  · exact (hn (Or.inr (Or.inl h.1))).elim
  obtain ⟨s,M,hs,hM⟩ := v.first_lift he hx hg he' ht' hy
  obtain ⟨rfl,rfl⟩ := hc.unique (hs.full hM)
  exact ⟨t,hs⟩

/-- Indicial step in L §2, N and P. It suffices to reach bounded error. -/
theorem FullAt.integral {v : EndPlace u} (hc : FullAt v r L)
    (hi : NoFraction u.g) : IntegralTop v r L := by
  obtain ⟨t,ht⟩ := hc.expand
  have hn : t ≠ 0 := by
    intro hz
    apply hc.ng
    rw [← ht.spin,hz,zero_pow (by decide : 2 ≠ 0)]
  exact ht.principal hn hc.nr hi

theorem FullAt.nonresonant {v : EndPlace u} (hc : FullAt v r L)
    (hg : u.g ≠ -1/4) : IntegralTop v r L := by
  obtain ⟨t,ht⟩ := hc.expand
  have hn : t ≠ 0 := fun hz => hc.ng (by rw [← ht.spin,hz,zero_pow (by decide : 2 ≠ 0)])
  by_contra hi
  obtain ⟨s,h₁,h₂,hq,hm⟩ := ht.obstructed hn hc.nr hi
  exact hg (minor_root h₁ h₂ hq hm).2

/-- L §3, fast ordinary solve and orders 2 through 5 in the log chart. -/
theorem fast_mixed (h : u.Common r L) (ha : ¬ u.present 1 1)
    (hb : u.present 2 2) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k < 0)
    (he : fastEq u.g = 0) (hl : u.LaurentH (-1/2) 1 r L) : False := sorry

/-- L §3, linear ordinary lift, including both signs of the second sine. -/
theorem linear_mixed (h : u.Common r L) (ha : ¬ u.present 1 1)
    (hb : u.present 2 2) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k < 0)
    (he : linearEq u.g = 0) (hl : u.LaurentH (20/583) 0 r L) : False := sorry

/-- N, fast ordinary lift with first phase and the two final quadratics. -/
theorem fast_first (h : u.Common r L) (ha : u.present 1 1)
    (hb : u.present 2 2) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k < 0)
    (he : fastEq u.g = 0) (hl : u.LaurentH (-1/2) 1 r L) : False := sorry

/-- N, linear ordinary lift with first phase, both possible pole counts. -/
theorem linear_first (h : u.Common r L) (ha : u.present 1 1)
    (hb : u.present 2 2) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k < 0)
    (he : linearEq u.g = 0) (hl : u.LaurentH (20/583) 0 r L) : False := sorry

theorem Full.regular (h : u.Full) : u.NoPole := by
  by_cases ha : u.present 1 1 ∨ u.present 2 2
  · have hp := u.ordinary_partner h ha
    intro v hv
    apply le_of_not_gt
    intro hk
    obtain ⟨hB,hC,a,b,ht,_⟩ := hp v hv hk
    obtain ⟨_,_,hc⟩ := h (Classical.choice u.infinity)
    have hb := ht.quadratic hc.toCoeff hB hC
    obtain ⟨r',L',h₀⟩ := h.common ha (fun _ hn => (hn hb).elim)
    have ho := ordinary_H u.finite_bounds hp ht h₀.coeff hB hC
    have he := ht.root h₀.coeff hB hC
    have hi : NoFraction u.g := he.elim (fun e => fast_indicial e.1) (fun e => linear_indicial e.1)
    have hl := laurent_H ho (fun w => ((h₀ w).integral hi).principal (h₀ w) a b)
    rcases he with ⟨h₁,rfl,rfl⟩ | ⟨h₁,rfl,rfl⟩
    · by_cases h₂ : u.present 1 1
      · exact fast_first h₀ h₂ hb v hv hk h₁ hl
      · exact fast_mixed h₀ h₂ hb v hv hk h₁ hl
    · by_cases h₂ : u.present 1 1
      · exact linear_first h₀ h₂ hb v hv hk h₁ hl
      · exact linear_mixed h₀ h₂ hb v hv hk h₁ hl
  exact u.no_second_regular h (fun h' => ha (.inl h')) (fun h' => ha (.inr h'))

end QS.ClockCurve.Curve
