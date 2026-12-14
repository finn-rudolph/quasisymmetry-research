module

public import QS.Proofs.MomentFieldDimension
public import QS.Proofs.MomentFieldHigherPole
public import QS.Lib.MomentFieldPlace
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

/-!
# X156 §4: the scalar moment has no pole (lane M212)

`IsMixedArcState.dS_eq_zero_of_dependent`: if `m` and `w` are algebraically dependent, the first
moment is constant, `D S = 0`. It is proved from

* `IsMixedArcState.ordGe_S_of_dependent`: `S` has no pole for any order of `K` trivial on
  `ℝ(i)` (X156 §4, "We show `S` is holomorphic"), from the field `L = ℝ(i, w, m, x, y, h)`
  (closed under `D`, `IsMixedArcState.deriv_mem_stateField`; algebraic over `ℝ(i, w)`, open
  `IsMixedArcState.isAlgebraic_stateField`), the general open `exists_power_rule`, and the
  cases of `MomentFieldPoleCases` and `MomentFieldHigherPole` (all proved);
* `IsComplexConstants.deriv_eq_zero_of_ordGe` (`MomentFieldPlace`): no poles, constant (X156 §4,
  "Compactness implies `S` is constant"), from the general open `exists_order_pole`.
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K] {D : K → K} {I : K}
  {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}

/-- The state field `L = ℝ(i, w, m, x, y, h)` is closed under `D`: `h'` from (4) if `D_* ≠ 0`,
and `h ∈ ℝ(x, y)` if `D_* = 0`. -/
theorem IsMixedArcState.deriv_mem_stateField [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hr : x ^ 2 + y ^ 2 ≠ 0) {f : K}
    (hf : f ∈ IntermediateField.adjoin ℝ ({I, w, m, x, y, h} : Set K)) :
    D f ∈ IntermediateField.adjoin ℝ ({I, w, m, x, y, h} : Set K) := by
  set L := IntermediateField.adjoin ℝ ({I, w, m, x, y, h} : Set K)
  have hD := hC.deriv
  have hwL : w ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hmL : m ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hxL : x ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hyL : y ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hhL : h ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hcL : ∀ c : ℝ, algebraMap ℝ K c ∈ L := fun c => IntermediateField.algebraMap_mem L c
  have hDx : D x ∈ L := by
    rw [hs.x_deriv]
    exact sub_mem (mul_mem (sub_mem (mul_mem (ofNat_mem L 2) hyL) hhL) hyL) (mul_mem hwL (hcL _))
  have hDy : D y ∈ L := by
    rw [hs.y_deriv]
    exact mul_mem (sub_mem hhL (mul_mem (ofNat_mem L 2) hyL)) hxL
  have hDh : D h ∈ L := by
    have e4 := hs.eq4
    by_cases hd : dStar (algebraMap ℝ K E) (algebraMap ℝ K lam) x y h = 0
    · -- `h ∈ ℝ(x, y)`
      have hxyL : IntermediateField.adjoin ℝ ({x, y} : Set K) ≤ L :=
        IntermediateField.adjoin.mono ℝ _ _ (by
          intro a ha
          simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at ha ⊢
          tauto)
      have hxA : x ∈ IntermediateField.adjoin ℝ ({x, y} : Set K) :=
        IntermediateField.subset_adjoin ℝ _ (by simp)
      have hyA : y ∈ IntermediateField.adjoin ℝ ({x, y} : Set K) :=
        IntermediateField.subset_adjoin ℝ _ (by simp)
      have he : h = -(algebraMap ℝ K E * y + algebraMap ℝ K lam * (x ^ 2 + y ^ 2) / 2) /
          (x ^ 2 + y ^ 2) := by
        unfold dStar at hd
        rw [eq_div_iff hr]
        linear_combination hd
      rw [he]
      refine hD.deriv_mem_of_adjoin_le hxyL ?_ ?_
      · intro s hs'
        simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hs'
        rcases hs' with rfl | rfl
        · exact hDx
        · exact hDy
      · have hrA := add_mem (pow_mem hxA 2) (pow_mem hyA 2)
        exact div_mem (neg_mem (add_mem (mul_mem (IntermediateField.algebraMap_mem _ E) hyA)
          (div_mem (mul_mem (IntermediateField.algebraMap_mem _ lam) hrA) (ofNat_mem _ 2)))) hrA
    · have he : D h = lForce (algebraMap ℝ K g) (algebraMap ℝ K lam) (algebraMap ℝ K Cc)
          (algebraMap ℝ K α) (algebraMap ℝ K β) (algebraMap ℝ K p₀) (algebraMap ℝ K p₁)
          (algebraMap ℝ K p₂) (algebraMap ℝ K p₃) w x y m h /
          dStar (algebraMap ℝ K E) (algebraMap ℝ K lam) x y h := by
        rw [← e4]
        field_simp
      rw [he]
      have hrL := add_mem (pow_mem hxL 2) (pow_mem hyL 2)
      refine div_mem ?_ ?_
      · unfold lForce
        exact sub_mem (add_mem (add_mem (mul_mem (mul_mem hrL hxL) (pow_mem hhL 2))
          (mul_mem (aOne_mem (hcL _) (hcL _) hwL hxL hyL) hhL))
          (aZero_mem (hcL _) (hcL _) (hcL _) hwL hxL hyL))
          (rForce_mem (hcL _) (hcL _) (hcL _) (hcL _) (hcL _) (hcL _) hwL hmL)
      · unfold dStar
        exact add_mem (add_mem (mul_mem hrL hhL) (mul_mem (hcL E) hyL))
          (div_mem (mul_mem (hcL lam) hrL) (ofNat_mem L 2))
  refine hD.deriv_mem_of_adjoin_le le_rfl ?_ hf
  intro s hs'
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hs'
  rcases hs' with rfl | rfl | rfl | rfl | rfl | rfl
  · rw [hC.deriv_I]
    exact zero_mem L
  · rw [hs.sys.w_deriv]
    exact mul_mem (mul_mem (ofNat_mem L 2) hwL) hxL
  · rw [hs.sys.m_deriv]
    exact mul_mem (mul_mem (ofNat_mem L 2) hyL) (inv_mem hwL)
  · exact hDx
  · exact hDy
  · exact hDh

