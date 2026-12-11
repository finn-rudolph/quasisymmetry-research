module

public import QS.Defs.TStarGradings
public import QS.Data.CollisionSeriesCandidate
import QS.Lib.CollisionAffineInput
import QS.Lib.CollisionAxisReduction
import QS.Lib.CollisionCenteredReduction
import QS.Proofs.VelocityBoundary

/-! M162's common coefficient and the coefficient of K in the imaginary part,
in frozen row order (q/axis_k.txt and review/q1_indep.txt). -/

public section
namespace QS.TStar.Grading

theorem collisionC_zero_iff (i : Fin 24) :
    collisionC i = 0 ↔ i ∈ ({0,3,6,15,16,17} : Finset (Fin 24)) := by
  revert i
  decide +kernel

/-- The six double-root pivot equations and residuals at an arbitrary position. -/
theorem collision_axis_equations :
  ∀ (q : Fin 3 → ℂ), (∀ j, q j ≠ 0) → ∀ k : Constants ℂ,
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
          r.re = (collisionC i : ℂ) * K / den ∧
          r.im = (2 * (collisionC i : ℂ) * t * (2*C - 2*D - 3*W) + (collisionKappa i : ℂ) * K) / den := by
  intro q hq k hk hh hg
  let ha := frozen_affine_at (RingHom.id ℂ) k hk q hq 1
  have hd : k.dl*k.hF ≠ 0 := by rwa [hk,one_mul]
  have hu := axisPivot_unique QS.VelocityBoundary.proof k hd q hq hg
  refine ⟨hu,?_⟩
  intro p hp
  obtain ⟨s,_,hs⟩ := hu
  have hc := candidate_pivot (.id ℂ) QS.VelocityBoundary.proof k hd q hq 1 ha (by simp [hg])
  rw [(hs p hp).trans (hs _ hc).symm]
  obtain ⟨h1,h2,h3⟩ := axisCandidate_coordinates k q hq hg
  exact ⟨h1,h2,h3,axisCandidate_residuals k q hq hg ha⟩

/-- The formal pivot common to the line and all-position calculations. -/
theorem collisionFormalPivot (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) :
    ∃! p, IsPivotCorrection PowerSeries.C k q PowerSeries.X p :=
  formalPivot_unique QS.VelocityBoundary.proof k (by rwa [hk,one_mul]) q hq

/-- M162's centered row coefficients after solving the pivot, through depth nine. -/
theorem collision_centered_coefficients :
  let L := MvPolynomial (Fin 6) ℚ
     let ev := fun (q : Fin 3 → ℂ) (f : L) =>
       MvPolynomial.aeval ![q 0, q 1, q 2, (q 0)⁻¹, (q 1)⁻¹, (q 2)⁻¹] f
     ∃ (d6 d66 d7 d8ω : L) (d8 d9 d99 : Fin 24 → L),
       (∃ q, (∀ j, q j ≠ 0) ∧ ev q d7 ≠ 0) ∧
       ∀ q : Fin 3 → ℂ, (∀ j, q j ≠ 0) → ∀ k : Constants ℂ,
       k.dl = 1 → k.hF ≠ 0 → profileG k ≠ 0 →
       let g := profileG k
       let K := profileK k
       let pivot := IsPivotCorrection PowerSeries.C k q PowerSeries.X
       ∀ p, pivot p → ∀ i : Fin 24,
         let A := centeredLayer k q p i
         let r : ℂ := collisionC i
         (∀ n < 5, PowerSeries.coeff n A = 0) ∧
         PowerSeries.coeff 5 A = r * K / (q 0 ^ 2 * q 1 * q 2) ∧
         PowerSeries.coeff 6 A = r * (ev q d6 * g + ev q d66 * g^2) ∧
         PowerSeries.coeff 7 A = r * ev q d7 * g * k.hF * k.omG ∧
         PowerSeries.coeff 8 A = ev q (d8 i) * g * K + r * ev q d8ω * g^2 * k.omG ∧
         PowerSeries.coeff 9 A = ev q (d9 i) * g^2 + ev q (d99 i) * g^3 := by
  refine ⟨positionWitness collision_d6,positionWitness collision_d66,positionWitness collision_d7,
    positionWitness collision_d8omega,fun i => positionWitness (collision_d8 i),
    fun i => positionWitness (collision_d9 i),fun i => positionWitness (collision_d99 i),collision_d7_witness,?_⟩
  intro q hq k hk hh _
  dsimp only
  intro p hp i
  have hd : k.dl*k.hF ≠ 0 := by rwa [hk,one_mul]
  have h := centered_series_jet QS.VelocityBoundary.proof k hd q hq
    (frozen_affine_at _ k hk q hq _) p hp i
  obtain ⟨hz,hc⟩ := centered_coeff_at h
  exact ⟨hz,hc 0,hc 1,hc 2,hc 3,hc 4⟩

end QS.TStar.Grading
