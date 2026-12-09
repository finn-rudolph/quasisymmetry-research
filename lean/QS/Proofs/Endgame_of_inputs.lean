module

public import QS.Statements.NOfInputs
public import QS.Proofs.Constancy_of_inputs
public import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Normed.Group.Bounded
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.Deriv.Star
import Mathlib.Topology.LocallyConstant.Basic
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Module

/-! The endgame, `swarm/M156/composition.tex` §4 (Lemma `lem:riccati`) and §6 (Prop. `prop:end`), from `QS.Level2`
and the constancy of `t`, `a`, `c`; and `QS.N` from the four statements `QS.Level2`, `QS.Bridge`, `QS.QZero`,
`QS.TStar4` and one explicit statement of the top layer (the field step and the flow box of M156 §§2-3, with the
arclength parametrization and the frame). The lemmas test that the statements fit together as the proof of
`QS.NOfInputs` needs (`swarm/M171/result.md` §7); they are used by no statement. -/

@[expose] public section

namespace QS

open TStar

open NWitness (inner_eq cross_eq)

open scoped ContDiff ComplexConjugate Topology

noncomputable section

theorem inner_cross_self_left (T e : E3) : inner ℝ T (cross T e) = 0 := by
  rw [cross_eq, inner_eq]
  simp
  ring

/-- Expansion in a positively oriented orthonormal frame `(T, e, T × e)`. -/
theorem eq_frame_expansion {T e : E3} (hT : ‖T‖ = 1) (he : ‖e‖ = 1) (hTe : inner ℝ T e = 0) (v : E3) :
    v = inner ℝ v T • T + inner ℝ v e • e + inner ℝ v (cross T e) • cross T e := by
  have hTT : T 0 * T 0 + T 1 * T 1 + T 2 * T 2 = 1 := by
    rw [← inner_eq, real_inner_self_eq_norm_sq, hT, one_pow]
  have hee : e 0 * e 0 + e 1 * e 1 + e 2 * e 2 = 1 := by
    rw [← inner_eq, real_inner_self_eq_norm_sq, he, one_pow]
  have hTe' : T 0 * e 0 + T 1 * e 1 + T 2 * e 2 = 0 := by
    rw [← inner_eq]
    exact hTe
  have i_TT : inner ℝ T T = 1 := by rw [real_inner_self_eq_norm_sq, hT, one_pow]
  have i_ee : inner ℝ e e = 1 := by rw [real_inner_self_eq_norm_sq, he, one_pow]
  have i_eT : inner ℝ e T = 0 := by rw [real_inner_comm]; exact hTe
  have i_Tm : inner ℝ T (cross T e) = 0 := inner_cross_self_left T e
  have i_mT : inner ℝ (cross T e) T = 0 := by rw [real_inner_comm]; exact i_Tm
  have i_em : inner ℝ e (cross T e) = 0 := by
    rw [cross_eq, inner_eq]
    simp
    ring
  have i_me : inner ℝ (cross T e) e = 0 := by rw [real_inner_comm]; exact i_em
  have i_mm : inner ℝ (cross T e) (cross T e) = 1 := by
    rw [cross_eq, inner_eq]
    simp
    linear_combination (e 0 * e 0 + e 1 * e 1 + e 2 * e 2) * hTT + hee
      - (T 0 * e 0 + T 1 * e 1 + T 2 * e 2) * hTe'
  have hon : Orthonormal ℝ ![T, e, cross T e] := by
    rw [orthonormal_iff_ite]
    intro i j
    fin_cases i <;> fin_cases j
    exacts [i_TT, hTe, i_Tm, i_eT, i_ee, i_em, i_mT, i_me, i_mm]
  have hsp : ⊤ ≤ Submodule.span ℝ (Set.range ![T, e, cross T e]) := by
    have h := (basisOfOrthonormalOfCardEqFinrank hon (by simp)).span_eq
    rw [coe_basisOfOrthonormalOfCardEqFinrank] at h
    exact h.ge
  have h := (OrthonormalBasis.mk hon hsp).sum_repr' v
  simp only [OrthonormalBasis.coe_mk, Fin.sum_univ_three] at h
  simp at h
  rw [real_inner_comm v T, real_inner_comm v e, real_inner_comm v (cross T e)] at h
  exact h.symm

