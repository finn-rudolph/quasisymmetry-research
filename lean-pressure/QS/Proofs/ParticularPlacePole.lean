module

public import QS.Proofs.ParticularPlaceLocal

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

theorem no_divergence (hv : IsPlace v) (hk : 1 < v (d.coord s 0)) :
    v (d.germX s) ≤ 1 ∧ v (d.coord s 2 - d.germX s) ≤ 1 ∧ v (d.coord s 3) ≤ 1 := sorry

theorem speed_test (hv : IsPlace v) (hk : 1 < v (d.coord s 0))
    (hx : v (d.germX s) ≤ 1) (hl : v (d.coord s 2 - d.germX s) ≤ 1)
    (hy : v (d.coord s 3) ≤ 1) (j t : ℂ) (hj : j ^ 2 = -1)
    (hjx : HasLimit v (d.germX s) (j * d.profiles.n))
    (hjl : HasLimit v (d.coord s 2 - d.germX s) (j * d.profiles.n * t)) :
    (t + 1) ^ 2 * (2 * t + 1) = 0 := sorry

theorem pole (hv : IsPlace v) (hk : 1 < v (d.coord s 0)) :
    BoundedInfinity v d.profiles (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) := by
  obtain ⟨hx, hl, hy⟩ := a.no_divergence hv hk
  exact a.q.bounded_of_equation a.motion hv hk hx hl hy (a.speed_test hv hk hx hl hy)

end QS.PressurePlace.Orbit
