module

public import QS.Proofs.ParticularPlaceZero
public import QS.Proofs.ParticularPlaceC
public import QS.Lib.ParticularPlaceRegular
public import QS.Lib.ParticularPlaceSignedFace

/-! The finite coefficient tests from X151 C, E and H. -/

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

/-- The remaining reduced Q₄ test in X151 C. -/
theorem finite_quartic (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    Scale a.curve v (d.germX s)⁻¹ →
    1 < v (d.germX s) →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 2)) 1 →
    HasLimit v ((d.germX s)⁻¹ * (a.curve.diff (d.germX s) / (d.germX s))) 1 →
    v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) = v ((d.germX s) ^ 2) →
    ∀ A K : ℂ, HasLimit v (d.coord s 3) A →
    HasLimit v ((d.coord s 0) ^ 2) K →
      98 * K * A - 91 * K * d.profiles.I₂ - 61 * d.profiles.n = 0 := sorry

/-- Only the reduced N coefficient from X151 H remains here. -/
theorem finite_n (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    Scale a.curve v (d.germX s)⁻¹ →
    1 < v (d.germX s) →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 2)) 1 →
    HasLimit v ((d.germX s)⁻¹ * (a.curve.diff (d.germX s) / (d.germX s))) 1 →
    ∀ j K g : ℂ, j ^ 2 = -1 →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 3)) (-j) →
    HasLimit v ((d.coord s 0) ^ 2) K →
    HasLimit v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) g →
      let A := (d.profiles.I₂ : ℂ) ^ 2 - 3 * j * (d.profiles.b 1 1 : ℂ)
      let d := dCoef d.profiles
      (-716) * A - 335 * d * K - 8932 * g + 1220 * K = 0 := sorry

theorem finite_polar (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    v (d.germX s) ≤ 1 → 1 < v (d.coord s 2) →
    ∀ j : ℂ, j ^ 2 = -1 →
    HasLimit v ((d.coord s 2)⁻¹ * (d.coord s 3)) (-j) →
    v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) ≤ 1 →
    False := by
  intro hx hp j hj hy hg
  exact a.motion.polar_false hv hk hx hp hj hy hg a.c
    (Rows.m_germ a.reg a.mem a.part a.rows.1 a.curve)

theorem finite (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    v (d.germX s) ≤ 1 ∧ v (d.coord s 2) ≤ 1 ∧ v (d.coord s 3) ≤ 1 := by
  have e : FiniteTests a.curve d.profiles v (d.germX s) (d.coord s 2) (d.coord s 3) :=
    ⟨fun l hx hp _ hd hne => a.c.quadratic a.motion l hk hx hp hd hne,
      fun l hx hp hd _ _ hy _ => a.c.equal l hk hx hp hd hy,
      fun l hx hp hd _ => a.c.fractional l hk hx hp hd,
      fun l hx hp hd he A K hy hk' =>
        ⟨a.c.regular l hk hx hp hd hy hk', a.finite_quartic hv hk l hx hp hd he A K hy hk'⟩,
      fun l hx hp hd j K g hj hy hk' hg =>
        have he := a.c.signed (Rows.m_germ a.reg a.mem a.part a.rows.1 a.curve)
          l hk hx hp hd hj hy hk' hg
        ⟨he.1, he.2, a.finite_n hv hk l hx hp hd j K g hj hy hk' hg⟩, a.finite_polar hv hk⟩
  exact e.finish a.motion a.q hv hk a.nonzero

end QS.PressurePlace.Orbit
