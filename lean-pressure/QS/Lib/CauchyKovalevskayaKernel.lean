module

public import QS.Lib.DoubleSeries
public import Mathlib.Analysis.Calculus.FDeriv.Basic

/-! The kernel of `QS.CK.quasilinearLocal`: quasilinear first-order Cauchy–Kovalevskaya with zero
data at the origin, Vₜ = A(t,s,V) Vₛ + B(t,s,V), V(0,s) = 0, for V with values in a Banach space
E. `CK.quasilinearLocal` is reduced to it in `QS/Lib/CauchyKovalevskayaLocal.lean`.

Proof (M324). Write V = Σ V(j,k) tʲ sᵏ. The equation becomes the coefficient recursion
`dt V = rhs pA pB V`, with pA, pB the power series of A, B at 0 and `rhs` built from Cauchy
products and formal substitution (`QS/Lib/DoubleSeries.lean`).
1. `CK.formalSolution`: the Picard map `phi = it ∘ rhs` raises the agreement of two series by
   one row (`CK.phi_agree`), so its iterates stabilize row by row to a fixed point. Under the
   binomial weight aʲbᵏ/C(j+k,j) with a ≪ b, `phi` maps a ball into itself (`CK.phi_bound`), so
   the fixed point has a positive radius of convergence. No contraction estimate is needed.
2. `CK.sumSolves`: a convergent double series solving the recursion sums to an analytic
   solution. -/

@[expose] public section

namespace QS

open Set
open scoped ENNReal NNReal

namespace CK

open DS

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

noncomputable section

/-- The coefficients of (t, s) ↦ ((t, s), V(t, s)). -/
def lift (V : ℕ × ℕ → E) (m : ℕ × ℕ) : (ℝ × ℝ) × E :=
  ((if m = (1, 0) then 1 else 0, if m = (0, 1) then 1 else 0), V m)

/-- The coefficients of A(t,s,V) Vₛ + B(t,s,V), for the power series pA, pB of A, B at 0. -/
def rhs (pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E))
    (pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E) (V : ℕ × ℕ → E) : ℕ × ℕ → E :=
  conv (ContinuousLinearMap.id ℝ (E →L[ℝ] E)) (subst pA (lift V)) (ds V) + subst pB (lift V)

/-- The Picard map V ↦ ∫₀ᵗ (A(·,V) Vₛ + B(·,V)) on coefficients. -/
def phi (pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E))
    (pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E) (V : ℕ × ℕ → E) : ℕ × ℕ → E :=
  it (rhs pA pB V)

/-- The Picard iterates from 0. -/
def iter (pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E))
    (pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E) (n : ℕ) : ℕ × ℕ → E :=
  (phi pA pB)^[n] 0

end

theorem _root_.QS.DS.AgreeBelow.lift {n : ℕ} {V V' : ℕ × ℕ → E} (h : AgreeBelow n V V') :
    AgreeBelow n (lift V) (lift V') := fun m hm => by
  simp only [CK.lift, h m hm]

/-- `phi` raises agreement by one row. -/
theorem phi_agree {pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E)}
    {pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E} {n : ℕ} {V V' : ℕ × ℕ → E}
    (h : AgreeBelow n V V') : AgreeBelow (n + 1) (phi pA pB V) (phi pA pB V') :=
  (((h.lift.subst pA).conv h.ds).add (h.lift.subst pB)).it

theorem iter_agree (pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E))
    (pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E) (n : ℕ) :
    AgreeBelow n (iter pA pB n) (iter pA pB (n + 1)) := by
  induction n with
  | zero => intro m hm; exact absurd hm (Nat.not_lt_zero _)
  | succ n ih =>
    have e : ∀ k, iter pA pB (k + 1) = phi pA pB (iter pA pB k) := fun k =>
      Function.iterate_succ_apply' _ _ _
    rw [e n, e (n + 1)]
    exact phi_agree ih

