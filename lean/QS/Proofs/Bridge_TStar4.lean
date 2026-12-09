module

public import QS.Statements.Level2
public import QS.Statements.Bridge
public import QS.Statements.TStar4
public import QS.Proofs.AxisData_lemmas
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.RingTheory.Ideal.Maps
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Where (T*_4) enters: `swarm/M156/composition.tex` §5, Prop. `prop:const`, Steps 1-2, in the form of
`rounds/R19/formalization_plan/plan.md` ("Where (T*_4) enters"). A curve `P` in the chart that solves `P' = D(P)`
and on which the four rows vanish, at constants with `δ h_F ≠ 0`, is constant: all iterated derivatives of the rows
vanish along `P` (the chain rule), so the evaluation maps at the points of `P` vanish on the ideal `J` and on its
radical, which by `QS.TStar4` contains the components of `D`. With `QS.Level2` and `QS.Bridge` this gives: on an
arc with `Q ≠ 0` and a profile with `h_F ≠ 0`, the frame quotient is constant. These lemmas test that the statements
`Level2`, `Bridge` and `TStar4` fit together as the proof of `QS.NOfInputs` needs; they are used by no statement. -/

@[expose] public section

namespace QS

open TStar

open scoped ContDiff

noncomputable section

theorem chartEval_proj (p : Coord → ℂ) (hp : ∀ j, p (position j) ≠ 0) (q : Poly) :
    chartEval p hp (proj q) = polyEval p q := rfl

/-- The chain rule along a curve `P` in the chart: if the coordinates of `P` have the derivatives `F i (P s)` at
`s`, then for every polynomial `q` in the coordinates and their inverses, `q ∘ P` has the derivative
`(polyDerivation F q)(P s)` at `s`. -/
theorem hasDerivAt_polyEval {P : ℝ → Coord → ℂ} {s : ℝ} {F : Coord → Poly} (hpos : ∀ j, P s (position j) ≠ 0)
    (hP : ∀ i, HasDerivAt (fun r => P r i) (polyEval (P s) (F i)) s) (q : Poly) :
    HasDerivAt (fun r => polyEval (P r) q) (polyEval (P s) (polyDerivation F q)) s := by
  induction q using MvPolynomial.induction_on with
  | C c =>
    have e : polyDerivation F (MvPolynomial.C c) = 0 := by simp [polyDerivation]
    rw [e, map_zero]
    simpa [polyEval] using hasDerivAt_const s c
  | add p q hp hq =>
    have e : (fun r => polyEval (P r) (p + q)) = fun r => polyEval (P r) p + polyEval (P r) q := by
      funext r
      rw [map_add]
    rw [map_add, map_add, e]
    exact hp.add hq
  | mul_X p i hp =>
    have hX : HasDerivAt (fun r => polyEval (P r) (MvPolynomial.X i))
        (polyEval (P s) (polyDerivation F (MvPolynomial.X i))) s := by
      cases i with
      | inl i => simpa [polyEval, polyDerivation] using hP i
      | inr j =>
        have h := (hP (position j)).inv (hpos j)
        have e : polyEval (P s) (polyDerivation F (MvPolynomial.X (Sum.inr j)))
            = -(polyEval (P s) (F (position j))) / (P s (position j)) ^ 2 := by
          simp [polyEval, polyDerivation, xi]
          field_simp
        have e2 : (fun r => polyEval (P r) (MvPolynomial.X (Sum.inr j))) = fun r => (P r (position j))⁻¹ := by
          funext r
          simp [polyEval]
        rw [e, e2]
        exact h
    have h := hp.mul hX
    rw [Derivation.leibniz, map_add, smul_eq_mul, smul_eq_mul, map_mul, map_mul]
    convert h using 1
    · funext r
      simp [map_mul]
    · ring

