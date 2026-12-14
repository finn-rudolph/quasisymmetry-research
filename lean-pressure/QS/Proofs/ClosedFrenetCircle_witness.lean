module

public import QS.Statements.ClosedFrenetCircle_witness
import QS.Proofs.ClosedFrenetCircle
import QS.Lib.FrenetCross
import QS.Lib.FrenetVec3
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! The radius-two tests of `statements/ClosedFrenetCircle.md`. The Frenet data are computed
directly; the circle is read off from `QS.ClosedFrenetCircle.proof`. -/

namespace QS

namespace ClosedFrenetCircleWitness

/-- The arclength circle of radius two. -/
noncomputable def γw : ℝ → E3 := fun s => !₂[2 * Real.cos (s / 2), 2 * Real.sin (s / 2), 0]

/-- The clockwise orbit of angular speed one. -/
noncomputable def ηw : ℝ → E3 := fun v => !₂[2 * Real.cos v, -2 * Real.sin v, 0]

/-- The clockwise rotation field. -/
noncomputable def Kw : E3 → E3 := fun x => !₂[x 1, -x 0, 0]

/-- Equal cosine and sine on `[0, 2π)` force equal angles. -/
theorem eq_of_cos_sin_eq {a b : ℝ} (ha : a ∈ Set.Ico 0 (2 * Real.pi))
    (hb : b ∈ Set.Ico 0 (2 * Real.pi)) (hc : Real.cos a = Real.cos b)
    (hs : Real.sin a = Real.sin b) : a = b := by
  have h : Real.cos (a - b) = 1 := by
    rw [Real.cos_sub, ← hc, ← hs]
    nlinarith [Real.sin_sq_add_cos_sq a]
  have := (Real.cos_eq_one_iff_of_lt_of_lt (by linarith [ha.1, hb.2]) (by linarith [ha.2, hb.1])).mp h
  linarith

theorem hasDerivAt_half (s : ℝ) : HasDerivAt (fun s : ℝ => s / 2) (1 / 2) s := by
  simpa using (hasDerivAt_id s).div_const 2

theorem hasDerivAt_γw (s : ℝ) :
    HasDerivAt γw (!₂[-Real.sin (s / 2), Real.cos (s / 2), 0] : E3) s := by
  have h0 : HasDerivAt (fun s => 2 * Real.cos (s / 2)) (-Real.sin (s / 2)) s := by
    convert ((hasDerivAt_half s).cos).const_mul 2 using 1
    ring
  have h1 : HasDerivAt (fun s => 2 * Real.sin (s / 2)) (Real.cos (s / 2)) s := by
    convert ((hasDerivAt_half s).sin).const_mul 2 using 1
    ring
  exact hasDerivAt_vec3 h0 h1 (hasDerivAt_const s 0)

theorem deriv_γw : deriv γw = fun s => (!₂[-Real.sin (s / 2), Real.cos (s / 2), 0] : E3) :=
  funext fun s => (hasDerivAt_γw s).deriv

theorem hasDerivAt_deriv_γw (s : ℝ) :
    HasDerivAt (deriv γw) (!₂[-Real.cos (s / 2) / 2, -Real.sin (s / 2) / 2, 0] : E3) s := by
  rw [deriv_γw]
  have h0 : HasDerivAt (fun s => -Real.sin (s / 2)) (-Real.cos (s / 2) / 2) s := by
    convert ((hasDerivAt_half s).sin).neg using 1
    ring
  have h1 : HasDerivAt (fun s => Real.cos (s / 2)) (-Real.sin (s / 2) / 2) s := by
    convert (hasDerivAt_half s).cos using 1
    ring
  exact hasDerivAt_vec3 h0 h1 (hasDerivAt_const s 0)

theorem deriv_deriv_γw :
    deriv (deriv γw) = fun s => (!₂[-Real.cos (s / 2) / 2, -Real.sin (s / 2) / 2, 0] : E3) :=
  funext fun s => (hasDerivAt_deriv_γw s).deriv

theorem curvature_γw (s : ℝ) : Frenet.curvature γw s = 1 / 2 := by
  unfold Frenet.curvature
  rw [deriv_deriv_γw]
  apply norm_vec3_eq (by norm_num)
  nlinarith [Real.sin_sq_add_cos_sq (s / 2)]

