module

public import QS.Proofs.QuarticRigidityTests
public import QS.Proofs.QuarticRigidityFullCert
public import QS.Proofs.QuarticRigidityHalfCert

/-! Application of the two polynomial exclusions. All coefficient computations
below concern particular data only. The transport part is in Tests. -/

public section

namespace QS.Quartic

variable {J : Set ℝ} {d : PressureData} {a A ω l₀ : ℝ}

/-- Particular P5 input on either conic, without any condition on the shear. -/
structure ConicInput (d : PressureData) (J : Set ℝ) (a A ω l₀ : ℝ) : Prop where
  regular : d.RegularOn J
  connected : IsPreconnected J
  moves : d.MovesOn J
  particular : d.ParticularThrough J 4
  p5 : Pressure.P5 d J
  conic : d.HasConicOn J a A ω l₀

theorem conicInput_without (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (hp : d.ParticularThrough J 3) (h5 : Pressure.P5 d J) (hc : d.HasConicOn J a A ω l₀) :
    ConicInput (d.without 4) J a A ω l₀ :=
  ⟨regular_without h, hj, hm, particular_without hp, (lower_P5 d J).mp h5, hc⟩

/-- The remaining full-speed P5 coefficients after X151 Q's fifteen pivots.
In order, these are Q₄[-4,0], Q₄[-2,0], C₄₂[0,0], multiplied by
5A/(2ω), 10A/ω, 15A. -/
theorem full_lower (h : ConicInput d J 1 A ω l₀) :
    Full.Q4a A ω d.profiles.I₂ = 0 ∧ Full.Q4b A ω d.profiles.I₂ = 0 ∧
      Full.C42 A ω d.profiles.I₂ = 0 := sorry

/-- X151 Q/R, particular level six at full speed. The last two equalities
give 45A/ω times Q₅[-4,0] and 360Aω times the scaled left combination. -/
theorem full_last (h : ConicInput d J 1 A ω l₀) :
    ∃ r : FullRows d J ω, (r.c.p.coeff 7 = 0 ∧ r.c.q.coeff 6 = 0) ∧
      Full.Q5 A ω d.profiles.I₂ = 45 * A / ω * r.u.p.coeff 3 ∧
      Full.Left A ω d.profiles.I₂ = 360 * A * ω * r.left A := sorry

/-- The remaining half-speed P5 coefficients after X151 Q's fifteen pivots.
In order, these are Q₃[0,0], C₄₂[0,0], Q₄[-2,0], multiplied by
1/ω, 30, 5/(2ω²). -/
theorem half_lower (h : ConicInput d J 2 A ω l₀) :
    Half.Q3 A ω d.profiles.I₂ = 0 ∧ Half.C42 A ω d.profiles.I₂ = 0 ∧
      Half.Q4 A ω d.profiles.I₂ = 0 := sorry

/-- X151 R, particular C₅₂ only. Its [4,0] coefficient is scaled by 3/(2ω³). -/
theorem half_last (h : ConicInput d J 2 A ω l₀) :
    ∃ r : Expansion d J ω (Pressure.C d 5 2), (r.p.coeff 9 = 0 ∧ r.q.coeff 8 = 0) ∧
      Half.C52 A ω d.profiles.I₂ = 3 / (2 * ω ^ 3) * r.p.coeff 7 := sorry

theorem exclude_conic (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (hp : d.ParticularThrough J 3) (h5 : Pressure.P5 d J) (hf : Forcing d J)
    (hc : d.HasConicOn J a A ω l₀) : False := by
  have h' := conicInput_without h hj hm hp h5 hc
  have hA := hc.2.1
  have hw := hc.2.2.1
  rcases hc.1 with rfl | rfl
  · obtain ⟨ha, hb, hc42⟩ := full_lower h'
    obtain ⟨r, ht, hu, hL⟩ := full_last h'
    obtain ⟨hu', hL'⟩ := full_tests h hj hm hc hf r ht
    rw [hu', mul_zero] at hu
    rw [hL', mul_zero] at hL
    exact Full.exclude A ω d.profiles.I₂ hA hw ha hb hc42 hu hL
  · obtain ⟨ha, hb, hc4⟩ := half_lower h'
    obtain ⟨r, ht, hu⟩ := half_last h'
    rw [half_test h hj hm hc hf r ht, mul_zero] at hu
    exact Half.exclude A ω d.profiles.I₂ hA hw ha hb hc4 hu

end QS.Quartic
