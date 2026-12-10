module

public import QS.Proofs.QZeroHelicalField
public import QS.Defs.AxisData
import QS.Proofs.N_defs
import Mathlib.Analysis.Calculus.FDeriv.WithLp
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The field line is the unit-radius circular helix of angular speed 3/5 and
vertical speed 4/5. We reparametrize its part over x>0 by ℝ for the pair, and
keep the arclength parametrization for the framed arc. -/

@[expose] public section

namespace QS.QZeroHelix

open NWitness Set Real
open scoped ContDiff

noncomputable section

def axis (s : ℝ) : E3 := !₂[cos (p*s), sin (p*s), q*s]
def tangent (s : ℝ) : E3 := !₂[-p*sin (p*s), p*cos (p*s), q]
def outward (s : ℝ) : E3 := !₂[cos (p*s), sin (p*s), 0]
def time (t : ℝ) : ℝ := arctan t / p
def curve (t : ℝ) : E3 := axis (time t)
def chart : Set ℝ := {s | p*s ∈ Ioo (-(π/2)) (π/2)}

theorem time_chart (t : ℝ) : time t ∈ chart := by
  change p*(arctan t/p) ∈ Ioo (-(π/2)) (π/2)
  rw [show p*(arctan t/p) = arctan t by field_simp [show p ≠ 0 by norm_num [p]]]
  exact ⟨neg_pi_div_two_lt_arctan _, arctan_lt_pi_div_two _⟩

theorem time_covers {s : ℝ} (hs : s ∈ chart) : axis s ∈ range curve := by
  refine ⟨tan (p*s), ?_⟩
  rw [curve,time,arctan_tan hs.1 hs.2, mul_div_cancel_left₀ _ (by norm_num [p] : p ≠ 0)]

theorem axis_mem {s : ℝ} (hs : s ∈ chart) : axis s ∈ domain := Real.cos_pos_of_mem_Ioo hs

theorem smooth_axis : ContDiff ℝ ∞ axis := by
  apply contDiff_euclidean.2
  intro i
  fin_cases i <;> simp [axis] <;> fun_prop

theorem axis_deriv (s : ℝ) : HasDerivAt axis (tangent s) s := by
  have h : HasDerivAt (fun r : ℝ => ![cos (p*r), sin (p*r), q*r]) ![-p*sin (p*s),p*cos (p*s),q] s := by
    rw [hasDerivAt_pi]
    have hps := (hasDerivAt_id s).const_mul p
    intro i
    fin_cases i
    · simpa [mul_comm] using hps.cos
    · simpa [mul_comm] using hps.sin
    · simpa using (hasDerivAt_id s).const_mul q
  exact (PiLp.hasFDerivAt_toLp (𝕜 := ℝ) 2 _).comp_hasDerivAt s h

theorem tangent_deriv (s : ℝ) : HasDerivAt tangent (-(p^2) • outward s) s := by
  have h : HasDerivAt (fun r : ℝ => ![-p*sin (p*r),p*cos (p*r),q])
      ![-(p^2)*cos (p*s),-(p^2)*sin (p*s),0] s := by
    rw [hasDerivAt_pi]
    have hps := (hasDerivAt_id s).const_mul p
    intro i
    fin_cases i
    · convert hps.sin.const_mul (-p) using 1 <;> simp
      ring
    · convert hps.cos.const_mul p using 1 <;> simp
      ring
    · exact hasDerivAt_const s q
  have hd := (PiLp.hasFDerivAt_toLp (𝕜 := ℝ) 2 _).comp_hasDerivAt s h
  convert hd using 1
  · funext r
    ext i
    fin_cases i <;> simp [tangent]
  · ext i
    fin_cases i <;> simp [outward]

theorem norm_tangent (s : ℝ) : ‖tangent s‖ = 1 := by
  have h : inner ℝ (tangent s) (tangent s) = 1 := by
    rw [inner_eq]
    simp [tangent,p,q]
    linear_combination (9/25 : ℝ) * Real.sin_sq_add_cos_sq (3/5*s)
  rw [real_inner_self_eq_norm_sq] at h
  nlinarith [norm_nonneg (tangent s)]

