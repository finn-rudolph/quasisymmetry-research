module

public import QS.Proofs.QuarticRigidityTop
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! How the unforced tests of X151 Q and R survive transport. For the half-speed
case C₅₂ alone suffices, leaving the entire second harmonic free. -/

@[expose] public section

namespace QS.Quartic

open Polynomial

noncomputable section

variable {J : Set ℝ} {d : PressureData} {A ω l₀ : ℝ}

structure FullRows (d : PressureData) (J : Set ℝ) (ω : ℝ) where
  c : Expansion d J ω (Pressure.C d 5 2)
  s : Expansion d J ω (Pressure.C d 5 3)
  t : Expansion d J ω (Pressure.C d 5 4)
  u : Expansion d J ω (Pressure.Q d 5)

/-- Four times A times X151 Q's unscaled left combination.
The coefficient of η has -ω absorbed into it. -/
def FullRows.left (r : FullRows d J ω) (A : ℝ) : ℝ :=
  -r.c.p.coeff 10 + A * r.s.q.coeff 10 + 2 * r.t.p.coeff 10 + 4 * A * r.t.p.coeff 11

private def pull {F : ℝ → ℝ} (t : Expansion (d.without 4) J ω F) : Expansion d J ω F :=
  ⟨t.p, t.q, t.holds⟩

private theorem full_pd (hc : d.HasConicOn J 1 A ω l₀) {l : ℝ} (hl : l ∈ J) :
    d.pD l = 0 := by
  obtain ⟨_, _, hw, hn, h⟩ := hc
  rw [PressureData.pD, PressureData.x, (h l hl).2.1, hn, one_mul, neg_mul,
    mul_div_cancel₀ _ hw, add_neg_cancel]

private theorem full_residual (hc : d.HasConicOn J 1 A ω l₀) (ho : Orbit d J A ω)
    (hi : (d.kSq '' J).Infinite) (hf : Forcing d J) (h4 : d.modes.AbsentOn J 4 4)
    (r : FullRows (d.without 4) J ω) {p q : ℝ}
    (hph : Phases J (ξ d A) (η d ω) (d.modes.a 4 2) (d.modes.b 4 2) p q) :
    r.u.p.coeff 8 = 0 ∧ r.left A = 0 := by
  have hC := (c52_zero hf h4 ho hi (pull r.c)).1
  have hs := (pull r.s).compare ho hi
    (C (2 * p / 3) * X - C (2 * p * A / 3)) (C (-2 * q / 3)) (by
      intro l hl
      rw [hf.c53 l hl, (h4 l hl).1, (hph l hl).1]
      simp only [eval_sub, eval_mul, eval_C, eval_X, ξ]
      ring)
  have ht := (pull r.t).compare ho hi (C (q / 3) * X - C (A * q / 3)) (C (p / 3)) (by
    intro l hl
    rw [hf.c54 l hl, (h4 l hl).2, (hph l hl).2]
    simp only [eval_sub, eval_mul, eval_C, eval_X, ξ]
    ring)
  have hu := (pull r.u).compare ho hi
    (C (-8 * d.profiles.n * q / 3) * X + C (8 * d.profiles.n * q * A / 3))
    (C (-8 * d.profiles.n * p / 3)) (by
      intro l hl
      rw [hf.q5 l hl, (h4 l hl).2, full_pd hc hl, (hph l hl).2]
      simp only [eval_add, eval_mul, eval_C, eval_X, ξ]
      ring)
  simp only [pull] at hC hs ht hu
  constructor
  · rw [hu.1, coeff_X_pow_mul', ite_eq_right (by decide)]
  · rw [FullRows.left, hC, hs.2, ht.1]
    simp only [coeff_zero, coeff_X_pow_mul', coeff_sub, coeff_C_mul, coeff_X, coeff_C]
    norm_num
    ring

theorem full_tests (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (hc : d.HasConicOn J 1 A ω l₀) (hf : Forcing d J)
    (r : FullRows (d.without 4) J ω) (ht : r.c.p.coeff 12 = 0 ∧ r.c.q.coeff 11 = 0) :
    r.u.p.coeff 8 = 0 ∧ r.left A = 0 := by
  have ho := orbit h hc
  have hn : d.profiles.n = ω := by simpa using hc.2.2.2.1
  have h4 := full_absent_four h hj hm ho hn hf (pull r.c) ht
  have hs := spin_of_pair h.isOpen (h.modes 4 2 (by decide) (by unfold TransportPairs.slot; decide))
  rw [hn, Nat.cast_ofNat] at hs
  have hi := infinite_sq h hj hm
  obtain ⟨l, hl, _⟩ := hm
  obtain ⟨p, q, hph⟩ := ho.spin.phases hs ⟨l, hl⟩ h.isOpen hj ho.nonzero
  exact full_residual hc ho hi hf h4 r hph

theorem half_test (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (hc : d.HasConicOn J 2 A ω l₀) (hf : Forcing d J)
    (r : Expansion (d.without 4) J ω (Pressure.C (d.without 4) 5 2))
    (ht : r.p.coeff 14 = 0 ∧ r.q.coeff 13 = 0) : r.p.coeff 12 = 0 := by
  have ho := orbit h hc
  have h4 := half_absent_four h hj hm ho hc.2.2.2.1 hf (pull r) ht
  have he : r.p = 0 := (c52_zero hf h4 ho (infinite_sq h hj hm) (pull r)).1
  rw [he, coeff_zero]

end

end QS.Quartic
