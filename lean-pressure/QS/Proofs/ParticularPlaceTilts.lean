module

public import QS.Proofs.ParticularPlaceOptions
public import QS.Lib.ParticularPlaceShapeSelect
public import QS.Lib.ParticularPlaceShapeDouble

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

theorem no_fast (hf : All (d.coord s 0) fun v =>
    Fst d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3)) : False := by
  obtain ⟨_, ht⟩ := a.fast_lift hf
  exact Fast.exclude a.motion a.finite_data ht

/-- Linear expansion of X151 I through the common order-two coefficients. -/
theorem linear_lift {y : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y) :
    ∃ t u, All (d.coord s 0) fun v => Tilt.Lift v y t u
      (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) := by
  obtain ⟨v, hv, hk⟩ := a.curve.pole a.curve.diff_k_ne
  have hy : y = -1 / 9 ∨ y = 5 / 583 := by
    rcases (hf v hv hk).1.2 with h | h
    · exact .inl h.1
    exact .inr h.1
  obtain ⟨t, u, ht⟩ := a.linear_coeff y hy
  refine ⟨t, u, fun w hw hkw => ?_⟩
  obtain ⟨_, hY, A, ha, hx, hl⟩ := hf w hw hkw
  exact (ht w hw hkw A ha hx hl hY).2

/-- Final affine test of X151 I when b=2. -/
theorem double_test {y t M : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y)
    (ht : (d.coord s 0) ^ 2 * (d.coord s 3 - algebraMap ℂ (d.germField s) t) =
      algebraMap ℂ (d.germField s) 2 * algebraMap ℂ (d.germField s) (d.profiles.n : ℂ))
    (hg : d.coord s 2 ^ 2 + d.coord s 3 ^ 2 - 4 * algebraMap ℂ (d.germField s) y *
      (d.coord s 0) ^ 2 = algebraMap ℂ (d.germField s) M)
    (hp : d.coord s 2 = 2 * d.germX s)
    (hr : (t.re : ℂ) = t)
    (hx : d.germX s ^ 2 = algebraMap ℂ (d.germField s) y * (d.coord s 0) ^ 2 -
      algebraMap ℂ (d.germField s) (d.profiles.n : ℂ) ^ 2 -
      algebraMap ℂ (d.germField s) (d.profiles.n : ℂ) * algebraMap ℂ (d.germField s) t /
        (d.coord s 0) ^ 2 -
      algebraMap ℂ (d.germField s) (d.profiles.n : ℂ) ^ 2 / ((d.coord s 0) ^ 2) ^ 2) :
    False := sorry

/-- X151 L after fixing the real L1 parameters. Here the numerator
in the notation of L is y·e·z. -/
theorem linear_test {y t M b c e : ℂ} (hf : All (d.coord s 0) fun v =>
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
      algebraMap ℂ (d.germField s) e * z)
    (hy : y = 5 / 583) (hbr : (b.re : ℂ) = b) (htr : (t.re : ℂ) = t)
    (her : (e.re : ℂ) = e) (hcr : (c.re : ℂ) = c) (hc : 0 < c.re)
    (hn : e ^ 2 * c = (d.profiles.n : ℂ) ^ 2)
    (ha : c + (b - 4) * e * y = (d.profiles.n : ℂ) ^ 2)
    (hs : 2 * (d.profiles.n : ℂ) * t = 4 * e * c - b * e ^ 2 * y) :
    False := sorry

theorem no_linear {y : ℂ} (hf : All (d.coord s 0) fun v =>
    Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y) : False := by
  obtain ⟨t, u, hl⟩ := a.linear_lift hf
  obtain ⟨b, hb⟩ := a.finite_data.affine (s := t) a.motion (fun v hv hk => (hl v hv hk).1)
  obtain ⟨M, hg⟩ := Tilt.norm a.finite_data hl a.curve
  obtain ⟨hbr, htr⟩ := affine_real a.curve a.motion.nn hb
  by_cases h2 : b = 2
  · subst b
    have hp := Tilt.double a.finite_data a.motion hl hb
    exact a.double_test hf hb hg hp htr (Tilt.double_curve a.motion hb hg hp)
  obtain ⟨z, c, e, f, hp, hk, hx⟩ := Tilt.rational a.finite_data a.motion hl hb h2
  obtain ⟨v, hv, hk'⟩ := a.curve.pole a.curve.diff_k_ne
  have hy : y = -1 / 9 ∨ y = 5 / 583 := by
    rcases (hf v hv hk').1.2 with h | h
    · exact .inl h.1
    exact .inr h.1
  have ny : y ≠ 0 := by rcases hy with rfl | rfl <;> norm_num
  obtain ⟨hx', hn, ha, hs⟩ := Tilt.shape a.motion a.finite_data ny hk hp hx hb hg
  obtain ⟨hy', her, hcr, hc⟩ := shape_real a.curve a.motion.nn hy h2 hbr hp hk hx' hn
  exact a.linear_test hf hb hg h2 z hp hk hx' hy' hbr htr her hcr hc hn ha hs

end QS.PressurePlace.Orbit
