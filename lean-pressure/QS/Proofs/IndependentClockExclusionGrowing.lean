module

public import QS.Lib.IndependentClockExclusionBoundaryEnd
public import QS.Lib.IndependentClockExclusionMiddle
public import QS.Lib.IndependentClockExclusionLine

/-! Ordinary poles. The first two rows suffice at bounded tilt
up to the last slope. Keep the tests from M,N separate from the
finite linear jet recursions. -/

public section

namespace QS.ClockExclusion.Site

open ActiveClock MomentField Edge

variable {u : Site} {a : ℚ} {j : ℂ}

/-- X165 second §1 and X161 slopes. The N face at 2+5a divided by
the fifth power of P and k². Its scalar part is independent of j. -/
theorem steep_N (h : Boundary u a j true) (hd : u.d₀ = (d₁ a:ℂ))
    (hg : Higher u.o (zone u j-(z₀ a:Ser)) 0) :
    Higher u.o (u.test ((-steepNum a / steepDen a : ℚ):ℂ)
      (-j*a^2*((a:ℂ)-2)*((a:ℂ)+1)*((a:ℂ)+2)/(5*u.N)) 0 0 0) 0 := sorry

/-- X161 slopes, combined M,N after the top M elimination. -/
theorem shallow_NM (h : u.Growing a) (ha : a < 1) :
    shallow₀ (1/a) = 0 ∨ shallow₁ (1/a) = 0 := sorry

/-- X161 slopes, the three linear-tilt roots. Both signs of the
mixed spin are allowed. -/
theorem linear_list (h : u.Growing 1) : ∃ i, u.Line i := sorry

/-- X161 growing, fast case. Q,C,M,N through N₅-8(M₆+AM₅)/5.
The first tilt coefficient is a scalar by the second N equation. -/
theorem fast_jet (h : u.BoundedLine)
    (hi : ∀ s, indicialBounded s = 0 → s = 1 ∨ s = 2 ∨ s = 3 ∨ s = 4) :
    ∃ A, Higher u.o (u.x-c A) 0 ∧ u.FastResult A u.offset u.correction := sorry

/-- X161 growing, linear-tilt table, through order two. -/
theorem linear_jet {i : Bool} (h : u.Line (.bounded i)) (ha : u.present 1 1)
    (hi : (LinearSpin.bounded i).stable) : u.LinearResult i u.offset := sorry

/-- X161 growing, mixed case, weight four of M before any recursion. -/
theorem mixed_jet {S : ℂ} (h : u.Line .large)
    (hs : S^2 = 29/(16*mixed)-4) (he : Higher u.o (u.Y/u.P - c S) 0) :
    ∃ z, Higher u.o (u.test z (9*S/(2*u.N)) 0 0 0) 0 := sorry

/-- X165 second §1. Only Riccati,Q,C and then [z²] of nz⁴M are
needed for this test, including at the mixed slope. -/
theorem second_jet {i : LinearSpin} (h : u.Line i) (ha : ¬u.present 1 1)
    (hi : i.stable) : ∃ z, Higher u.o (u.test z 0 0 0 4) 0 := sorry

theorem Line.impossible {i : LinearSpin} (h : u.Line i) : False := by
  by_cases ha : u.present 1 1
  · cases i with
    | bounded j => exact u.no_linear (linear_jet h ha (LinearSpin.nonresonant _)) ha
    | large =>
      obtain ⟨S,hs,he⟩ := h.large rfl
      obtain ⟨z,hz⟩ := mixed_jet h hs he
      exact u.no_mixed (Line.mixed_ne hs) hz ha
  obtain ⟨z,hz⟩ := second_jet h ha i.nonresonant
  exact u.no_second hz (u.data.pairs.resolve_left ha)

theorem Growing.impossible (h : u.Growing a) : False := by
  rcases lt_trichotomy a 1 with ha|rfl|ha
  · obtain ⟨hh,hh'⟩ := shallow_scalar h.speed.positive
    exact (shallow_NM h ha).elim hh hh'
  · obtain ⟨i,hi⟩ := linear_list h
    exact hi.impossible
  obtain ⟨j,hj,he⟩ := h.speed.component ha h.tilt
  have hb : Boundary u a j true := ⟨h.speed,ha,h.tilt,hj,he⟩
  exact steep_scalar ha (u.separate (steep_N hb hb.profile hb.zone_limit)).1

theorem Ordinary.impossible (h : u.Ordinary a) : False := by
  rcases h.tilt with hx | hx
  · rcases lt_trichotomy a 1 with ha|rfl|ha
    · exact h.no_shallow hx ha
    · have hb : u.BoundedLine := ⟨h,hx,h.cold_spin hx,(h.fast_slope hx).2⟩
      obtain ⟨A,_,he⟩ := fast_jet hb (fun _ hh => rootsBounded hh)
      exact u.no_fast he
    obtain ⟨j,hj,he⟩ := h.component ha (cold h hx)
    exact Boundary.no_cold ⟨h,ha,cold h hx,hj,he⟩
  exact Growing.impossible (u := u) ⟨h,.mk (.of_eq hx.2.1) hx.2.2⟩

end QS.ClockExclusion.Site
