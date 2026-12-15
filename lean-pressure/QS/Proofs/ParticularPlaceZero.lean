module

public import QS.Proofs.ParticularPlaceState
public import QS.Lib.ParticularPlaceInitial

/-! Local reductions at curvature zeros. -/

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

theorem zero_growth (hv : IsPlace v) (hk : v (d.coord s 0) < 1) :
    v (d.coord s 0 ^ 2 * d.coord s 2) ≤ 1 ∧
    v (d.coord s 0 ^ 2 * d.coord s 3) ≤ 1 := sorry

theorem zero_other_initial (hv : IsPlace v) (hk : v (d.coord s 0) < 1) {X P b : ℂ}
    (hz : ZeroData v d.profiles.n (d.coord s 0) (d.germX s) (d.coord s 2) (d.coord s 3) X P b)
    (h0 : (X ^ 2 + 1) * ((X + 2 * (P - X)) ^ 2 + 1) ≠ 0) :
    coC X (P - X) = 0 ∧ coM X (P - X) = 0 := sorry

/-- D §1. The second possibility with nonzero leading speed. -/
theorem zero_second (hv : IsPlace v) (hk : v (d.coord s 0) < 1) {j b : ℂ}
    (hj : j ^ 2 = -1) (hb : b ≠ 0) (h1 : b ≠ 1)
    (hz : ZeroData v d.profiles.n (d.coord s 0) (d.germX s) (d.coord s 2) (d.coord s 3)
      (2 * (j * b) - j) (j * b) b) : False := sorry

/-- D §1. The first possibility with nonzero leading speed. -/
theorem zero_first (hv : IsPlace v) (hk : v (d.coord s 0) < 1) {j b : ℂ}
    (hj : j ^ 2 = -1) (hb : b ≠ 0) (h1 : b ≠ 1)
    (hz : ZeroData v d.profiles.n (d.coord s 0) (d.germX s) (d.coord s 2) (d.coord s 3) j (j * b) b) :
    v (d.coord s 2 ^ 2 + d.coord s 3 ^ 2) ≤ 1 := sorry

/-- D §2. Vanishing leading speed. -/
theorem zero_slow (hv : IsPlace v) (hk : v (d.coord s 0) < 1) {j : ℂ}
    (hj : j ^ 2 = -1)
    (hz : ZeroData v d.profiles.n (d.coord s 0) (d.germX s) (d.coord s 2) (d.coord s 3) j j 1) :
    v (d.coord s 2 ^ 2 + d.coord s 3 ^ 2) ≤ 1 ∧
    v (d.germX s - algebraMap ℂ (d.germField s) (j * d.profiles.n) / (d.coord s 0 ^ 2)) ≤ 1 := sorry

/-- D §3. Vanishing quadrupole residue. -/
theorem zero_vanishing (hv : IsPlace v) (hk : v (d.coord s 0) < 1)
    (hp : v (d.coord s 0 ^ 2 * d.coord s 2) < 1)
    (hy : v (d.coord s 0 ^ 2 * d.coord s 3) < 1) :
    v (d.coord s 2) ≤ 1 ∧ v (d.coord s 3) ≤ 1 ∧
      v (d.coord s 2 ^ 2 + d.coord s 3 ^ 2) ≤ v (d.coord s 0 ^ 2) := sorry

theorem zero (hv : IsPlace v) (hk : v (d.coord s 0) < 1) :
    ZeroBounds v d.profiles.n (d.coord s 0 ^ 2) (d.germX s) (d.coord s 2) (d.coord s 3) := by
  obtain ⟨hp, hy⟩ := a.zero_growth hv hk
  obtain ⟨X, P, b, hz⟩ := a.motion.zero_data hv hk hp hy
  have hi := a.q.zero_initial a.motion hv hk hz
  have ha := zero_alternatives hz.eqn (by
    by_cases h0 : (X ^ 2 + 1) * ((X + 2 * (P - X)) ^ 2 + 1) = 0
    · exact .inl h0
    exact .inr ⟨hi.resolve_left h0, a.zero_other_initial hv hk hz h0⟩)
  obtain ⟨j, hj, rfl, hx⟩ := ha
  by_cases hb : b = 0
  · have hp' := hz.rate
    have hy' := hz.spin
    rw [hb, mul_zero, zero_mul] at hp'
    rw [hb, zero_mul] at hy'
    obtain ⟨hp0, hy0, hg⟩ := a.zero_vanishing hv hk (limit_zero.mp hp') (limit_zero.mp hy')
    exact a.motion.zero_small hv hk hp0 hy0 hg
  have hx' : X = j := by
    rcases hx with he | rfl
    · exact he
    by_cases h1 : b = 1
    · rw [h1, mul_one, two_mul, add_sub_cancel_right]
    exact (a.zero_second hv hk hj hb h1 hz).elim
  subst X
  have hp' := hz.rate
  rw [mul_assoc] at hp'
  apply a.motion.zero_large hv hk hj hb hz.tilt hp' hz.spin
  · by_cases h1 : b = 1
    · rw [h1, mul_one] at hz
      exact (a.zero_slow hv hk hj hz).1
    exact a.zero_first hv hk hj hb h1 hz
  · intro h1
    rw [h1, mul_one] at hz
    exact (a.zero_slow hv hk hj hz).2

end QS.PressurePlace.Orbit
