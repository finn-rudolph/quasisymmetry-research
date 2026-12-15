module

public import QS.Proofs.QuarticRigidityCoefficients
public import QS.Proofs.QuarticRigidityTransport
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! The leading two coefficients of the particular C₅₂ detect both
fourth-harmonic phases. For a = 2, its next even test also survives. -/

public section

namespace QS.Quartic

open Polynomial

variable {J : Set ℝ} {d : PressureData} {A ω : ℝ}

private theorem zero_of_phases {u v : ℝ → ℝ} {p q : ℝ}
    (h : Phases J u v (d.modes.a 4 4) (d.modes.b 4 4) p q) (hp : p = 0) (hq : q = 0) :
    d.modes.AbsentOn J 4 4 := by
  intro l hl
  simpa only [hp, hq, zero_mul, sub_zero, add_zero] using h l hl

theorem full_absent_four (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (ho : Orbit d J A ω) (hn : d.profiles.n = ω) (hf : Forcing d J)
    (t : Expansion d J ω (Pressure.C (d.without 4) 5 2))
    (ht : t.p.coeff 12 = 0 ∧ t.q.coeff 11 = 0) : d.modes.AbsentOn J 4 4 := by
  have hs := spin_of_pair h.isOpen (h.modes 4 4 (by decide) (by unfold TransportPairs.slot; decide))
  rw [hn, show (↑(4 : ℕ) : ℝ) * ω = 2 * (2 * ω) by norm_num; ring] at hs
  have hi := infinite_sq h hj hm
  obtain ⟨l, hl, _⟩ := hm
  obtain ⟨p, q, hph⟩ := ho.spin.double.phases hs ⟨l, hl⟩ h.isOpen hj (double_nonzero ho.nonzero)
  have hv := t.compare ho hi
    (C (8 * q) * X ^ 2 + C (-16 * A * q) * X + C (4 * q * (A ^ 2 + 1)))
    (C (8 * p) * X + C (-8 * A * p)) (by
      intro x hx
      rw [hf.c52 x hx, (hph x hx).2]
      simp only [reSq, imSq, ξ, ho.sq hx, eval_add, eval_mul, eval_C, eval_pow, eval_X]
      ring)
  rw [hv.1, hv.2] at ht
  simp only [coeff_X_pow_mul', coeff_add, coeff_C_mul, coeff_X_pow, coeff_X, coeff_C] at ht
  norm_num at ht
  exact zero_of_phases hph (by linarith only [ht.2]) (by linarith only [ht.1])

private theorem fourth_power (ho : Orbit d J A ω) {l : ℝ} (hl : l ∈ J) :
    let u := reSq (ξ d A) (η d ω)
    let v := imSq (ξ d A) (η d ω)
    let K := d.kSq l
    reSq u v l = 8 * K ^ 4 - 32 * A * K ^ 3 + (40 * A ^ 2 + 8) * K ^ 2 -
        (16 * A ^ 3 + 16 * A) * K + (A ^ 4 + 6 * A ^ 2 + 1) ∧
      imSq u v l = η d ω l * (8 * K ^ 3 - 24 * A * K ^ 2 +
        (20 * A ^ 2 + 4) * K - (4 * A ^ 3 + 4 * A)) := by
  dsimp only [reSq, imSq, ξ]
  rw [mul_pow (2 * _), ho.sq hl]
  constructor <;> ring

theorem half_absent_four (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J)
    (ho : Orbit d J A ω) (hn : d.profiles.n = 2 * ω) (hf : Forcing d J)
    (t : Expansion d J ω (Pressure.C (d.without 4) 5 2))
    (ht : t.p.coeff 14 = 0 ∧ t.q.coeff 13 = 0) : d.modes.AbsentOn J 4 4 := by
  have hs := spin_of_pair h.isOpen (h.modes 4 4 (by decide) (by unfold TransportPairs.slot; decide))
  rw [hn, show (↑(4 : ℕ) : ℝ) * (2 * ω) = 2 * (2 * (2 * ω)) by norm_num; ring] at hs
  have hi := infinite_sq h hj hm
  obtain ⟨l, hl, _⟩ := hm
  obtain ⟨p, q, hph⟩ := ho.spin.double.double.phases hs ⟨l, hl⟩ h.isOpen hj
    (double_nonzero (double_nonzero ho.nonzero))
  have hv := t.compare ho hi
    (C (4 * q) * (C 8 * X ^ 4 - C (32 * A) * X ^ 3 + C (40 * A ^ 2 + 8) * X ^ 2 -
      C (16 * A ^ 3 + 16 * A) * X + C (A ^ 4 + 6 * A ^ 2 + 1)))
    (C (4 * p) * (C 8 * X ^ 3 - C (24 * A) * X ^ 2 + C (20 * A ^ 2 + 4) * X -
      C (4 * A ^ 3 + 4 * A))) (by
      intro x hx
      rw [hf.c52 x hx, (hph x hx).2, (fourth_power ho hx).1, (fourth_power ho hx).2]
      simp only [eval_add, eval_sub, eval_mul, eval_C, eval_pow, eval_X]
      ring)
  rw [hv.1, hv.2] at ht
  simp only [coeff_X_pow_mul', coeff_add, coeff_sub, coeff_C_mul, coeff_X_pow, coeff_X, coeff_C] at ht
  norm_num at ht
  exact zero_of_phases hph (by linarith only [ht.2]) (by linarith only [ht.1])

theorem c52_zero (hf : Forcing d J) (h4 : d.modes.AbsentOn J 4 4)
    (ho : Orbit d J A ω) (hi : (d.kSq '' J).Infinite)
    (t : Expansion d J ω (Pressure.C (d.without 4) 5 2)) : t.p = 0 ∧ t.q = 0 := by
  have he := t.compare ho hi 0 0 (by
    intro x hx
    simp only [hf.c52 x hx, (h4 x hx).2, eval_zero, mul_zero, add_zero])
  simpa only [mul_zero] using he

end QS.Quartic