variable {σ e₁ e₂ : ℝ → E3}

/-- The facts of a parallel frame on all of `ℝ`: `σ' = T`, `T` differentiable, `⟨T, T⟩ = 1`, `⟨T, e₂⟩ = 0`, and
`T' = κ₁ e₁ + κ₂ e₂`. -/
theorem IsBishopFrameOn.deriv_T_eq (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ) (s : ℝ) :
    deriv (deriv σ) s = inner ℝ (deriv (deriv σ) s) (e₁ s) • e₁ s + inner ℝ (deriv (deriv σ) s) (e₂ s) • e₂ s := by
  have hT : ∀ r, HasDerivAt (deriv σ) (deriv (deriv σ) r) r := fun r =>
    (hframe.differentiableAt_T r trivial).hasDerivAt
  have hTT : ∀ r, inner ℝ (deriv σ r) (deriv σ r) = 1 := fun r => by
    rw [real_inner_self_eq_norm_sq, hframe.unitSpeed r trivial, one_pow]
  have hfun : (fun r => inner ℝ (deriv σ r) (deriv σ r)) = fun _ => (1 : ℝ) := funext hTT
  have h0 : inner ℝ (deriv σ s) (deriv (deriv σ) s) + inner ℝ (deriv (deriv σ) s) (deriv σ s) = 0 := by
    have h := (hT s).inner ℝ (hT s)
    rw [hfun] at h
    exact h.unique (hasDerivAt_const s (1 : ℝ))
  have h1 : inner ℝ (deriv (deriv σ) s) (deriv σ s) = 0 := by
    rw [real_inner_comm (deriv (deriv σ) s) (deriv σ s)] at h0
    linarith
  have h := eq_frame_expansion (hframe.unitSpeed s trivial) (hframe.norm_e₁ s trivial)
    (hframe.inner_T_e₁ s trivial) (deriv (deriv σ) s)
  rw [h1, zero_smul, zero_add, ← hframe.e₂_eq s trivial] at h
  exact h

