module

public import QS.Proofs.QuarticRigidityFullSummary
public import QS.Proofs.QuarticRigidityFullLast
public import QS.Proofs.QuarticRigidityHalfSummary
public import QS.Proofs.QuarticRigidityHalfLast
import Mathlib.Tactic.LinearCombination

/-! Combining the polynomial eliminations and the quartic transport
tests. The remaining raw pressure identities are all unforced. -/

public section

namespace QS.Quartic

open QS.Cert Raw

variable {J : Set ℝ} {d : PressureData} {a A ω l₀ : ℝ}

theorem conicInput_without (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (hp : d.ParticularThrough J 3) (h5 : Pressure.P5 d J) (hc : d.HasConicOn J a A ω l₀) :
    ConicInput (d.without 4) J a A ω l₀ :=
  ⟨regular_without h, hj, hm, particular_without hp, (lower_P5 d J).mp h5, hc⟩

/-- Unforced expansions Q₂, C₃₂, Q₃, C₄₂, C₄₃, Q₄ of X151 Q. -/
theorem full_lower (h : ConicInput d J 1 A ω l₀) : RawFull.Lower d J A ω := Ellipse.Full.lower h

/-- Unforced expansions C₅₂, C₅₃, C₅₄, Q₅ before any substitutions. -/
theorem full_last (h : ConicInput d J 1 A ω l₀) : RawFull.Last d J A ω := Ellipse.Full.last h

/-- Same six lower rows at half speed. -/
theorem half_lower (h : ConicInput d J 2 A ω l₀) : RawHalf.Lower d J A ω := Ellipse.Half.lower h

/-- Unforced expansion C₅₂ alone at half speed. -/
theorem half_last (h : ConicInput d J 2 A ω l₀) : RawHalf.Last d J A ω := Ellipse.Half.last h

namespace RawFull

noncomputable def rows (r : Last d J A ω) : FullRows d J ω :=
  ⟨expand r.c52 linC52 (by decide), expand r.c53 linC53 (by decide),
    expand r.c54 linC54 (by decide), expand r.q5 linQ5 (by decide)⟩

theorem top (r : Last d J A ω) (hr : Results (base d A ω)) :
    (rows r).c.p.coeff 12 = 0 ∧ (rows r).c.q.coeff 11 = 0 := by
  simp only [rows, p_coeff, q_coeff, extract okC52_12_0, extract okC52_11_1,
    hr.htop0, hr.htop1, mul_zero, and_self]

theorem left_value (v : ℕ → ℝ) :
    eval v left = -eval v (bare pC52 10 0) + v 0 * eval v (bare pC53 10 1) +
      2 * eval v (bare pC54 10 0) + 4 * v 0 * eval v (bare pC54 11 0) := by
  have h := checkSum_sound v _ left_check
  simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, eval_cons,
    eval_nil, mono_zero, mono_unit] at h
  push_cast at h
  linear_combination h

theorem last_tests (r : Last d J A ω) (hu : (rows r).u.p.coeff 8 = 0)
    (hl : (rows r).left A = 0) :
    eval (base d A ω) (bare pQ5 8 0) = 0 ∧ eval (base d A ω) left = 0 := by
  have hn : (den : ℝ)⁻¹ ≠ 0 := inv_ne_zero (by norm_num [den])
  simp only [FullRows.left, rows, p_coeff, q_coeff, extract okQ5_8_0,
    extract okC52_10_0, extract okC53_10_1, extract okC54_10_0, extract okC54_11_0] at hu hl
  refine ⟨(mul_eq_zero.mp hu).resolve_left hn, ?_⟩
  rw [left_value, show base d A ω 0 = A by rfl]
  apply (mul_eq_zero.mp _).resolve_left hn
  linear_combination hl

end RawFull

namespace RawHalf

theorem top (r : Last d J A ω) :
    (expand r.c52 linC52 (by decide)).p.coeff 14 = 0 ∧
    (expand r.c52 linC52 (by decide)).q.coeff 13 = 0 := by
  simp only [p_coeff, q_coeff, high_even, high_odd, eval_nil, mul_zero, and_self]

theorem last_test (r : Last d J A ω)
    (hu : (expand r.c52 linC52 (by decide)).p.coeff 12 = 0) :
    eval (base d A ω) (bare pC52 12 0) = 0 := by
  rw [p_coeff, extract okC52_12_0] at hu
  exact (mul_eq_zero.mp hu).resolve_left (inv_ne_zero (by norm_num [den]))

end RawHalf

theorem exclude_conic (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (hp : d.ParticularThrough J 3) (h5 : Pressure.P5 d J) (hf : Forcing d J)
    (hc : d.HasConicOn J a A ω l₀) : False := by
  have h' := conicInput_without h hj hm hp h5 hc
  rcases hc.1 with rfl | rfl
  · have hr := RawFull.lower_results h' (full_lower h')
    have r := full_last h'
    obtain ⟨hu, hl⟩ := full_tests h hj hm hc hf (RawFull.rows r) (RawFull.top r hr)
    obtain ⟨hu', hl'⟩ := RawFull.last_tests r hu hl
    exact RawFull.finish h' hr hu' hl'
  · have hr := RawHalf.lower_results h' (half_lower h')
    have r := half_last h'
    have hu := half_test h hj hm hc hf (expand r.c52 RawHalf.linC52 (by decide)) (RawHalf.top r)
    exact RawHalf.finish h' hr (RawHalf.last_test r hu)

end QS.Quartic