theorem normal_γw :
    Frenet.normal γw = fun s => (!₂[-Real.cos (s / 2), -Real.sin (s / 2), 0] : E3) := by
  funext s
  unfold Frenet.normal
  rw [curvature_γw, deriv_deriv_γw]
  apply eq_of_coords <;> simp <;> ring

theorem binormal_γw (s : ℝ) : Frenet.binormal γw s = (!₂[0, 0, 1] : E3) := by
  unfold Frenet.binormal
  rw [deriv_γw, normal_γw]
  apply eq_of_coords <;> simp [cross_coord0, cross_coord1, cross_coord2]
  nlinarith [Real.sin_sq_add_cos_sq (s / 2)]

theorem hasDerivAt_normal_γw (s : ℝ) :
    HasDerivAt (Frenet.normal γw) (!₂[Real.sin (s / 2) / 2, -Real.cos (s / 2) / 2, 0] : E3) s := by
  rw [normal_γw]
  have h0 : HasDerivAt (fun s => -Real.cos (s / 2)) (Real.sin (s / 2) / 2) s := by
    convert ((hasDerivAt_half s).cos).neg using 1
    ring
  have h1 : HasDerivAt (fun s => -Real.sin (s / 2)) (-Real.cos (s / 2) / 2) s := by
    convert ((hasDerivAt_half s).sin).neg using 1
    ring
  exact hasDerivAt_vec3 h0 h1 (hasDerivAt_const s 0)

theorem torsion_γw (s : ℝ) : Frenet.torsion γw s = 0 := by
  unfold Frenet.torsion
  rw [binormal_γw, (hasDerivAt_normal_γw s).deriv, inner_eq_coords]
  simp

theorem contDiff_γw : ContDiff ℝ 3 γw := by
  unfold γw
  apply contDiff_vec3
  · exact contDiff_const.mul (Real.contDiff_cos.comp (contDiff_id.div_const 2))
  · exact contDiff_const.mul (Real.contDiff_sin.comp (contDiff_id.div_const 2))
  · exact contDiff_const

theorem norm_deriv_γw (s : ℝ) : ‖deriv γw s‖ = 1 := by
  rw [deriv_γw]
  apply norm_vec3_eq zero_le_one
  nlinarith [Real.sin_sq_add_cos_sq (s / 2)]

theorem hasConstantFrenetData_γw {P : ℝ} (hP : 0 < P) (hper : Function.Periodic γw P) :
    HasConstantFrenetData γw P (1 / 2) 0 :=
  ⟨hP, hper, contDiff_γw, norm_deriv_γw, by norm_num, curvature_γw, torsion_γw⟩

theorem periodic_γw (n : ℕ) : Function.Periodic γw (n * (4 * Real.pi)) := by
  intro s
  unfold γw
  have h : (s + n * (4 * Real.pi)) / 2 = s / 2 + n * (2 * Real.pi) := by ring
  rw [h, Real.cos_add_nat_mul_two_pi, Real.sin_add_nat_mul_two_pi]

theorem data4 : HasConstantFrenetData γw (4 * Real.pi) (1 / 2) 0 :=
  hasConstantFrenetData_γw (by positivity) (by simpa using periodic_γw 1)

theorem data8 : HasConstantFrenetData γw (8 * Real.pi) (1 / 2) 0 :=
  hasConstantFrenetData_γw (by positivity) (by
    have h := periodic_γw 2
    have h8 : ((2 : ℕ) : ℝ) * (4 * Real.pi) = 8 * Real.pi := by push_cast; ring
    rwa [h8] at h)

theorem injOn_γw : Set.InjOn γw (Set.Ico 0 (4 * Real.pi)) := by
  intro s hs t ht hst
  have h0 := congrArg (fun x : E3 => x 0) hst
  have h1 := congrArg (fun x : E3 => x 1) hst
  simp only [γw] at h0 h1
  simp at h0 h1
  have := eq_of_cos_sin_eq (a := s / 2) (b := t / 2)
    ⟨by linarith [hs.1], by linarith [hs.2]⟩ ⟨by linarith [ht.1], by linarith [ht.2]⟩ h0 h1
  linarith