/-- Where (T*_4) enters. Let `P` be a curve in the chart over an open interval such that, at every `s` and for
every evaluation map `φ` at `P s`, the coordinates of `P` have the derivatives `φ (D k (coord i))` and the four
rows vanish under `φ` (the conclusion of `QS.Bridge`). If `k.dl * k.hF ≠ 0`, then by `QS.TStar4` every coordinate
of `P` has derivative `0` at every point of the interval. -/
theorem hasDerivAt_zero_of_rows (hT : TStar4) {k : Constants ℂ} (hk : k.dl * k.hF ≠ 0) {P : ℝ → Coord → ℂ}
    {a b : ℝ} (hpos : ∀ s ∈ Set.Ioo a b, ∀ j, P s (position j) ≠ 0)
    (hB : ∀ s ∈ Set.Ioo a b, ∀ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (P s) →
      (∀ i, HasDerivAt (fun r => P r i) (φ (D k (coord i))) s) ∧ ∀ j, φ (row k j) = 0)
    {s : ℝ} (hs : s ∈ Set.Ioo a b) (i : Coord) : HasDerivAt (fun r => P r i) 0 s := by
  have hP : ∀ r, r ∈ Set.Ioo a b → ∀ i, HasDerivAt (fun r => P r i) (polyEval (P r) (field k i)) r := by
    intro r hr i
    have h := (hB r hr (chartEval (P r) (hpos r hr)) (isChartPoint_chartEval _ _)).1 i
    rwa [D, chartDerivation_coord, chartEval_proj] at h
  have hiter : ∀ (n : ℕ) (j : Fin 4) (r : ℝ) (hr : r ∈ Set.Ioo a b),
      chartEval (P r) (hpos r hr) ((D k)^[n] (row k j)) = 0 := by
    intro n j
    induction n with
    | zero =>
      intro r hr
      exact (hB r hr _ (isChartPoint_chartEval _ _)).2 j
    | succ n ih =>
      intro r hr
      obtain ⟨q, hq⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations ((D k)^[n] (row k j))
      have hq' : proj q = (D k)^[n] (row k j) := hq
      have hzero : ∀ r' ∈ Set.Ioo a b, polyEval (P r') q = 0 := fun r' hr' => by
        rw [← chartEval_proj (P r') (hpos r' hr'), hq']
        exact ih r' hr'
      have h1 := hasDerivAt_polyEval (F := field k) (hpos r hr) (hP r hr) q
      have h2 : HasDerivAt (fun r' => polyEval (P r') q) 0 r :=
        (hasDerivAt_const r (0 : ℂ)).congr_of_eventuallyEq
          (Filter.eventuallyEq_of_mem (isOpen_Ioo.mem_nhds hr) hzero)
      have h3 := h1.unique h2
      rw [Function.iterate_succ_apply', ← hq', D, chartDerivation_proj, chartEval_proj]
      exact h3
  have hJ : J k ≤ RingHom.ker (chartEval (P s) (hpos s hs)).toRingHom := by
    refine Ideal.span_le.mpr ?_
    rintro _ ⟨⟨n, j⟩, rfl⟩
    exact hiter n j s hs
  have hrad : (J k).radical ≤ RingHom.ker (chartEval (P s) (hpos s hs)).toRingHom :=
    (RingHom.ker_isPrime _).radical_le_iff.mpr hJ
  have hD : chartEval (P s) (hpos s hs) (D k (coord i)) = 0 := hrad (hT k hk i)
  have h := (hB s hs _ (isChartPoint_chartEval (P s) (hpos s hs))).1 i
  rwa [hD] at h

