module

public import QS.Proofs.N_witness_lemmas
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! An elementary helical vacuum potential on the half-space x > 0. In cylindrical
coordinates the potential is p θ + q z + pq (q θ − p z) log r. Both factors in
the product are harmonic and their gradients are orthogonal. We verify the field
equations directly by differentiating its Cartesian components. -/

@[expose] public section

namespace QS.QZeroHelix

open NWitness
open scoped ContDiff

noncomputable section

def p : ℝ := 3/5
def q : ℝ := 4/5

def domain : Set E3 := {x | 0 < x 0}

theorem open_domain : IsOpen domain := isOpen_lt continuous_const (EuclideanSpace.proj (𝕜 := ℝ) 0).continuous

def radiusSq (x : E3) := x 0 ^ 2 + x 1 ^ 2
def angle (x : E3) := Real.arctan (x 1 / x 0)
def logRadius (x : E3) := Real.log (radiusSq x)*(1/2)

def radial (x : E3) := p*q*(q*angle x - p*x 2)
def angular (x : E3) := p + p*q^2*logRadius x
def vertical (x : E3) := q - p^2*q*logRadius x

def field (x : E3) : E3 :=
  !₂[(radial x*x 0 - angular x*x 1)/radiusSq x,
     (radial x*x 1 + angular x*x 0)/radiusSq x, vertical x]

def screw (x : E3) : E3 := !₂[-p*x 1, p*x 0, q]

theorem radius_ne {x : E3} (hx : x ∈ domain) : radiusSq x ≠ 0 := by
  have h0 : 0 < x 0 := hx
  unfold radiusSq
  positivity

theorem smooth_field : ContDiffOn ℝ ∞ field domain := by
  have h0 (x) (hx : x ∈ domain) : x 0 ≠ 0 := ne_of_gt hx
  have hr : ContDiffOn ℝ ∞ radiusSq domain := by unfold radiusSq; fun_prop
  have ha : ContDiffOn ℝ ∞ angle domain := by
    apply Real.contDiff_arctan.comp_contDiffOn
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun x : E3 => x 1) domain).div (by fun_prop) h0
  have hl : ContDiffOn ℝ ∞ logRadius domain := (hr.log (fun _ hx => radius_ne hx)).mul contDiffOn_const
  have hR : ContDiffOn ℝ ∞ radial domain := by unfold radial; fun_prop
  have hA : ContDiffOn ℝ ∞ angular domain := by unfold angular; fun_prop
  have hV : ContDiffOn ℝ ∞ vertical domain := by unfold vertical; fun_prop
  apply contDiffOn_euclidean.2
  intro i
  fin_cases i
  · exact ((hR.mul (by fun_prop)).sub (hA.mul (by fun_prop))).div hr (fun _ hx => radius_ne hx)
  · exact ((hR.mul (by fun_prop)).add (hA.mul (by fun_prop))).div hr (fun _ hx => radius_ne hx)
  · exact hV

theorem smooth_screw : ContDiff ℝ ∞ screw := by
  apply contDiff_euclidean.2
  intro i
  fin_cases i <;> simp [screw] <;> fun_prop

def radialDiff (x v : E3) := (x 0*v 0 + x 1*v 1)/radiusSq x
def angleDiff (x v : E3) := (x 0*v 1 - x 1*v 0)/radiusSq x