/-- A bounded arclength curve with a parallel frame in which `K' = iτK`, with a real constant `τ`, has `τ = 0`
(M156 Prop. `prop:end`: the vector `V = τ T + κ m = τ T + κ₁ e₂ - κ₂ e₁` is constant, and `⟨σ, V⟩' = τ`). -/
theorem tau_eq_zero_of_isBounded (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ)
    (hbdd : Bornology.IsBounded (Set.range σ)) {τ : ℝ}
    (hK : ∀ s, HasDerivAt (complexCurvature σ e₁ e₂) (τ * Complex.I * complexCurvature σ e₁ e₂ s) s) :
    τ = 0 := by
  set k₁ : ℝ → ℝ := fun s => inner ℝ (deriv (deriv σ) s) (e₁ s) with hk₁
  set k₂ : ℝ → ℝ := fun s => inner ℝ (deriv (deriv σ) s) (e₂ s) with hk₂
  have hσ : ∀ s, HasDerivAt σ (deriv σ s) s := fun s =>
    (differentiableAt_of_deriv_ne_zero (fun h0 => by
      have h := hframe.unitSpeed s trivial
      rw [h0, norm_zero] at h
      exact zero_ne_one h)).hasDerivAt
  have hT : ∀ s, HasDerivAt (deriv σ) (deriv (deriv σ) s) s := fun s =>
    (hframe.differentiableAt_T s trivial).hasDerivAt
  have hTT : ∀ s, inner ℝ (deriv σ s) (deriv σ s) = 1 := fun s => by
    rw [real_inner_self_eq_norm_sq, hframe.unitSpeed s trivial, one_pow]
  have hTe₂ : ∀ s, inner ℝ (deriv σ s) (e₂ s) = 0 := fun s => by
    rw [hframe.e₂_eq s trivial]
    exact inner_cross_self_left _ _
  have hk₁' : ∀ s, HasDerivAt k₁ (-(τ * k₂ s)) s := fun s => by
    have h := Complex.reCLM.hasFDerivAt.comp_hasDerivAt s (hK s)
    have e : (Complex.reCLM ∘ complexCurvature σ e₁ e₂) = k₁ := rfl
    rw [e] at h
    convert h using 1
    simp [complexCurvature, hk₂]
  have hk₂' : ∀ s, HasDerivAt k₂ (τ * k₁ s) s := fun s => by
    have h := Complex.imCLM.hasFDerivAt.comp_hasDerivAt s (hK s)
    have e : (Complex.imCLM ∘ complexCurvature σ e₁ e₂) = k₂ := rfl
    rw [e] at h
    convert h using 1
    simp [complexCurvature, hk₁]
  set V : ℝ → E3 := fun s => τ • deriv σ s + k₁ s • e₂ s - k₂ s • e₁ s with hV
  have key : ∀ (T f₁ f₂ T' : E3) (c₁ c₂ : ℝ), T' = c₁ • f₁ + c₂ • f₂ →
      τ • T' + (c₁ • (-c₂ • T) + (-(τ * c₂)) • f₂) - (c₂ • (-c₁ • T) + (τ * c₁) • f₁) = 0 := by
    intro T f₁ f₂ T' c₁ c₂ h
    subst h
    module
  have hV' : ∀ s, HasDerivAt V 0 s := fun s => by
    have h := (((hT s).const_smul τ).add ((hk₁' s).smul (hframe.hasDerivAt_e₂ s trivial))).sub
      ((hk₂' s).smul (hframe.hasDerivAt_e₁ s trivial))
    have e := key (deriv σ s) (e₁ s) (e₂ s) (deriv (deriv σ) s) (k₁ s) (k₂ s) (hframe.deriv_T_eq s)
    rw [← e]
    exact h
  have hVc : ∀ s, V s = V 0 := fun s =>
    is_const_of_deriv_eq_zero (fun r => (hV' r).differentiableAt) (fun r => (hV' r).deriv) s 0
  have hTV : ∀ s, inner ℝ (deriv σ s) (V s) = τ := fun s => by
    simp only [hV, inner_add_right, inner_sub_right, inner_smul_right, hTT s, hTe₂ s,
      hframe.inner_T_e₁ s trivial]
    ring
  have hf' : ∀ s, HasDerivAt (fun r => inner ℝ (σ r) (V r) - τ * r) 0 s := fun s => by
    have h := ((hσ s).inner ℝ (hV' s)).sub ((hasDerivAt_id s).const_mul τ)
    rw [inner_zero_right, zero_add, hTV s, mul_one, sub_self] at h
    exact h
  have hfc : ∀ s, inner ℝ (σ s) (V 0) - τ * s = inner ℝ (σ 0) (V 0) := fun s => by
    have h := is_const_of_deriv_eq_zero (fun r => (hf' r).differentiableAt) (fun r => (hf' r).deriv) s 0
    simp only [mul_zero, sub_zero] at h
    rw [hVc s] at h
    exact h
  obtain ⟨C, hC⟩ := hbdd.exists_norm_le
  have hC' : ∀ s, |inner ℝ (σ s) (V 0)| ≤ C * ‖V 0‖ := fun s =>
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (hC _ (Set.mem_range_self s)) (norm_nonneg _))
  by_contra hτ
  have h1 := hfc ((2 * (C * ‖V 0‖) + 1) / τ)
  rw [mul_div_cancel₀ _ hτ] at h1
  have h2 := abs_le.1 (hC' ((2 * (C * ‖V 0‖) + 1) / τ))
  have h3 := abs_le.1 (hC' 0)
  linarith [h2.1, h2.2, h3.1, h3.2]

/-- The first half of the algebra of the endgame (M156 Lemma `lem:riccati`): if `K ≠ 0`, `K' = g - 2 K̄ Q`, and
`t = 1/(K K̄)`, `a = g/K`, `c = Q K̄/K` are constant, then `K' = iτK` with the real constant `τ = Im(a - 2c)`, and
`a - 2c = iτ`. -/
theorem exists_tau_of_const {K g Q : ℝ → ℂ} {a₀ c₀ : ℂ} (hK : ∀ s, K s ≠ 0)
    (hK' : ∀ s, HasDerivAt K (g s - 2 * conj (K s) * Q s) s)
    (ht : ∀ s, 1 / (K s * conj (K s)) = 1 / (K 0 * conj (K 0))) (ha : ∀ s, g s / K s = a₀)
    (hc : ∀ s, Q s * conj (K s) / K s = c₀) :
    ∃ τ : ℝ, a₀ - 2 * c₀ = τ * Complex.I ∧ ∀ s, HasDerivAt K (τ * Complex.I * K s) s := by
  have ha' : ∀ s, g s = a₀ * K s := fun s => by
    rw [← ha s]
    field_simp [hK s]
  have hc' : ∀ s, conj (K s) * Q s = c₀ * K s := fun s => by
    rw [← hc s]
    field_simp [hK s]
  have hK'' : ∀ s, HasDerivAt K ((a₀ - 2 * c₀) * K s) s := fun s => by
    have e : (a₀ - 2 * c₀) * K s = g s - 2 * conj (K s) * Q s := by
      linear_combination (-1 : ℂ) * ha' s + 2 * hc' s
    rw [e]
    exact hK' s
  have ht' : ∀ s, K s * conj (K s) = K 0 * conj (K 0) := fun s =>
    inv_injective (by simpa only [one_div] using ht s)
  have hconj : ∀ s, HasDerivAt (fun r => conj (K r)) (conj ((a₀ - 2 * c₀) * K s)) s := fun s =>
    (hK'' s).star
  have hfun : (K * fun r => conj (K r)) = fun _ => K 0 * conj (K 0) := funext ht'
  have hre : (a₀ - 2 * c₀) + conj (a₀ - 2 * c₀) = 0 := by
    have h := (hK'' 0).mul (hconj 0)
    rw [hfun] at h
    have h0 := h.unique (hasDerivAt_const (0 : ℝ) (K 0 * conj (K 0)))
    rw [map_mul] at h0
    have hcK : conj (K 0) ≠ 0 := (map_ne_zero _).2 (hK 0)
    have h1 : ((a₀ - 2 * c₀) + conj (a₀ - 2 * c₀)) * (K 0 * conj (K 0)) = 0 := by
      linear_combination h0
    exact (mul_eq_zero.1 h1).resolve_right (mul_ne_zero (hK 0) hcK)
  have hlam : a₀ - 2 * c₀ = ((a₀ - 2 * c₀).im : ℝ) * Complex.I := by
    apply Complex.ext
    · have h := congrArg Complex.re hre
      simp only [Complex.add_re, Complex.conj_re, Complex.zero_re] at h
      simp only [Complex.mul_re, Complex.ofReal_re, Complex.I_re, Complex.ofReal_im, Complex.I_im]
      linarith
    · simp
  refine ⟨(a₀ - 2 * c₀).im, hlam, fun s => ?_⟩
  rw [← hlam]
  exact hK'' s

/-- The second half of the algebra of the endgame (M156 Prop. `prop:end`, the last line): if `K' = 0`, `a = g/K`
and `c = Q K̄/K` are constant with `a = 2c`, and `g' = h_F K - 2 ḡ Q`, `Im(K̄ g) ≠ 0` at one parameter, then
`h_F = |a|²` and `a ≠ 0`. -/
theorem hF_eq_normSq_of_const {K g Q : ℝ → ℂ} {a₀ c₀ hF : ℂ} (hK : ∀ s, K s ≠ 0)
    (hK' : ∀ s, HasDerivAt K 0 s) (ha : ∀ s, g s / K s = a₀) (hc : ∀ s, Q s * conj (K s) / K s = c₀)
    (hac : a₀ - 2 * c₀ = 0) {s : ℝ} (hg' : HasDerivAt g (hF * K s - 2 * conj (g s) * Q s) s)
    (hW : (conj (K s) * g s).im ≠ 0) : hF = (Complex.normSq a₀ : ℝ) ∧ a₀ ≠ 0 := by
  have ha' : ∀ r, g r = a₀ * K r := fun r => by
    rw [← ha r]
    field_simp [hK r]
  have hc' : conj (K s) * Q s = c₀ * K s := by
    rw [← hc s]
    field_simp [hK s]
  have hg0 : HasDerivAt g 0 s := by
    have h := (hK' s).const_mul a₀
    rw [mul_zero] at h
    have e : g = fun r => a₀ * K r := funext ha'
    rw [e]
    exact h
  have h0 := hg'.unique hg0
  rw [ha' s, map_mul] at h0
  have h1 : (hF - conj a₀ * a₀) * K s = 0 := by
    linear_combination h0 + 2 * conj a₀ * hc' - conj a₀ * K s * hac
  have h2 : hF = conj a₀ * a₀ := sub_eq_zero.1 ((mul_eq_zero.1 h1).resolve_right (hK s))
  refine ⟨?_, fun h => hW ?_⟩
  · rw [h2, mul_comm, Complex.mul_conj]
  · rw [ha' s, h]
    simp

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

/-- The endgame (M156 Prop. `prop:end`) from `QS.Level2`, `QS.Bridge`, `QS.QZero` and `QS.TStar4`: for a C^∞ pair
along a bounded curve, with an arclength parametrization `σ` on all of `ℝ`, `|B| = 1` on it, a parallel frame, and
around every parameter a profile with `h_F ≠ 0`: every profile around a nonempty arc has `h_F > 0`. -/
theorem hF_pos_of_inputs (hL : Level2) (hBr : Bridge) (hQZ : QZero) (hT : TStar4) (hpair : IsPair ∞ γ N B u)
    (harc : IsAxisArc γ B σ Set.univ) (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ)
    (hbdd : Bornology.IsBounded (Set.range σ))
    (hcover : ∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ), s₀ ∈ Set.Ioo a b ∧ IsProfile B U h w ∧
      σ '' Set.Ioo a b ⊆ U ∧ (profileConstants h w).hF ≠ 0)
    {a b : ℝ} {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile B U h w) (hU : σ '' Set.Ioo a b ⊆ U)
    (hne : (Set.Ioo a b).Nonempty) : 0 < partialFG h 1 0 (1, 0) := by
  obtain ⟨hconst, -⟩ := constancy_of_inputs hL hBr hQZ hT hpair harc hframe hcover
  have hK := complexCurvature_ne_zero_of_cover hL hpair harc hframe hcover
  have hK' : ∀ s, HasDerivAt (complexCurvature σ e₁ e₂)
      (axisG B σ e₁ e₂ s - 2 * conj (complexCurvature σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s := by
    intro s
    obtain ⟨a', b', U', h', w', hs, hprof', hU', -⟩ := hcover s
    exact (hL γ N B u hpair σ a' b' (harc.mono (Set.subset_univ _)) e₁ e₂ (hframe.mono (Set.subset_univ _))
      U' h' w' hprof' hU' s hs).1
  have ht : ∀ s, 1 / (complexCurvature σ e₁ e₂ s * conj (complexCurvature σ e₁ e₂ s))
      = 1 / (complexCurvature σ e₁ e₂ 0 * conj (complexCurvature σ e₁ e₂ 0)) := fun s => (hconst s 0).1
  have ha : ∀ s, axisG B σ e₁ e₂ s / complexCurvature σ e₁ e₂ s = frameQuotient B σ e₁ e₂ 0 Coord.a :=
    fun s => (hconst s 0).2.1
  have hc : ∀ s, quadrupole B σ e₁ e₂ s * conj (complexCurvature σ e₁ e₂ s) / complexCurvature σ e₁ e₂ s
      = frameQuotient B σ e₁ e₂ 0 Coord.c := fun s => (hconst s 0).2.2
  obtain ⟨τ, hlam, hKτ⟩ := exists_tau_of_const hK hK' ht ha hc
  have hτ : τ = 0 := tau_eq_zero_of_isBounded hframe hbdd hKτ
  have hac : frameQuotient B σ e₁ e₂ 0 Coord.a - 2 * frameQuotient B σ e₁ e₂ 0 Coord.c = 0 := by
    rw [hlam, hτ]
    simp
  have hK0 : ∀ s, HasDerivAt (complexCurvature σ e₁ e₂) 0 s := fun s => by
    have h := hKτ s
    rw [hτ] at h
    simpa using h
  obtain ⟨s, hs⟩ := hne
  obtain ⟨-, hg', hW, -⟩ := hL γ N B u hpair σ a b (harc.mono (Set.subset_univ _)) e₁ e₂
    (hframe.mono (Set.subset_univ _)) U h w hprof hU s hs
  have hWne : (conj (complexCurvature σ e₁ e₂ s) * axisG B σ e₁ e₂ s).im ≠ 0 := by
    intro h0
    rw [h0, mul_zero] at hW
    exact hprof.W_ne_zero _ (hU ⟨s, hs, rfl⟩) hW.symm
  obtain ⟨hF, ha₀⟩ := hF_eq_normSq_of_const hK hK0 ha hc hac hg' hWne
  have hreal : partialFG h 1 0 (1, 0) = Complex.normSq (frameQuotient B σ e₁ e₂ 0 Coord.a) :=
    Complex.ofReal_injective hF
  rw [hreal]
  exact Complex.normSq_pos.2 ha₀

/-- From `QS.Level2`: two profiles around arcs of one curve that have a parameter in common have the same `h_F`. -/
theorem hF_eq_of_mem (hL : Level2) (hpair : IsPair ∞ γ N B u) (harc : IsAxisArc γ B σ Set.univ)
    (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ) {a b a' b' : ℝ} {U U' : Set E3} {h w h' w' : ℝ × ℝ → ℝ}
    (hprof : IsProfile B U h w) (hU : σ '' Set.Ioo a b ⊆ U) (hprof' : IsProfile B U' h' w')
    (hU' : σ '' Set.Ioo a' b' ⊆ U') {s : ℝ} (hs : s ∈ Set.Ioo a b) (hs' : s ∈ Set.Ioo a' b') :
    (profileConstants h w).hF = (profileConstants h' w').hF := by
  have h1 : Set.Ioo (max a a') (min b b') ⊆ Set.Ioo a b :=
    Set.Ioo_subset_Ioo (le_max_left _ _) (min_le_left _ _)
  have h2 : Set.Ioo (max a a') (min b b') ⊆ Set.Ioo a' b' :=
    Set.Ioo_subset_Ioo (le_max_right _ _) (min_le_right _ _)
  exact hF_eq_of_level2 hL hpair (harc.mono (Set.subset_univ _)) (hframe.mono (Set.subset_univ _)) hprof
    ((Set.image_mono h1).trans hU) hprof' ((Set.image_mono h2).trans hU')
    ⟨s, max_lt hs.1 hs'.1, lt_min hs.2 hs'.2⟩

/-- From `QS.Level2`: if every parameter has a profile around an arc through it, then all profiles around nonempty
arcs of the curve have the same `h_F` (M156 Prop. `prop:box` (a), "the germs do not depend on the arc", for
`h_F`). -/
theorem hF_eq_of_cover (hL : Level2) (hpair : IsPair ∞ γ N B u) (harc : IsAxisArc γ B σ Set.univ)
    (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ)
    (hcover : ∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ), s₀ ∈ Set.Ioo a b ∧ IsProfile B U h w ∧
      σ '' Set.Ioo a b ⊆ U)
    {a b a' b' : ℝ} {U U' : Set E3} {h w h' w' : ℝ × ℝ → ℝ} (hprof : IsProfile B U h w)
    (hU : σ '' Set.Ioo a b ⊆ U) (hne : (Set.Ioo a b).Nonempty) (hprof' : IsProfile B U' h' w')
    (hU' : σ '' Set.Ioo a' b' ⊆ U') (hne' : (Set.Ioo a' b').Nonempty) :
    (profileConstants h w).hF = (profileConstants h' w').hF := by
  choose ca cb cU ch cw hmem hcprof hcU using hcover
  have hloc : IsLocallyConstant fun s₀ => (profileConstants (ch s₀) (cw s₀)).hF :=
    (IsLocallyConstant.iff_eventually_eq _).2 fun s₀ => by
      filter_upwards [isOpen_Ioo.mem_nhds (hmem s₀)] with r hr
      exact hF_eq_of_mem hL hpair harc hframe (hcprof r) (hcU r) (hcprof s₀) (hcU s₀) (hmem r) hr
  obtain ⟨s, hs⟩ := hne
  obtain ⟨s', hs'⟩ := hne'
  rw [hF_eq_of_mem hL hpair harc hframe hprof hU (hcprof s) (hcU s) hs (hmem s),
    hF_eq_of_mem hL hpair harc hframe hprof' hU' (hcprof s') (hcU s') hs' (hmem s')]
  exact hloc.apply_eq_of_preconnectedSpace s s'

/-- (N) from `QS.Level2`, `QS.Bridge`, `QS.QZero`, `QS.TStar4` and what M156 §§2-3 give (the hypothesis `hTop`):
for a C^∞ pair along a closed curve that is elliptic at a point of it, there are a C^∞ pair `(B', u')` along the
same curve (the normalization `(B/b, b u)`, Prop. `prop:field` (a)), a map `σ : ℝ → Γ` with `σ' = B' ∘ σ` and
`|B' ∘ σ| = 1` (the flow of `B'` on the curve), a parallel frame along `σ`, around every parameter an interval and
a profile of `B'` around its arc (Prop. `prop:field` (c) and Prop. `prop:box` (a)), and one such interval and
profile with `h_F < 0` (Prop. `prop:box` (c)). No other property of the top layer is used. -/
theorem N_of_inputs_of_flowBox
    (hTop : ∀ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L →
      ∀ (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u → ∀ t₀ : ℝ, IsEllipticAt γ B u t₀ →
        ∃ (N' : Set E3) (B' u' : E3 → E3) (σ e₁ e₂ : ℝ → E3),
          IsPair ∞ γ N' B' u' ∧ IsAxisArc γ B' σ Set.univ ∧ IsBishopFrameOn σ e₁ e₂ Set.univ ∧
          (∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ),
            s₀ ∈ Set.Ioo a b ∧ IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U) ∧
          ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ),
            (Set.Ioo a b).Nonempty ∧ IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U ∧ partialFG h 1 0 (1, 0) < 0) :
    NOfInputs := by
  intro hL hBr hQZ hT γ L hγ N B u hpair t₀ hell
  obtain ⟨N', B', u', σ, e₁, e₂, hpair', harc, hframe, hcover, a, b, U, h, w, hne, hprof, hU, hneg⟩ :=
    hTop γ L hγ N B u hpair t₀ hell
  have hbdd : Bornology.IsBounded (Set.range σ) :=
    (hγ.periodic.isBounded_of_continuous hγ.period_pos.ne' hγ.contDiff.continuous).subset (by
      rintro _ ⟨s, rfl⟩
      exact harc.mem_range s trivial)
  have hcover' : ∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ), s₀ ∈ Set.Ioo a b ∧
      IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U ∧ (profileConstants h w).hF ≠ 0 := by
    intro s₀
    obtain ⟨a', b', U', h', w', hs, hprof', hU'⟩ := hcover s₀
    refine ⟨a', b', U', h', w', hs, hprof', hU', ?_⟩
    rw [hF_eq_of_cover hL hpair' harc hframe hcover hprof' hU' ⟨s₀, hs⟩ hprof hU hne]
    exact Complex.ofReal_ne_zero.2 hneg.ne
  exact lt_asymm (hF_pos_of_inputs hL hBr hQZ hT hpair' harc hframe hbdd hcover' hprof hU hne) hneg

end

end QS