theorem iter_agree_le (pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E))
    (pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E) {n n' : ℕ} (hn : n ≤ n') :
    AgreeBelow n (iter pA pB n) (iter pA pB n') := by
  induction n', hn using Nat.le_induction with
  | base => intro m _; rfl
  | succ n' hn ih =>
    intro m hm
    rw [ih m hm, iter_agree pA pB n' m (by omega)]

theorem wnorm_add_le {F : Type*} [NormedAddCommGroup F] (w : ℕ × ℕ → ℝ≥0∞) (f g : ℕ × ℕ → F) :
    wnorm w (f + g) ≤ wnorm w f + wnorm w g := by
  unfold wnorm
  rw [← tsum_add]
  refine tsum_le_tsum fun m => ?_
  rw [← mul_add]
  exact mul_le_mul_right (eNorm_add_le _ _) _

theorem enorm_pair_le {X Y : Type*} [NormedAddCommGroup X] [NormedAddCommGroup Y] (u : X) (v : Y) :
    ‖(u, v)‖ₑ ≤ ‖u‖ₑ + ‖v‖ₑ := by
  rw [← ofReal_norm, ← ofReal_norm, ← ofReal_norm,
    ← ENNReal.ofReal_add (norm_nonneg _) (norm_nonneg _)]
  refine ENNReal.ofReal_le_ofReal ?_
  rw [Prod.norm_def]
  exact max_le (le_add_of_nonneg_right (norm_nonneg _)) (le_add_of_nonneg_left (norm_nonneg _))

theorem wnorm_lift_le (a b : ℝ≥0) (V : ℕ × ℕ → E) :
    wnorm (binomWeight a b) (lift V) ≤ (a : ℝ≥0∞) + b + wnorm (binomWeight a b) V := by
  unfold wnorm
  have h1 : ∑' m : ℕ × ℕ, binomWeight a b m * ‖(if m = (1, 0) then (1 : ℝ) else 0)‖ₑ = a := by
    rw [tsum_eq_single (1, 0) (fun m hm => by simp [hm])]
    simp [binomWeight]
  have h2 : ∑' m : ℕ × ℕ, binomWeight a b m * ‖(if m = (0, 1) then (1 : ℝ) else 0)‖ₑ = b := by
    rw [tsum_eq_single (0, 1) (fun m hm => by simp [hm])]
    simp [binomWeight]
  rw [← h1, ← h2, ← tsum_add, ← tsum_add]
  refine tsum_le_tsum fun m => ?_
  rw [← mul_add, ← mul_add]
  refine mul_le_mul_right ?_ _
  unfold lift
  refine (enorm_pair_le _ _).trans ?_
  gcongr
  exact enorm_pair_le _ _

theorem tsum_norm_mul_pow_le {F G : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    [NormedAddCommGroup G] [NormedSpace ℝ G] {p : FormalMultilinearSeries ℝ F G} {R : ℝ≥0}
    {C : ℝ} (hC : ∀ n, ‖p n‖ * (R : ℝ) ^ n ≤ C) {x : ℝ≥0∞} (hx : x ≤ ((R / 2 : ℝ≥0) : ℝ≥0∞)) :
    ∑' n, ‖p n‖ₑ * x ^ n ≤ 2 * ENNReal.ofReal C := by
  calc ∑' n, ‖p n‖ₑ * x ^ n ≤ ∑' n, ENNReal.ofReal C * 2⁻¹ ^ n := by
        refine tsum_le_tsum fun n => ?_
        calc ‖p n‖ₑ * x ^ n ≤ ‖p n‖ₑ * ((R / 2 : ℝ≥0) : ℝ≥0∞) ^ n := by gcongr
          _ = ENNReal.ofReal (‖p n‖ * (R : ℝ) ^ n) * 2⁻¹ ^ n := by
              rw [ENNReal.ofReal_mul (norm_nonneg _), ofReal_norm, ← NNReal.coe_pow,
                ENNReal.ofReal_coe_nnreal, ENNReal.coe_div two_ne_zero, ENNReal.div_eq_inv_mul,
                mul_pow, ENNReal.coe_pow, ENNReal.coe_ofNat]
              ring
          _ ≤ ENNReal.ofReal C * 2⁻¹ ^ n := by gcongr; exact hC n
    _ = 2 * ENNReal.ofReal C := by
        rw [ENNReal.tsum_mul_left, ENNReal.tsum_geometric, ENNReal.one_sub_inv_two, inv_inv,
          mul_comm]

/-- The a priori bound: for a ≤ b small, `phi` maps a ball of the binomially weighted norm into
itself. -/
theorem phi_bound {pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E)}
    {pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E} (hA : 0 < pA.radius) (hB : 0 < pB.radius) :
    ∃ a b ρ : ℝ≥0, 0 < a ∧ a ≤ b ∧ 0 < ρ ∧ ∀ V : ℕ × ℕ → E,
      wnorm (binomWeight a b) V ≤ ρ → wnorm (binomWeight a b) (phi pA pB V) ≤ ρ := by
  obtain ⟨RA, hRA0, hRA⟩ := ENNReal.lt_iff_exists_nnreal_btwn.1 hA
  obtain ⟨RB, hRB0, hRB⟩ := ENNReal.lt_iff_exists_nnreal_btwn.1 hB
  set R : ℝ≥0 := min RA RB with hRdef
  have hR0 : 0 < R := lt_min (by exact_mod_cast hRA0) (by exact_mod_cast hRB0)
  have hRA' : (R : ℝ≥0∞) < pA.radius :=
    lt_of_le_of_lt (by exact_mod_cast min_le_left RA RB) hRA
  have hRB' : (R : ℝ≥0∞) < pB.radius :=
    lt_of_le_of_lt (by exact_mod_cast min_le_right RA RB) hRB
  obtain ⟨CA, -, hCA⟩ := pA.norm_mul_pow_le_of_lt_radius hRA'
  obtain ⟨CB, -, hCB⟩ := pB.norm_mul_pow_le_of_lt_radius hRB'
  set K : ℝ≥0 := CA.toNNReal + CB.toNNReal with hK
  set ρ : ℝ≥0 := R / 8 with hρdef
  set a : ℝ≥0 := ρ / (2 * K + 1) with hadef
  have hρ : 0 < ρ := by positivity
  have hK1 : 0 < 2 * K + 1 := by positivity
  have ha : 0 < a := div_pos hρ hK1
  have hab : a ≤ ρ := div_le_self (le_of_lt hρ) (by simp)
  refine ⟨a, ρ, ρ, ha, hab, hρ, fun V hV => ?_⟩
  have hsum : wnorm (binomWeight a ρ) (lift V) ≤ ((R / 2 : ℝ≥0) : ℝ≥0∞) := by
    refine (wnorm_lift_le a ρ V).trans ?_
    calc (a : ℝ≥0∞) + ρ + wnorm (binomWeight a ρ) V ≤ (ρ : ℝ≥0∞) + ρ + ρ := by
          gcongr
      _ = ((3 * ρ : ℝ≥0) : ℝ≥0∞) := by push_cast; ring
      _ ≤ ((R / 2 : ℝ≥0) : ℝ≥0∞) := by
          refine ENNReal.coe_le_coe.2 ?_
          rw [hρdef]
          rw [← NNReal.coe_le_coe]
          push_cast
          linarith [R.coe_nonneg]
  have hA' : wnorm (binomWeight a ρ) (subst pA (lift V)) ≤ 2 * ((CA.toNNReal : ℝ≥0) : ℝ≥0∞) :=
    (wnorm_subst_le (binomWeight_mul a ρ) (binomWeight_zero a ρ).le pA (lift V)).trans
      (tsum_norm_mul_pow_le hCA hsum)
  have hB' : wnorm (binomWeight a ρ) (subst pB (lift V)) ≤ 2 * ((CB.toNNReal : ℝ≥0) : ℝ≥0∞) :=
    (wnorm_subst_le (binomWeight_mul a ρ) (binomWeight_zero a ρ).le pB (lift V)).trans
      (tsum_norm_mul_pow_le hCB hsum)
  have hid : ‖ContinuousLinearMap.id ℝ (E →L[ℝ] E)‖ₑ ≤ 1 := by
    rw [← ofReal_norm]
    exact ENNReal.ofReal_le_one.2 ContinuousLinearMap.norm_id_le
  have key : a / ρ * 1 * (2 * CA.toNNReal) * ρ + a * (2 * CB.toNNReal) ≤ ρ := by
    have e : a / ρ * 1 * (2 * CA.toNNReal) * ρ + a * (2 * CB.toNNReal) = 2 * K * a := by
      rw [hK]
      field_simp
    rw [e, hadef, mul_div_assoc', div_le_iff₀ hK1]
    calc 2 * K * ρ ≤ 2 * K * ρ + ρ := le_self_add
      _ = ρ * (2 * K + 1) := by ring
  unfold phi rhs
  rw [it_add]
  calc wnorm (binomWeight a ρ) (it (conv (ContinuousLinearMap.id ℝ (E →L[ℝ] E))
        (subst pA (lift V)) (ds V)) + it (subst pB (lift V)))
      ≤ wnorm (binomWeight a ρ) (it (conv (ContinuousLinearMap.id ℝ (E →L[ℝ] E))
          (subst pA (lift V)) (ds V))) + wnorm (binomWeight a ρ) (it (subst pB (lift V))) :=
        wnorm_add_le _ _ _
    _ ≤ ((a / ρ : ℝ≥0) : ℝ≥0∞) * ‖ContinuousLinearMap.id ℝ (E →L[ℝ] E)‖ₑ *
          wnorm (binomWeight a ρ) (subst pA (lift V)) * wnorm (binomWeight a ρ) V +
          (a : ℝ≥0∞) * wnorm (binomWeight a ρ) (subst pB (lift V)) :=
        add_le_add (wnorm_it_conv_ds_le a ρ hρ _ _ _) (wnorm_it_le a ρ _)
    _ ≤ ((a / ρ : ℝ≥0) : ℝ≥0∞) * 1 * (2 * ((CA.toNNReal : ℝ≥0) : ℝ≥0∞)) * ρ +
          (a : ℝ≥0∞) * (2 * ((CB.toNNReal : ℝ≥0) : ℝ≥0∞)) := by
        gcongr
    _ = ((a / ρ * 1 * (2 * CA.toNNReal) * ρ + a * (2 * CB.toNNReal) : ℝ≥0) : ℝ≥0∞) := by
        push_cast
        ring
    _ ≤ ρ := ENNReal.coe_le_coe.2 key

/-- The formal solution of the coefficient recursion, with a positive radius of convergence. -/
theorem formalSolution {pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E)}
    {pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E} (hA : 0 < pA.radius) (hB : 0 < pB.radius) :
    ∃ V : ℕ × ℕ → E, ∃ r : ℝ≥0, 0 < r ∧ wnorm (fun m => (r : ℝ≥0∞) ^ (m.1 + m.2)) V < ∞ ∧
      (∀ k, V (0, k) = 0) ∧ dt V = rhs pA pB V := by
  obtain ⟨a, b, ρ, ha, hab, hρ, hφ⟩ := phi_bound hA hB
  set V : ℕ × ℕ → E := fun m => iter pA pB (m.1 + 1) m with hVdef
  have hVi : ∀ n, AgreeBelow n V (iter pA pB n) := fun n m hm =>
    iter_agree_le pA pB (show m.1 + 1 ≤ n by omega) m (Nat.lt_succ_self _)
  have hfix : phi pA pB V = V := by
    funext m
    have e : iter pA pB (m.1 + 1) = phi pA pB (iter pA pB m.1) :=
      Function.iterate_succ_apply' _ _ _
    rw [phi_agree (hVi m.1) m (Nat.lt_succ_self _), ← e]
  have hbd : ∀ n, wnorm (binomWeight a b) (iter pA pB n) ≤ ρ := by
    intro n
    induction n with
    | zero => simp [iter, wnorm]
    | succ n ih =>
      rw [show iter pA pB (n + 1) = phi pA pB (iter pA pB n) from
        Function.iterate_succ_apply' _ _ _]
      exact hφ _ ih
  have hVb : wnorm (binomWeight a b) V ≤ ρ := wnorm_le_of_agreeBelow hVi hbd
  refine ⟨V, a / 2, by positivity, ?_, fun k => ?_, ?_⟩
  · refine lt_of_le_of_lt ?_ (lt_of_le_of_lt hVb ENNReal.coe_lt_top)
    exact tsum_le_tsum fun m => by gcongr; exact pow_le_binomWeight hab m
  · rw [← hfix]
    rfl
  · conv_lhs => rw [← hfix]
    exact dt_it _

/-- A convergent double series solving the coefficient recursion sums to an analytic solution of
Vₜ = A(t,s,V) Vₛ + B(t,s,V), V(0,·) = 0, on a square about 0. -/
theorem sumSolves [CompleteSpace E] {A : (ℝ × ℝ) × E → E →L[ℝ] E} {B : (ℝ × ℝ) × E → E}
    {pA : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) (E →L[ℝ] E)}
    {pB : FormalMultilinearSeries ℝ ((ℝ × ℝ) × E) E} {rA rB : ℝ≥0∞}
    (hA : HasFPowerSeriesOnBall A pA 0 rA) (hB : HasFPowerSeriesOnBall B pB 0 rB)
    {V : ℕ × ℕ → E} {r : ℝ≥0} (hr : 0 < r)
    (hV : wnorm (fun m => (r : ℝ≥0∞) ^ (m.1 + m.2)) V < ∞)
    (hV0 : ∀ k, V (0, k) = 0) (hVe : dt V = rhs pA pB V) :
    ∃ ε > 0, AnalyticOnNhd ℝ (eval V) (Ioo (-ε) ε ×ˢ Ioo (-ε) ε) ∧
      (∀ q ∈ Ioo (-ε) ε ×ˢ Ioo (-ε) ε,
        fderiv ℝ (eval V) q (1, 0) = A (q, eval V q) (fderiv ℝ (eval V) q (0, 1)) +
          B (q, eval V q)) ∧
      ∀ s ∈ Ioo (-ε) ε, eval V (0, s) = 0 := sorry

/-- Quasilinear first-order Cauchy–Kovalevskaya with zero data about the origin, in the form
Vₜ = A(t,s,V) Vₛ + B(t,s,V), V(0,·) = 0, with A (operator-valued) and B analytic at 0.
Source: Evans, PDE, §4.6.3, Theorem 2; Folland, Introduction to PDE, Theorem 1.25. Proof: the
formal solution (`CK.formalSolution`) and its sum (`CK.sumSolves`). -/
theorem quasilinearZero [CompleteSpace E]
    {A : (ℝ × ℝ) × E → E →L[ℝ] E} {B : (ℝ × ℝ) × E → E}
    (hA : AnalyticAt ℝ A 0) (hB : AnalyticAt ℝ B 0) :
    ∃ ε > 0, ∃ W : ℝ × ℝ → E,
      AnalyticOnNhd ℝ W (Ioo (-ε) ε ×ˢ Ioo (-ε) ε) ∧
      (∀ q ∈ Ioo (-ε) ε ×ˢ Ioo (-ε) ε,
        fderiv ℝ W q (1, 0) = A (q, W q) (fderiv ℝ W q (0, 1)) + B (q, W q)) ∧
      ∀ r ∈ Ioo (-ε) ε, W (0, r) = 0 := by
  obtain ⟨pA, rA, hpA⟩ := hA
  obtain ⟨pB, rB, hpB⟩ := hB
  obtain ⟨V, r, hr, hV, hV0, hVe⟩ := formalSolution hpA.radius_pos hpB.radius_pos
  obtain ⟨ε, hε, h1, h2, h3⟩ := sumSolves hpA hpB hr hV hV0 hVe
  exact ⟨ε, hε, eval V, h1, h2, h3⟩

end CK

end QS