/-- A curve in the chart as in `hasDerivAt_zero_of_rows` is constant on the interval. -/
theorem const_of_rows (hT : TStar4) {k : Constants ℂ} (hk : k.dl * k.hF ≠ 0) {P : ℝ → Coord → ℂ}
    {a b : ℝ} (hpos : ∀ s ∈ Set.Ioo a b, ∀ j, P s (position j) ≠ 0)
    (hB : ∀ s ∈ Set.Ioo a b, ∀ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (P s) →
      (∀ i, HasDerivAt (fun r => P r i) (φ (D k (coord i))) s) ∧ ∀ j, φ (row k j) = 0)
    {s s' : ℝ} (hs : s ∈ Set.Ioo a b) (hs' : s' ∈ Set.Ioo a b) : P s = P s' := by
  funext i
  have hd : ∀ r ∈ Set.Ioo a b, HasDerivAt (fun r => P r i) 0 r := fun r hr =>
    hasDerivAt_zero_of_rows hT hk hpos hB hr i
  exact isOpen_Ioo.is_const_of_deriv_eq_zero isPreconnected_Ioo
    (fun r hr => (hd r hr).differentiableAt.differentiableWithinAt) (fun r hr => (hd r hr).deriv) hs hs'

/-- From `QS.Level2`, `QS.Bridge` and `QS.TStar4`: along an arc of a C^∞ pair with `Q ≠ 0` on it and a profile
around it whose constant `h_F` is not zero, the frame quotient is constant (M156 Prop. `prop:const`, Steps 1-2,
on one arc). -/
theorem frameQuotient_const_of_inputs (hL : Level2) (hBr : Bridge) (hT : TStar4) {γ : ℝ → E3} {N : Set E3}
    {B u : E3 → E3} (hpair : IsPair ∞ γ N B u) {σ : ℝ → E3} {a b : ℝ} (harc : IsAxisArc γ B σ (Set.Ioo a b))
    {e₁ e₂ : ℝ → E3} (hframe : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b)) {U : Set E3} {h w : ℝ × ℝ → ℝ}
    (hprof : IsProfile B U h w) (hU : σ '' Set.Ioo a b ⊆ U)
    (hQ : ∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s ≠ 0) (hhF : (profileConstants h w).hF ≠ 0) {s s' : ℝ}
    (hs : s ∈ Set.Ioo a b) (hs' : s' ∈ Set.Ioo a b) :
    frameQuotient B σ e₁ e₂ s = frameQuotient B σ e₁ e₂ s' := by
  have hK : ∀ r ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ r ≠ 0 := by
    intro r hr h0
    have h3 := (hL γ N B u hpair σ a b harc e₁ e₂ hframe U h w hprof hU r hr).2.2.1
    rw [h0] at h3
    simp at h3
    exact hprof.W_ne_zero _ (hU ⟨r, hr, rfl⟩) h3.symm
  have hk : (profileConstants h w).dl * (profileConstants h w).hF ≠ 0 := by
    refine mul_ne_zero ?_ hhF
    simp [profileConstants, hprof.w_ne_zero]
  have hpos : ∀ r ∈ Set.Ioo a b, ∀ j, frameQuotient B σ e₁ e₂ r (position j) ≠ 0 := by
    intro r hr j
    have hKr := hK r hr
    have hQr := hQ r hr
    fin_cases j <;> simp [position, frameQuotient, chartPoint, hKr, hQr]
  exact const_of_rows hT hk hpos (hBr γ N B u hpair σ a b harc e₁ e₂ hframe U h w hprof hU hQ) hs hs'

/-- From `QS.Level2`: along an arc of a C^∞ pair with a profile around it, `K ≠ 0`. -/
theorem complexCurvature_ne_zero_of_level2 (hL : Level2) {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}
    (hpair : IsPair ∞ γ N B u) {σ : ℝ → E3} {a b : ℝ} (harc : IsAxisArc γ B σ (Set.Ioo a b)) {e₁ e₂ : ℝ → E3}
    (hframe : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b)) {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile B U h w)
    (hU : σ '' Set.Ioo a b ⊆ U) {s : ℝ} (hs : s ∈ Set.Ioo a b) : complexCurvature σ e₁ e₂ s ≠ 0 := by
  intro h0
  have h3 := (hL γ N B u hpair σ a b harc e₁ e₂ hframe U h w hprof hU s hs).2.2.1
  rw [h0] at h3
  simp at h3
  exact hprof.W_ne_zero _ (hU ⟨s, hs, rfl⟩) h3.symm

/-- From `QS.Level2`: the constant `h_F` is the same for any two profiles around a nonempty arc of a C^∞ pair; it
is determined by the axis data, `h_F = (g' + 2 ḡ Q)/K`. -/
theorem hF_eq_of_level2 (hL : Level2) {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3} (hpair : IsPair ∞ γ N B u)
    {σ : ℝ → E3} {a b : ℝ} (harc : IsAxisArc γ B σ (Set.Ioo a b)) {e₁ e₂ : ℝ → E3}
    (hframe : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b)) {U U' : Set E3} {h w h' w' : ℝ × ℝ → ℝ}
    (hprof : IsProfile B U h w) (hU : σ '' Set.Ioo a b ⊆ U) (hprof' : IsProfile B U' h' w')
    (hU' : σ '' Set.Ioo a b ⊆ U') (hne : (Set.Ioo a b).Nonempty) :
    (profileConstants h w).hF = (profileConstants h' w').hF := by
  obtain ⟨s, hs⟩ := hne
  have hK := complexCurvature_ne_zero_of_level2 hL hpair harc hframe hprof hU hs
  have h1 := (hL γ N B u hpair σ a b harc e₁ e₂ hframe U h w hprof hU s hs).2.1
  have h2 := (hL γ N B u hpair σ a b harc e₁ e₂ hframe U' h' w' hprof' hU' s hs).2.1
  have e := h1.unique h2
  exact mul_right_cancel₀ hK (by linear_combination e)

end

end QS
