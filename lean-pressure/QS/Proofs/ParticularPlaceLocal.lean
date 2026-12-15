module

public import QS.Proofs.ParticularPlaceZero
public import QS.Lib.ParticularPlaceRegular

/-! The finite coefficient tests from X151 C, E and H. -/

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

theorem finite_quadratic (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    Scale a.curve v (d.germX s)⁻¹ →
    1 < v (d.germX s) →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 2)) 1 →
    ∀ μ : ℂ, HasLimit v ((d.germX s)⁻¹ * (a.curve.diff (d.germX s) / (d.germX s))) μ →
    μ ≠ 1 →
      1680 * μ ^ 4 - 486 * μ ^ 3 - 767 * μ ^ 2 + 358 * μ - 11 = 0 := sorry

theorem finite_equal (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    Scale a.curve v (d.germX s)⁻¹ →
    1 < v (d.germX s) →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 2)) 1 →
    HasLimit v ((d.germX s)⁻¹ * (a.curve.diff (d.germX s) / (d.germX s))) 1 →
    v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) = v ((d.germX s) ^ 2) →
    ∀ A : ℂ, HasLimit v ((d.germX s)⁻¹ * (d.coord s 3)) A →
    A ≠ 0 →
    A * (A ^ 2 + 1) = 0 := sorry

theorem finite_fractional (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    Scale a.curve v (d.germX s)⁻¹ →
    1 < v (d.germX s) →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 2)) 1 →
    HasLimit v ((d.germX s)⁻¹ * (a.curve.diff (d.germX s) / (d.germX s))) 1 →
    v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) = v ((d.germX s) ^ 2) →
    1 < v (d.coord s 3) →
    v (d.coord s 3) < v (d.germX s) →
      let q := ord v (d.coord s 3) / ord v (d.germX s)
      (2 * q + 7) * (q ^ 2 + 5 * q - 4) = 0 := sorry

theorem finite_regular (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    Scale a.curve v (d.germX s)⁻¹ →
    1 < v (d.germX s) →
    HasLimit v ((d.germX s)⁻¹ * (d.coord s 2)) 1 →
    HasLimit v ((d.germX s)⁻¹ * (a.curve.diff (d.germX s) / (d.germX s))) 1 →
    v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) = v ((d.germX s) ^ 2) →
    ∀ A K : ℂ, HasLimit v (d.coord s 3) A →
    HasLimit v ((d.coord s 0) ^ 2) K →
      14 * K * A - 13 * K * d.profiles.I₂ + 37 * d.profiles.n = 0 ∧
      98 * K * A - 91 * K * d.profiles.I₂ - 61 * d.profiles.n = 0 := sorry

theorem finite_signed (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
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
      76 * g + 8 * A + (7 - 3 * d) * K = 0 ∧
      877 * g + 32 * A + (130 - 40 * d) * K = 0 ∧
      -716 * A - 335 * d * K - 8932 * g + 1220 * K = 0 := sorry

theorem finite_polar (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    v (d.germX s) ≤ 1 → 1 < v (d.coord s 2) →
    ∀ j : ℂ, j ^ 2 = -1 →
    HasLimit v ((d.coord s 2)⁻¹ * (d.coord s 3)) (-j) →
    v ((d.coord s 2) ^ 2 + (d.coord s 3) ^ 2) ≤ 1 →
    False := sorry

theorem finite (hv : IsPlace v) (hk : v (d.coord s 0) = 1) :
    v (d.germX s) ≤ 1 ∧ v (d.coord s 2) ≤ 1 ∧ v (d.coord s 3) ≤ 1 := by
  have e : FiniteTests a.curve d.profiles v (d.germX s) (d.coord s 2) (d.coord s 3) :=
    ⟨a.finite_quadratic hv hk, a.finite_equal hv hk, a.finite_fractional hv hk,
      a.finite_regular hv hk, a.finite_signed hv hk, a.finite_polar hv hk⟩
  exact e.finish a.motion a.q hv hk a.nonzero

end QS.PressurePlace.Orbit