theorem not_injOn_γw : ¬ Set.InjOn γw (Set.Ico 0 (8 * Real.pi)) := by
  intro hinj
  have hpi := Real.pi_pos
  have heq : γw 0 = γw (4 * Real.pi) := by
    have := periodic_γw 1 0
    simp only [Nat.cast_one, one_mul, zero_add] at this
    exact this.symm
  have := hinj ⟨le_rfl, by positivity⟩ ⟨by positivity, by linarith⟩ heq
  linarith

theorem circle_γw : IsAxisCircle (Set.range γw) 0 (!₂[0, 0, 1] : E3) 2 := by
  obtain ⟨-, ⟨o, e, hcirc, hoe⟩, -⟩ := ClosedFrenetCircle.proof.1 γw _ _ _ data4
  have ho : o = 0 := by
    rw [← (hoe 0).1, normal_γw]
    apply eq_of_coords <;> simp [γw]
  have he : e = (!₂[0, 0, 1] : E3) := by
    rw [← (hoe 0).2, binormal_γw]
  have hr : (1 / 2 : ℝ)⁻¹ = 2 := by norm_num
  rw [ho, he, hr] at hcirc
  exact hcirc

theorem hasDerivAt_ηw (v : ℝ) :
    HasDerivAt ηw (!₂[-2 * Real.sin v, -2 * Real.cos v, 0] : E3) v := by
  have h0 : HasDerivAt (fun v => 2 * Real.cos v) (-2 * Real.sin v) v := by
    convert (Real.hasDerivAt_cos v).const_mul 2 using 1
    ring
  have h1 : HasDerivAt (fun v => -2 * Real.sin v) (-2 * Real.cos v) v :=
    (Real.hasDerivAt_sin v).const_mul (-2)
  exact hasDerivAt_vec3 h0 h1 (hasDerivAt_const v 0)

theorem norm_deriv_ηw (v : ℝ) : ‖deriv ηw v‖ = 2 := by
  rw [(hasDerivAt_ηw v).deriv]
  apply norm_vec3_eq (by norm_num)
  nlinarith [Real.sin_sq_add_cos_sq v]

theorem ηw_eq (v : ℝ) : ηw v = γw (-2 * v) := by
  unfold ηw γw
  have h : -2 * v / 2 = -v := by ring
  rw [h, Real.cos_neg, Real.sin_neg]
  apply eq_of_coords <;> simp

theorem range_ηw : Set.range ηw = Set.range γw := by
  ext x
  constructor
  · rintro ⟨v, rfl⟩
    exact ⟨-2 * v, (ηw_eq v).symm⟩
  · rintro ⟨s, rfl⟩
    refine ⟨-s / 2, ?_⟩
    rw [ηw_eq]
    congr 1
    ring

theorem injOn_ηw : Set.InjOn ηw (Set.Ico 0 (2 * Real.pi)) := by
  intro v hv w hw hvw
  have h0 := congrArg (fun x : E3 => x 0) hvw
  have h1 := congrArg (fun x : E3 => x 1) hvw
  simp only [ηw] at h0 h1
  simp at h0 h1
  exact eq_of_cos_sin_eq hv hw h0 h1

theorem orbit_ηw : IsConstantSpeedOrbit (Set.range γw) Kw ηw 2 := by
  refine ⟨⟨Real.two_pi_pos, ?_, ?_, injOn_ηw, ?_⟩, range_ηw, ?_, norm_deriv_ηw⟩
  · intro v
    unfold ηw
    rw [Real.cos_add_two_pi, Real.sin_add_two_pi]
  · unfold ηw
    apply contDiff_vec3
    · exact contDiff_const.mul Real.contDiff_cos
    · exact contDiff_const.mul Real.contDiff_sin
    · exact contDiff_const
  · intro v h0
    have := norm_deriv_ηw v
    rw [h0, norm_zero] at this
    norm_num at this
  · intro v
    rw [(hasDerivAt_ηw v).deriv]
    unfold Kw ηw
    apply eq_of_coords <;> simp

end ClosedFrenetCircleWitness

end QS

open QS.ClosedFrenetCircleWitness in
public theorem QS.ClosedFrenetCircle_witness.proof : QS.ClosedFrenetCircle_witness := by
  unfold QS.ClosedFrenetCircle_witness
  exact ⟨data4, injOn_γw, data8, not_injOn_γw, circle_γw, orbit_ηw⟩
