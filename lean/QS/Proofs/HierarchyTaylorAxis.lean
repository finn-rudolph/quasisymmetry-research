module

public import QS.Proofs.HierarchyTaylorEquations
public import QS.Proofs.HierarchyAffineFibre
public import QS.Proofs.HierarchyAxisDerivation
public import QS.Proofs.HierarchyQuadraticProfile
public import QS.Proofs.LevelCoefficients
import QS.Proofs.N_witness_lemmas

/-! Initial coefficients and differentiated identities used to solve the hierarchy at
a point of a vacuum arc. A single open parameter neighbourhood supports all identities. -/

@[expose] public section

namespace QS.Hierarchy

open BishopTube DirectionalJets
open scoped ContDiff ComplexConjugate Topology

abbrev AxisSeries := Quantity → Formula.Series
abbrev AxisLetters := ℝ → ℕ → ℂ

structure TaylorAxis (J : AxisSeries) (x : AxisLetters) (I : Set ℝ) : Prop where
  isOpen : IsOpen I
  equation : ∀ s ∈ I, ∀ e : Equation, ∀ i j : ℕ, e.lhs.valid (i+j) → e.rhs.valid (i+j) →
    e.lhs.coeff J i j s = e.rhs.coeff J i j s
  rate : ∀ s ∈ I, ∀ p : Quadratic.P, HasDerivAt (fun t => p.value (x t)) ((Quadratic.D p).value (x s)) s
  curvature : ∀ s ∈ I, x s 1 ≠ 0 ∧ x s 2 ≠ 0 ∧ x s 3 = (x s 1)⁻¹ ∧ x s 4 = (x s 2)⁻¹
  bar : ∀ s ∈ I, ∀ v i j, conj (J v i j s) = J v j i s
  scale : ∀ s ∈ I, ∀ i j, J .scale i j s = if i+j=0 then 1 else if i=0 ∧ j=1 then -(x s 1)/2 else
    if i=1 ∧ j=0 then -(x s 2)/2 else 0
  kx : ∀ s ∈ I, ∀ i j, J .kx i j s = if i+j=0 then (x s 1 + x s 2)/2 else 0
  ky : ∀ s ∈ I, ∀ i j, J .ky i j s = if i+j=0 then (x s 1 - x s 2)/(2*Complex.I) else 0
  potential : ∀ s ∈ I, J .potential 0 1 s = 0 ∧ J .potential 1 0 s = 0 ∧
    J .potential 1 1 s = 0 ∧ J .potential 0 2 s = x s 20 / 2 ∧ J .potential 2 0 s = x s 21 / 2
  tangent : ∀ s ∈ I, J .tangent 0 0 s = 1
  onAxis : ∀ s ∈ I, J .F 0 0 s = 1 ∧ J .G 0 0 s = 0 ∧ J .F 0 1 s = x s 1 ∧
    J .F 1 0 s = x s 2 ∧ J .G 0 1 s = x s 5 ∧ J .G 1 0 s = x s 6
  pureW : ∀ s ∈ I, J .W 0 1 s = 2 * Complex.I * (Quadratic.delta false).value (x s) *
    (Quadratic.omF * Quadratic.K false + Quadratic.omG * Quadratic.g false).value (x s)
  realLetters : ∀ s ∈ I, x s 2 = conj (x s 1) ∧ x s 6 = conj (x s 5) ∧ x s 21 = conj (x s 20) ∧
    conj (x s 7) = x s 7 ∧ conj (x s 11) = x s 11 ∧ conj (x s 12) = x s 12

