module

public import QS.Defs.TStarGradings
public import Mathlib.RingTheory.PowerSeries.Order

@[expose] public section

namespace QS

open TStar TStar.Grading

/-- Graph 80f59c90, M165 n0.tex Lemma 12, REVIEW 3 for the factors separately. The norm
on the two radial lines is the product of the first-layer values at the split points.
Its order is 10 at k≠0, 12 at k=0 away from the direction's face zeros, and infinite at
g=k=0. At a face zero the coefficient formula still holds. -/
def CollisionBoundaryOrders : Prop :=
  ∀ k : Constants ℂ, k.dl = 1 → k.hF ≠ 0 → ∀ C D : ℂ,
    ((C = 3 ∧ D = 5) ∨ (C = 2 ∧ D = 3)) →
    let q : Fin 3 → ℂ := ![1, C, D]
    let g := profileG k
    let K := profileK k
    let z : PowerSeries ℂ := PowerSeries.X
    let U := splitRoot PowerSeries.C k q z
    let pivot := IsPivotCorrection PowerSeries.C k q z
    (∃! p, pivot p) ∧ ∀ p, pivot p →
      let row1 := lineLayer k q p 1
      let r₀ := row1.re
      let rU := row1.re + U * row1.im
      let Φ := row1.norm
      Φ = r₀ * rU ∧
      (∀ n < 5, PowerSeries.coeff n r₀ = 0 ∧ PowerSeries.coeff n rU = 0) ∧
      PowerSeries.coeff 5 r₀ = -(9/4)*K ∧ PowerSeries.coeff 5 rU = -(9/4)*K ∧
      (∀ n < 10, PowerSeries.coeff n Φ = 0) ∧ PowerSeries.coeff 10 Φ = (81/16)*K^2 ∧
      (K ≠ 0 → Φ.order = 10) ∧
      (K = 0 →
        let c₀ := if C = 3 then -g*(43*g+42)/600 else -g*(22*g+15)/160
        let cU := if C = 3 then -g*(47*g-6)/200 else -g*(164*g-15)/480
        PowerSeries.coeff 6 r₀ = c₀ ∧ PowerSeries.coeff 6 rU = cU ∧
        (∀ n < 12, PowerSeries.coeff n Φ = 0) ∧ PowerSeries.coeff 12 Φ = c₀*cU ∧
        (c₀*cU ≠ 0 → Φ.order = 12)) ∧
      (g = 0 → K = 0 →
        (∀ i : Fin 9, (lineLayer k q p i).re = 0) ∧ p.s0 = 0 ∧ Φ = 0 ∧ Φ.order = ⊤ ∧
        (∃ β : PowerSeries ℂ, ∀ i : Fin 9, ∃ c : ℚ, (lineLayer k q p i).im = PowerSeries.C (c : ℂ)*β) ∧
        (C = 3 → (∀ n < 3, PowerSeries.coeff n row1.im = 0) ∧ PowerSeries.coeff 3 row1.im = 18))

end QS