/-- If `m, w` are algebraically dependent, the state field `ℝ(i, w, m, x, y, h)` is algebraic
over `ℝ(i, w)`.

Open (elementary). `w` is transcendental (`w' = 2wx ≠ 0`, `deriv_eq_zero_of_isAlgebraic`), so `m`
is algebraic over `ℝ(w)`; differentiating its minimal polynomial (`D c ∈ x·ℝ(w)` for
`c ∈ ℝ(w)`, separability) gives `y = μ x` with `μ ∈ ℝ(w, m)` (X156: `m_ν` by implicit
differentiation); then `x²(1 + μ²) = r` makes `x` algebraic, `x' ∈ ℝ(w, m, x)`, and
`h = (2y² - w/4 - x')/y`. -/
theorem IsMixedArcState.isAlgebraic_stateField [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0) (hdep : ¬AlgebraicIndependent ℝ ![m, w])
    {f : K} (hf : f ∈ IntermediateField.adjoin ℝ ({I, w, m, x, y, h} : Set K)) :
    IsAlgebraic (IntermediateField.adjoin ℝ ({I, w} : Set K)) f := sorry

/-- X156 §4, "We show `S` is holomorphic" (graph 68049543, ACCEPTED; X156 REVIEW §5): if `m, w`
are algebraically dependent, `S` has no pole for any order of `K` trivial on `ℝ(i)`. An order
trivial on `L = ℝ(i, w, m, x, y, h)` gives `ord S = 0`; otherwise `L` is a function field of one
variable over `ℂ` (`isAlgebraic_stateField`) closed under `D` (`deriv_mem_stateField`), the
power rule holds (`exists_power_rule`), and `ordGe_S_of_powerRule` applies. -/
theorem IsMixedArcState.ordGe_S_of_dependent [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hdep : ¬AlgebraicIndependent ℝ ![m, w])
    {ord : K → ℚ} (ho : IsOrder ord)
    (hk : ∀ c ∈ IntermediateField.adjoin ℝ ({I} : Set K), c ≠ 0 → ord c = 0) :
    OrdGe ord (fS D E x y) 0 := by
  set L := IntermediateField.adjoin ℝ ({I, w, m, x, y, h} : Set K)
  have hIL : I ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hwL : w ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hmL : m ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hxL : x ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hyL : y ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have hcl : ∀ f ∈ L, D f ∈ L := fun f hf => hs.deriv_mem_stateField hC hr hf
  have hSL : fS D E x y ∈ L := by
    unfold fS
    exact add_mem (sub_mem (mul_mem hxL (hcl _ hyL)) (mul_mem hyL (hcl _ hxL)))
      (mul_mem (add_mem (L.algebraMap_mem E) (add_mem (pow_mem hxL 2) (pow_mem hyL 2))) hyL)
  by_cases hnt : ∃ f ∈ L, f ≠ 0 ∧ ord f ≠ 0
  · have hDw : D w ≠ 0 := by
      rw [hs.sys.w_deriv]
      exact mul_ne_zero (mul_ne_zero (by norm_num) hs.w_ne) hx
    obtain ⟨u, θ, σ, hpr⟩ := exists_power_rule hC.deriv hC.I_sq hC.deriv_I hIL hcl hwL hDw
      (fun f hf => hs.isAlgebraic_stateField hC hx hy hr hdep hf) ho hk hnt
    exact hs.ordGe_S_of_powerRule hC hE hx hy hr hp
      ⟨ho, hk, hpr, hwL, hxL, hyL, hmL, hIL, IntermediateField.subset_adjoin ℝ _ (by simp)⟩
  · by_cases hS0 : fS D E x y = 0
    · exact Or.inl hS0
    · have h0 : ord (fS D E x y) = 0 := by
        by_contra h'
        exact hnt ⟨_, hSL, hS0, h'⟩
      exact Or.inr h0.ge

/-- X156 §4 (graph 68049543, ACCEPTED; X156 REVIEW §5): algebraic dependence of `m, w` makes the
first moment constant: `S` has no poles (`ordGe_S_of_dependent`), hence is constant
(`deriv_eq_zero_of_ordGe`). -/
theorem IsMixedArcState.dS_eq_zero_of_dependent [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hdep : ¬AlgebraicIndependent ℝ ![m, w]) :
    D (fS D E x y) = 0 :=
  hC.deriv_eq_zero_of_ordGe fun _ ho hk => hs.ordGe_S_of_dependent hC hE hx hy hr hp hdep ho hk

end QS.PeriodicMoment