theorem physicalTaylorAxis {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : ℝ × ℝ → ℝ} {a b : ℝ}
    (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w) (hK : ∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0)
    (lv : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b))
    (hS : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 = 0)
    {U : Set Sheet} (hU : IsOpen U) {χ : E3 → ℝ} (eqs : Equations B σ e₁ e₂ U χ) :
    TaylorAxis (Formula.actual (Equation.functions B σ e₁ e₂ χ)) (axisJets B σ e₁ e₂ (profileConstants h w))
      (Set.Ioo a b ∩ ((fun r : ℝ => (r,(0:ℝ × ℝ))) ⁻¹' U)) := by
  let J := Formula.actual (Equation.functions B σ e₁ e₂ χ)
  let x := axisJets B σ e₁ e₂ (profileConstants h w)
  have bar (q : Quantity) (i j : ℕ) (s : ℝ) : conj (J q i j s) = J q j i s := conj_taylorCoeff _ i j
  have c00 (f : Sheet → ℝ) (s : ℝ) : cf f s 0 0 = (f (s,0) : ℂ) := by simp [cf,taylorCoeff,partialFG_zero_zero]
  refine ⟨isOpen_Ioo.inter (hU.preimage (continuous_id.prodMk continuous_const)),fun _ hs e i j hl hr =>
      Equation.coefficients hU eqs hs.2 e hl hr,fun _ hs p => Quadratic.axis_hasDerivAt hv hf hp lv hs.1 (hK _ hs.1) p,
    fun _ hs => ⟨hK _ hs.1,(map_ne_zero _).mpr (hK _ hs.1),rfl,rfl⟩,
    fun s _ q i j => bar q i j s, fun s _ i j => cf_scale σ e₁ e₂ s i j,?_,?_,?_,?_,?_,
    fun s hs => Quadratic.pure_W hv hf hp lv hs.1 (hS s hs.1),?_⟩
  · intro s _ i j
    rw [Formula.actual,Equation.functions,cf_const_fibre (fun r => (complexCurvature σ e₁ e₂ r).re)]
    split <;> try rfl
    apply Complex.ext <;> simp [axisJets,jetVal,Complex.div_ofNat_re,Complex.div_ofNat_im] <;> ring
  · intro s _ i j
    rw [Formula.actual,Equation.functions,cf_const_fibre (fun r => (complexCurvature σ e₁ e₂ r).im)]
    split <;> try rfl
    apply (eq_div_iff (mul_ne_zero (by norm_num) Complex.I_ne_zero)).mpr
    apply Complex.ext <;> simp [axisJets,jetVal,Complex.mul_re,Complex.mul_im] <;> ring
  · intro s hs
    have he := (hv.arc.hasDerivAt s hs.1).deriv
    have h₂ : inner ℝ (e₂ s) (deriv σ s) = 0 := by
      rw [hf.e₂_eq s hs.1]
      simp [NWitness.inner_eq,NWitness.cross_eq]
      ring
    obtain ⟨_,gx,gy⟩ := eqs.gradient (s,0) hs.2
    obtain ⟨_,cx,cy⟩ := BishopTube.dirs hU eqs.smoothPotential hs.2
    have h01 : J .potential 0 1 s = 0 := by
      change taylorCoeff (fun y => pull σ e₁ e₂ χ (s,y)) 0 1 = 0
      rw [ProfileJet.Fibre.taylor01,←cx,←cy,gx,gy]
      simp [xFlux,yFlux,normalFlux,tube,←he,h₂,← real_inner_comm (e₁ s),hf.inner_T_e₁ s hs.1]
    obtain ⟨h02,h11⟩ := potential_quadratic hv hf isOpen_Ioo hU eqs hs.1 hs.2
    have hq : J .potential 0 2 s = x s 20 / 2 := by
      apply (eq_div_iff (by norm_num)).mpr
      exact mul_comm .. |>.trans h02
    refine ⟨h01,(bar .potential 0 1 s).symm.trans (by simp [h01]),h11,hq,?_⟩
    change J .potential 2 0 s = x s 21 / 2
    rw [← bar .potential 0 2 s,hq,map_div₀,map_ofNat]
    rfl
  · intro s hs
    rw [Formula.actual,c00]
    simp [Equation.functions,tFlux,flux,tube,← (hv.arc.hasDerivAt s hs.1).deriv,hf.unitSpeed s hs.1]
  · intro s hs
    obtain ⟨f₁,f₂,g₁,g₂⟩ := Quadratic.linear_FG hv hf hs.1
    refine ⟨?_,?_,f₁,f₂,g₁,g₂⟩
    · rw [Formula.actual,c00]; simp [Equation.functions,pull,tube,hv.fieldF_axis hs.1]
    · rw [Formula.actual,c00]; simp [Equation.functions,pull,tube,hv.fieldG_axis isOpen_Ioo hs.1]
  · intro s _
    simp [axisJets,jetVal,profileConstants]

end QS.Hierarchy