theorem acceleration_ne_zero (s : ℝ) : deriv (deriv axis) s ≠ 0 := by
  rw [show deriv axis = tangent from funext fun r => (axis_deriv r).deriv, (tangent_deriv s).deriv]
  intro hz
  have hc := congrArg (fun v : E3 => v 0) hz
  have hs := congrArg (fun v : E3 => v 1) hz
  norm_num [outward,p] at hc hs
  have e := Real.cos_sq_add_sin_sq (3/5*s)
  rw [hc,hs] at e
  norm_num at e

theorem radius_axis (s : ℝ) : radiusSq (axis s) = 1 := by simp [radiusSq,axis]
theorem angle_axis {s : ℝ} (hs : s ∈ chart) : angle (axis s) = p*s := by
  change arctan (sin (p*s) / cos (p*s)) = p*s
  rw [← Real.tan_eq_sin_div_cos]
  exact Real.arctan_tan hs.1 hs.2

theorem radial_axis {s : ℝ} (hs : s ∈ chart) : radial (axis s) = 0 := by
  rw [radial, angle_axis hs]
  change p*q*(q*(p*s)-p*(q*s)) = 0
  ring

theorem angular_axis (s : ℝ) : angular (axis s) = p := by simp [angular,logRadius,radius_axis]
theorem vertical_axis (s : ℝ) : vertical (axis s) = q := by simp [vertical,logRadius,radius_axis]

theorem field_axis {s : ℝ} (hs : s ∈ chart) : field (axis s) = tangent s := by
  ext i
  simp only [field, radial_axis hs, angular_axis, vertical_axis, radius_axis]
  fin_cases i <;> simp [axis, tangent]

theorem screw_axis (s : ℝ) : screw (axis s) = tangent s := rfl

theorem pair : IsPair ∞ curve domain field screw where
  one_le := by simp
  isOpen := open_domain
  curve_subset := by rintro _ ⟨t,rfl⟩; exact axis_mem (time_chart t)
  contDiffOn_B := smooth_field
  contDiffOn_u := smooth_screw.contDiffOn.of_le (by simp)
  curl_B := fun _ hx => curl_field hx
  div_B := fun _ hx => div_field hx
  div_u := fun x _ => div_screw x
  bracket := fun _ hx => bracket hx
  inner_eq_one := fun _ hx => inner_one hx
  B_ne_zero := fun t => by
    rw [curve,field_axis (time_chart t), ← norm_ne_zero_iff, norm_tangent]
    norm_num
  B_tangent := fun t => by
    have dt : HasDerivAt time ((1/(1+t^2))/p) t := (Real.hasDerivAt_arctan t).div_const p
    have dg : HasDerivAt curve (((1/(1+t^2))/p) • tangent (time t)) t := (axis_deriv _).scomp t dt
    have nonzero : (1/(1+t^2))/p ≠ 0 := by unfold p; positivity
    apply (mem_tangentLine_iff _ _ _).mpr
    refine ⟨((1/(1+t^2))/p)⁻¹, ?_⟩
    rw [dg.deriv, smul_smul, inv_mul_cancel₀ nonzero, one_smul, curve, field_axis (time_chart t)]
  u_parallel := fun t => by
    rw [curve, screw_axis, field_axis (time_chart t)]
    exact Submodule.mem_span_singleton_self _

theorem arc : IsAxisArc curve field axis chart where
  mem_range := fun _ hs => time_covers hs
  hasDerivAt := fun s hs => (field_axis hs) ▸ axis_deriv s
  norm_B := fun s hs => (field_axis hs) ▸ norm_tangent s

/-- On the axis DB is the symmetric tensor −p²(n⊗T+T⊗n), with n pointing radially outward.
In particular its entire restriction as a bilinear form to the normal plane vanishes. -/
theorem field_deriv_axis {s : ℝ} (hs : s ∈ chart) (v : E3) :
    fderiv ℝ field (axis s) v =
      (-(p^2)*inner ℝ (outward s) v) • tangent s + (-(p^2)*inner ℝ (tangent s) v) • outward s := by
  rw [field_deriv (axis_mem hs)]
  simp only [radial_axis hs, angular_axis, radius_axis, field_axis hs, radialDiff, angleDiff, inner_eq]
  ext i
  fin_cases i <;> simp [axis,outward,tangent,p,q]
  · linear_combination (3/5*v 1) * Real.cos_sq_add_sin_sq (3/5*s)
  · linear_combination (-3/5*v 0) * Real.cos_sq_add_sin_sq (3/5*s)
  · ring

end
end QS.QZeroHelix
