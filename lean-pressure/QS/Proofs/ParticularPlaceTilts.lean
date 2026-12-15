module

public import QS.Proofs.ParticularPlaceOptions

/-! Compactness for the two types of poles with bounded spin. -/

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

open Pole

theorem finite_data :
    FiniteData d.profiles.n (d.coord s 0) (d.germX s) (d.coord s 2) (d.coord s 3) :=
  ⟨a.finite, a.zero⟩

/-- Fast expansion of X151 I through (I1), with one common spin limit. -/
theorem fast_lift (hf : All (d.coord s 0) fun v =>
    Fst d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3)) :
    ∃ t, All (d.coord s 0) fun v => Fast.Lift v d.profiles.n t
      (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) := sorry

theorem no_fast (hf : All (d.coord s 0) fun v =>
    Fst d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3)) : False := by
  obtain ⟨_, ht⟩ := a.fast_lift hf
  exact Fast.exclude a.motion a.finite_data ht

/-- Linear expansion of X151 I through the common order-two coefficients. -/
theorem linear_lift {y : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y) :
    ∃ t u, All (d.coord s 0) fun v => Tilt.Lift v y t u
      (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) := sorry

/-- Final affine test of X151 I when b=2. -/
theorem double_test {y t M : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y)
    (ht : (d.coord s 0) ^ 2 * (d.coord s 3 - algebraMap ℂ (d.germField s) t) =
      algebraMap ℂ (d.germField s) 2 * algebraMap ℂ (d.germField s) (d.profiles.n : ℂ))
    (hg : d.coord s 2 ^ 2 + d.coord s 3 ^ 2 - 4 * algebraMap ℂ (d.germField s) y *
      (d.coord s 0) ^ 2 = algebraMap ℂ (d.germField s) M)
    (hp : d.coord s 2 = 2 * d.germX s) : False := sorry

/-- X151 L after the rational parametrization (L1). -/
theorem linear_test {y t M b c e f : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y)
    (ht : (d.coord s 0) ^ 2 * (d.coord s 3 - algebraMap ℂ (d.germField s) t) =
      algebraMap ℂ (d.germField s) b * algebraMap ℂ (d.germField s) (d.profiles.n : ℂ))
    (hg : d.coord s 2 ^ 2 + d.coord s 3 ^ 2 - 4 * algebraMap ℂ (d.germField s) y *
      (d.coord s 0) ^ 2 = algebraMap ℂ (d.germField s) M)
    (hb : b ≠ 2) (z : d.germField s)
    (hp : d.coord s 2 - algebraMap ℂ (d.germField s) b * d.germX s =
      (2 - algebraMap ℂ (d.germField s) b) * z)
    (hk : z ^ 2 = algebraMap ℂ (d.germField s) y * (d.coord s 0) ^ 2 - algebraMap ℂ (d.germField s) c)
    (hx : (d.coord s 0) ^ 2 * (d.germX s - z) =
      algebraMap ℂ (d.germField s) e * z + algebraMap ℂ (d.germField s) f) :
    False := sorry

theorem no_linear {y : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y) : False := by
  obtain ⟨t, u, hl⟩ := a.linear_lift hf
  obtain ⟨b, hb⟩ := a.finite_data.affine (s := t) a.motion (fun v hv hk => (hl v hv hk).1)
  obtain ⟨M, hg⟩ := Tilt.norm a.finite_data hl a.curve
  by_cases h2 : b = 2
  · subst b
    exact a.double_test hf hb hg (Tilt.double a.finite_data a.motion hl hb)
  obtain ⟨z, c, e, f, hp, hk, hx⟩ := Tilt.rational a.finite_data a.motion hl hb h2
  exact a.linear_test hf hb hg h2 z hp hk hx

end QS.PressurePlace.Orbit
