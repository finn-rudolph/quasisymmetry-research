module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar TStar.Grading

/-- Graph 1955b97f, M162 q.md §6, Proposition Q1 and REVIEW A2–A3. The first h-layer
at the double root has the common k-term and the displayed x-part at g=0. In the centered
layer at all positions, the first additional profile combination occurs at depth seven
and cancels from the row differences through depth nine. -/
def CollisionFirstLayer : Prop :=
  ∃ c κ : Fin 24 → ℚ,
    c 1 = -9/4 ∧ κ 1 = 0 ∧ κ 2 = 0 ∧
    (∀ i, c i = 0 ↔ i ∈ ({0, 3, 6, 15, 16, 17} : Finset (Fin 24))) ∧
    (∀ (q : Fin 3 → ℂ), (∀ j, q j ≠ 0) → ∀ k : Constants ℂ,
      k.dl = 1 → k.hF ≠ 0 → profileG k = 0 →
      let t := q 0
      let C := q 1
      let D := q 2
      let K := profileK k
      let W := k.lGG + k.omG^2
      let den := t^2*C*D
      let pivot := IsPivotCorrection (RingHom.id ℂ) k q 1
      (∃! p, pivot p) ∧ ∀ p, pivot p →
        p.s0 = -(9/56) * K / den ∧
        p.v0 = 2*(C+D) + k.omG/2 * (C⁻¹-D⁻¹) +
          3/(20*t) * (C⁻¹+D⁻¹) + k.hF*k.omG/(10*t*C*D) + K/(126*den) ∧
        p.e0 = -2*D - k.omG/(2*C) - 3/(40*t) * (C⁻¹+D⁻¹) -
          k.hF*k.omG/(20*t*C*D) - W/(8*t*C*D) - K/(252*den) ∧
        ∀ i : Fin 24, let r := firstLayer (RingHom.id ℂ) k q 1 p i
          r.re = (c i : ℂ) * K / den ∧
          r.im = (2 * (c i : ℂ) * t * (2*C - 2*D - 3*W) + (κ i : ℂ) * K) / den) ∧
    (let L := MvPolynomial (Fin 6) ℚ
     let ev := fun (q : Fin 3 → ℂ) (f : L) =>
       MvPolynomial.aeval ![q 0, q 1, q 2, (q 0)⁻¹, (q 1)⁻¹, (q 2)⁻¹] f
     ∃ (d6 d66 d7 d8ω : L) (d8 d9 d99 : Fin 24 → L),
       (∃ q, (∀ j, q j ≠ 0) ∧ ev q d7 ≠ 0) ∧
       ∀ q : Fin 3 → ℂ, (∀ j, q j ≠ 0) → ∀ k : Constants ℂ,
       k.dl = 1 → k.hF ≠ 0 → profileG k ≠ 0 →
       let g := profileG k
       let K := profileK k
       let pivot := IsPivotCorrection PowerSeries.C k q PowerSeries.X
       (∃! p, pivot p) ∧ ∀ p, pivot p → ∀ i : Fin 24,
         let A := centeredLayer k q p i
         let r : ℂ := c i
         (∀ n < 5, PowerSeries.coeff n A = 0) ∧
         PowerSeries.coeff 5 A = r * K / (q 0 ^ 2 * q 1 * q 2) ∧
         PowerSeries.coeff 6 A = r * (ev q d6 * g + ev q d66 * g^2) ∧
         PowerSeries.coeff 7 A = r * ev q d7 * g * k.hF * k.omG ∧
         PowerSeries.coeff 8 A = ev q (d8 i) * g * K + r * ev q d8ω * g^2 * k.omG ∧
         PowerSeries.coeff 9 A = ev q (d9 i) * g^2 + ev q (d99 i) * g^3)

end QS