theorem field_deriv {x : E3} (hx : x ∈ domain) (v : E3) :
    let dr := p*q*(q*angleDiff x v - p*v 2)
    let da := p*q^2*radialDiff x v
    fderiv ℝ field x v =
      !₂[(dr*x 0 + radial x*v 0 - da*x 1 - angular x*v 1)/radiusSq x - 2*radialDiff x v*field x 0,
         (dr*x 1 + radial x*v 1 + da*x 0 + angular x*v 0)/radiusSq x - 2*radialDiff x v*field x 1,
         -(p^2*q)*radialDiff x v] := by
  have h0 : x 0 ≠ 0 := ne_of_gt hx
  have hn := radius_ne hx
  have dρ : HasFDerivAt radiusSq _ x := ((hasFDerivAt_coord x 0).pow 2).add ((hasFDerivAt_coord x 1).pow 2)
  have dθ : HasFDerivAt angle _ x := (Real.hasDerivAt_arctan _).comp_hasFDerivAt x
    (hasFDerivAt_div (hasFDerivAt_coord x 1) (hasFDerivAt_coord x 0) h0)
  have dL : HasFDerivAt logRadius _ x := ((Real.hasDerivAt_log hn).comp_hasFDerivAt x dρ).mul_const (1/2)
  have vr : fderiv ℝ radiusSq x v = 2*(x 0*v 0+x 1*v 1) := by rw [dρ.fderiv]; simp; ring
  have vθ : fderiv ℝ angle x v = angleDiff x v := by
    rw [dθ.fderiv]
    simp [angleDiff,radiusSq]
    field_simp [h0]
  have vL : fderiv ℝ logRadius x v = radialDiff x v := by
    rw [dL.fderiv]
    simp [radialDiff]
    field_simp [hn]
  have dR : HasFDerivAt radial _ x :=
    ((dθ.differentiableAt.hasFDerivAt.const_mul q).sub ((hasFDerivAt_coord x 2).const_mul p)).const_mul (p*q)
  have dA : HasFDerivAt angular _ x := (dL.differentiableAt.hasFDerivAt.const_mul (p*q^2)).const_add p
  have dV : HasFDerivAt vertical _ x := (dL.differentiableAt.hasFDerivAt.const_mul (p^2*q)).const_sub q
  have d₀ : HasFDerivAt (fun y => field y 0) _ x :=
    hasFDerivAt_div ((dR.mul (hasFDerivAt_coord x 0)).sub (dA.mul (hasFDerivAt_coord x 1)))
      dρ.differentiableAt.hasFDerivAt hn
  have d₁ : HasFDerivAt (fun y => field y 1) _ x :=
    hasFDerivAt_div ((dR.mul (hasFDerivAt_coord x 1)).add (dA.mul (hasFDerivAt_coord x 0)))
      dρ.differentiableAt.hasFDerivAt hn
  rw [fderiv_of_components d₀ d₁ dV v]
  ext i
  fin_cases i <;> simp [vθ, vL, vr, field, radialDiff] <;> field_simp [hn] <;> ring

theorem screw_deriv (x v : E3) : fderiv ℝ screw x v = !₂[-p*v 1, p*v 0, 0] := by
  have h0 := (hasFDerivAt_coord x 1).const_mul (-p)
  have h1 := (hasFDerivAt_coord x 0).const_mul p
  rw [fderiv_of_components (F := screw) h0 h1 (hasFDerivAt_const q x) v]
  simp

theorem curl_field {x : E3} (hx : x ∈ domain) : curl field x = 0 := by
  have hn := radius_ne hx
  ext i
  fin_cases i <;> simp [curl,partialDeriv,field_deriv hx,field,angleDiff,radialDiff] <;>
    field_simp [hn] <;> unfold radiusSq <;> ring

theorem div_field {x : E3} (hx : x ∈ domain) : divergence field x = 0 := by
  have hn := radius_ne hx
  simp [divergence,partialDeriv,field_deriv hx,field,angleDiff,radialDiff,Fin.sum_univ_three]
  field_simp [hn]
  unfold radiusSq
  ring

theorem div_screw (x : E3) : divergence screw x = 0 := by
  simp [divergence,partialDeriv,screw_deriv,Fin.sum_univ_three]

theorem bracket {x : E3} (hx : x ∈ domain) : VectorField.lieBracket ℝ screw field x = 0 := by
  have hn := radius_ne hx
  rw [VectorField.lieBracket, field_deriv hx, screw_deriv]
  ext i
  fin_cases i <;> simp [field,screw,angleDiff,radialDiff] <;> field_simp [hn] <;> unfold radiusSq <;> ring_nf
  simp

theorem inner_one {x : E3} (hx : x ∈ domain) : inner ℝ (screw x) (field x) = 1 := by
  have hn := radius_ne hx
  simp [inner_eq,field,screw,angular,vertical]
  field_simp [hn]
  unfold radiusSq p q
  ring

end
end QS.QZeroHelix
