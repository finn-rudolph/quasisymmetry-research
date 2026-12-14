module

public import QS.Lib.TaylorFieldLaurent
public import QS.Lib.TaylorFieldAnalytic
public import QS.Lib.TaylorFieldReal
public import QS.Defs.Moments
public import QS.Proofs.MomentFieldSystem
import QS.Proofs.PeriodicMomentIdentities
import QS.Proofs.MomentFieldChain
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# The mixed arc of companion 10 at a real center (test of the Taylor field library, M207)

X156/rigidity §§2–4 argue in the differential field of germs of a mixed arc (`x y ≠ 0`, nonconstant
forcing polynomial). M204 stated this step as two open lemmas about a polynomial relation along the
whole arc, which needs real analyticity of the solution on the arc. Here the system is moved to
formal Taylor series at **each** real center `s₀` of the arc:

* `IsMixedArcSystem D …` is the system of X156 (1) with the energy relation, in any commutative
  `ℝ`-algebra with a map `D` (the derivative) and an inverse;
* `IsMixedArcSystem.map` transports it along a ring homomorphism commuting with `D`, the real
  constants and the inverse of `w`;
* `isMixedArcSystem_taylor`: the Taylor series at `s₀` of the data satisfy it in `ℝ⟦X⟧` with
  `D = d⁄dX`, and `w, x, y` have constant coefficients `w(s₀) > 0`, `x(s₀) ≠ 0`, `y(s₀) ≠ 0`;
* `mixedArc_laurent`: their images in the Laurent field `ℂ⸨X⸩` satisfy it with
  `LaurentSeries.derivative`, are fixed by conjugation, and `w, x, y, w', m'` are nonzero;
* `IsMixedArcSystem.exists_h`, `mixedArc_laurent_exists_h`: X156 §2 display (2) (the scalar `h`
  with `S = rh + wy/2`, `S' = rh'`, `G = g - (h+λ)S`) in any differential field, and in `ℂ⸨X⸩`;
* `formal_mixed_arc_S_const` (open): the formal statement of X156 §§2–4, `d⁄dX S = 0`;
* `mixed_arc_S_const_of_formal`: M204's `mixed_arc_S_const` (identical statement) from the formal
  lemma alone, by reading the constant coefficient at every center. No analyticity is needed;
* `mixed_arc_relation_of_formal`: M204's other form (one polynomial relation along the whole arc)
  needs in addition real analyticity of `m, w` on the arc, and nothing else.
-/

@[expose] public section

namespace QS.PeriodicMoment

open Filter Topology TaylorField
open scoped ContDiff


/-! ### Taylor series at a real center -/

section Taylor

open PowerSeries

variable {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m : ℝ → ℝ} {s₀ : ℝ}

theorem taylorSeries_eq_of_eqOn {f h : ℝ → ℝ} {U : Set ℝ} (hU : U ∈ 𝓝 s₀)
    (hfh : ∀ s ∈ U, f s = h s) : taylorSeries f s₀ = taylorSeries h s₀ :=
  taylorSeries_congr (Filter.eventuallyEq_of_mem hU hfh)

theorem taylorSeries_S (hx : ContDiffAt ℝ ∞ x s₀) (hy : ContDiffAt ℝ ∞ y s₀) :
    taylorSeries (Moments.S E x y) s₀ =
      fS (d⁄dX) E (taylorSeries x s₀) (taylorSeries y s₀) := by
  have hx' := contDiffAt_deriv hx
  have hy' := contDiffAt_deriv hy
  have e : Moments.S E x y =
      fun s => x s * deriv y s - y s * deriv x s + (E + (x s ^ 2 + y s ^ 2)) * y s := by
    funext s
    simp only [Moments.S, Moments.r]
  rw [e]
  simp (disch := first | assumption | fun_prop) only [taylorSeries_add, taylorSeries_sub,
    taylorSeries_mul, taylorSeries_pow, taylorSeries_const, taylorSeries_deriv]
  simp only [fS, PowerSeries.algebraMap_eq]

theorem taylorSeries_T (hw : ContDiffAt ℝ ∞ w s₀) (hx : ContDiffAt ℝ ∞ x s₀)
    (hy : ContDiffAt ℝ ∞ y s₀) (hm : ContDiffAt ℝ ∞ m s₀) (hS : ContDiffAt ℝ ∞ (Moments.S E x y) s₀)
    (hw0 : w s₀ ≠ 0) :
    taylorSeries (Moments.T E g lam Cc w x y m) s₀ =
      fT (d⁄dX) E g lam Cc (taylorSeries w s₀) (taylorSeries x s₀) (taylorSeries y s₀)
        (taylorSeries m s₀) := by
  have hx' := contDiffAt_deriv hx
  have hy' := contDiffAt_deriv hy
  have hS' := contDiffAt_deriv hS
  have e : Moments.T E g lam Cc w x y m = fun s =>
      (g + w s ^ 2 / 16 - (deriv x s - 2 * y s ^ 2) ^ 2 - (deriv y s + 2 * x s * y s) ^ 2 -
        lam * Moments.S E x y s) / w s - Cc * y s - m s * deriv (Moments.S E x y) s := by
    funext s
    simp only [Moments.T, Moments.G]
  rw [e]
  simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add,
    taylorSeries_sub, taylorSeries_mul, taylorSeries_pow, taylorSeries_const, taylorSeries_deriv,
    taylorSeries_div_const, taylorSeries_div, taylorSeries_S hx hy]
  simp only [fT, fG, PowerSeries.algebraMap_eq, map_ofNat]

/-- The Taylor series at any center of a mixed arc satisfy the formal system in `ℝ⟦X⟧`. -/
theorem isMixedArcSystem_taylor {a b : ℝ}
    (hw : ContDiff ℝ ∞ w) (hx : ContDiff ℝ ∞ x) (hy : ContDiff ℝ ∞ y) (hm : ContDiff ℝ ∞ m)
    (hpos : ∀ s ∈ Set.Ioo a b, 0 < w s)
    (hwd : ∀ s ∈ Set.Ioo a b, deriv w s = 2 * w s * x s)
    (hmd : ∀ s ∈ Set.Ioo a b, deriv m s = 2 * y s / w s)
    (hen : ∀ s ∈ Set.Ioo a b, Moments.r x y s = E - w s / 4)
    (h1 : ∀ s ∈ Set.Ioo a b, deriv (deriv (Moments.S E x y)) s =
      w s * (p₁ + 2 * p₂ * m s + p₃ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - α)
    (h2 : ∀ s ∈ Set.Ioo a b, deriv (Moments.T E g lam Cc w x y m) s =
      w s * (p₀ + 2 * p₁ * m s + p₂ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - β)
    (hs₀ : s₀ ∈ Set.Ioo a b) :
    IsMixedArcSystem (d⁄dX) E g lam Cc α β p₀ p₁ p₂ p₃ (taylorSeries w s₀) (taylorSeries x s₀)
      (taylorSeries y s₀) (taylorSeries m s₀) := by
  have hU : Set.Ioo a b ∈ 𝓝 s₀ := isOpen_Ioo.mem_nhds hs₀
  have hw0 : w s₀ ≠ 0 := (hpos s₀ hs₀).ne'
  have hw' : ContDiffAt ℝ ∞ w s₀ := hw.contDiffAt
  have hx' : ContDiffAt ℝ ∞ x s₀ := hx.contDiffAt
  have hy' : ContDiffAt ℝ ∞ y s₀ := hy.contDiffAt
  have hm' : ContDiffAt ℝ ∞ m s₀ := hm.contDiffAt
  have hS : ContDiffAt ℝ ∞ (Moments.S E x y) s₀ := (smooth_S_of hx hy).contDiffAt
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · have h := taylorSeries_eq_of_eqOn hU hwd
    simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_mul,
      taylorSeries_const, taylorSeries_deriv] at h
    simpa only [map_ofNat] using h
  · have h := taylorSeries_eq_of_eqOn hU hmd
    simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_mul,
      taylorSeries_const, taylorSeries_deriv, taylorSeries_div] at h
    simpa only [map_ofNat] using h
  · have h := taylorSeries_eq_of_eqOn hU hen
    have e : Moments.r x y = fun s => x s ^ 2 + y s ^ 2 := rfl
    rw [e] at h
    simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add,
      taylorSeries_sub, taylorSeries_pow, taylorSeries_const, taylorSeries_div_const] at h
    simpa only [PowerSeries.algebraMap_eq] using h
  · have h := taylorSeries_eq_of_eqOn hU h1
    simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add,
      taylorSeries_sub, taylorSeries_mul, taylorSeries_pow, taylorSeries_const, taylorSeries_inv,
      taylorSeries_deriv, taylorSeries_S hx' hy'] at h
    simpa only [PowerSeries.algebraMap_eq, map_mul, map_ofNat] using h
  · have h := taylorSeries_eq_of_eqOn hU h2
    simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add,
      taylorSeries_sub, taylorSeries_mul, taylorSeries_pow, taylorSeries_const, taylorSeries_inv,
      taylorSeries_deriv, taylorSeries_T hw' hx' hy' hm' hS hw0] at h
    simpa only [PowerSeries.algebraMap_eq, map_mul, map_ofNat] using h

/-- X156/rigidity §§2–4, formally at one real center: for real power series satisfying the
mixed-arc system with `w(0) > 0`, `x(0) ≠ 0`, `y(0) ≠ 0` and a nonconstant forcing polynomial,
the formal first moment is constant.

Source: graph 68049543 (ACCEPTED, X156 REVIEW verdict 5). Proof (lane M212): the arbitrary
formal data are sent into `ℂ⸨X⸩` by the injective `realToLaurent`, which commutes with the
derivative; there `w, x, y ≠ 0` and `x² + y² ≠ 0` (real series), and the field statement
`field_mixed_arc_S_const` (X156 §§2–4 in any differential field with constants `ℝ + ℝi`,
`QS/Proofs/MomentFieldChain.lean`) gives `D S = 0`. No analyticity is needed because the
conclusion is read off at the center (`mixed_arc_S_const_of_formal`). -/
theorem formal_mixed_arc_S_const {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m : ℝ⟦X⟧}
    (h : IsMixedArcSystem (d⁄dX) E g lam Cc α β p₀ p₁ p₂ p₃ w x y m) (hE : 0 < E)
    (hw : 0 < constantCoeff w) (hx : constantCoeff x ≠ 0) (hy : constantCoeff y ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) :
    d⁄dX (fS (d⁄dX) E x y) = 0 := by
  have hw0 : constantCoeff w ≠ 0 := hw.ne'
  have ne : ∀ {q : ℝ⟦X⟧}, constantCoeff q ≠ 0 → q ≠ 0 := fun hq h0 => hq (by rw [h0, map_zero])
  have hD : ∀ q : ℝ⟦X⟧, realToLaurent (d⁄dX q) = LaurentSeries.derivative ℂ (realToLaurent q) :=
    fun q => (derivative_realToLaurent q).symm
  have hsys := h.map realToLaurent hD realToLaurent_algebraMap (realToLaurent_inv hw0)
  have key := field_mixed_arc_S_const
    (hK := charZero_of_injective_algebraMap (algebraMap ℂ (LaurentSeries ℂ)).injective)
    laurent_isComplexConstants hsys hE (realToLaurent_ne_zero (ne hw0))
    (realToLaurent_ne_zero (ne hx)) (realToLaurent_ne_zero (ne hy))
    (realToLaurent_sq_add_sq_ne_zero fun h0 => ne hx h0.1) hp
  rw [← map_fS realToLaurent hD realToLaurent_algebraMap, ← hD] at key
  exact realToLaurent_injective (key.trans (map_zero _).symm)

/-- M204's `mixed_arc_S_const` (X156 §§2–4), with the identical statement, from the formal lemma
alone: at every center of the arc the Taylor series satisfy the formal system, so the Taylor
series of `S'` vanishes, and its constant coefficient is `S'(s₀)`. -/
theorem mixed_arc_S_const_of_formal (E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ) (w x y m : ℝ → ℝ)
    (a b : ℝ) (hw : ContDiff ℝ ∞ w) (hx : ContDiff ℝ ∞ x) (hy : ContDiff ℝ ∞ y)
    (hm : ContDiff ℝ ∞ m) (hE : 0 < E) (hpos : ∀ s ∈ Set.Ioo a b, 0 < w s)
    (hwd : ∀ s ∈ Set.Ioo a b, deriv w s = 2 * w s * x s)
    (hmd : ∀ s ∈ Set.Ioo a b, deriv m s = 2 * y s / w s)
    (hen : ∀ s ∈ Set.Ioo a b, Moments.r x y s = E - w s / 4)
    (h1 : ∀ s ∈ Set.Ioo a b, deriv (deriv (Moments.S E x y)) s =
      w s * (p₁ + 2 * p₂ * m s + p₃ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - α)
    (h2 : ∀ s ∈ Set.Ioo a b, deriv (Moments.T E g lam Cc w x y m) s =
      w s * (p₀ + 2 * p₁ * m s + p₂ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - β)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (_hab : a < b)
    (hxy : ∀ s ∈ Set.Ioo a b, x s ≠ 0 ∧ y s ≠ 0) :
    ∀ s ∈ Set.Ioo a b, deriv (Moments.S E x y) s = 0 := by
  intro s hs
  have hsys := isMixedArcSystem_taylor hw hx hy hm hpos hwd hmd hen h1 h2 hs
  have h := formal_mixed_arc_S_const hsys hE (by simpa using hpos s hs)
    (by simpa using (hxy s hs).1) (by simpa using (hxy s hs).2) hp
  rw [← taylorSeries_S hx.contDiffAt hy.contDiffAt, ← taylorSeries_deriv] at h
  exact eq_zero_of_taylorSeries_eq_zero h

/-- The form of M204's `mixed_arc_dependent` from a formal relation at one center: what it needs
beyond formal algebra is real analyticity of `m` and `w` on the arc (true for solutions of the
analytic system, not proved here; Mathlib has no analytic ODE theory). The route through
`mixed_arc_S_const_of_formal` does not need it. -/
theorem mixed_arc_relation_of_formal {a b : ℝ} (hm : AnalyticOnNhd ℝ m (Set.Ioo a b))
    (hw : AnalyticOnNhd ℝ w (Set.Ioo a b)) (hs₀ : s₀ ∈ Set.Ioo a b) (q : MvPolynomial (Fin 2) ℝ)
    (hq : MvPolynomial.eval₂ C ![taylorSeries m s₀, taylorSeries w s₀] q = 0) :
    ∀ s ∈ Set.Ioo a b, MvPolynomial.eval ![m s, w s] q = 0 := by
  have hF : ∀ i, AnalyticOnNhd ℝ (![m, w] i) (Set.Ioo a b) := by
    intro i
    fin_cases i
    · exact hm
    · exact hw
  have hT : (fun i => taylorSeries (![m, w] i) s₀) = ![taylorSeries m s₀, taylorSeries w s₀] := by
    funext i
    fin_cases i <;> rfl
  have h := eqOn_eval_of_formal q hF isPreconnected_Ioo hs₀ (by rw [hT]; exact hq)
  intro s hs
  have hs' : (fun i => ![m, w] i s) = ![m s, w s] := by
    funext i
    fin_cases i <;> rfl
  rw [← hs']
  exact h s hs

end Taylor

/-! ### The Laurent field `ℂ⸨X⸩` -/

section Laurent

open PowerSeries LaurentSeries

variable {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m : ℝ → ℝ} {s₀ : ℝ}

/-- At every center of a mixed arc, the images in the Laurent field `ℂ⸨X⸩` of the Taylor series
satisfy the system for the ordinary derivative, and `x, y` and the derivatives of `w` and `m`
are nonzero (`w` and `m` are nonconstant). They are fixed by conjugation
(`laurentConj_realToLaurent`), and the constants of the derivative are `ℂ`
(`derivative_eq_zero_iff`). -/
theorem mixedArc_laurent {a b : ℝ}
    (hw : ContDiff ℝ ∞ w) (hx : ContDiff ℝ ∞ x) (hy : ContDiff ℝ ∞ y) (hm : ContDiff ℝ ∞ m)
    (hpos : ∀ s ∈ Set.Ioo a b, 0 < w s)
    (hwd : ∀ s ∈ Set.Ioo a b, deriv w s = 2 * w s * x s)
    (hmd : ∀ s ∈ Set.Ioo a b, deriv m s = 2 * y s / w s)
    (hen : ∀ s ∈ Set.Ioo a b, Moments.r x y s = E - w s / 4)
    (h1 : ∀ s ∈ Set.Ioo a b, deriv (deriv (Moments.S E x y)) s =
      w s * (p₁ + 2 * p₂ * m s + p₃ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - α)
    (h2 : ∀ s ∈ Set.Ioo a b, deriv (Moments.T E g lam Cc w x y m) s =
      w s * (p₀ + 2 * p₁ * m s + p₂ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - β)
    (hxy : ∀ s ∈ Set.Ioo a b, x s ≠ 0 ∧ y s ≠ 0) (hs₀ : s₀ ∈ Set.Ioo a b) :
    IsMixedArcSystem (LaurentSeries.derivative ℂ (V := ℂ)) E g lam Cc α β p₀ p₁ p₂ p₃
      (realToLaurent (taylorSeries w s₀)) (realToLaurent (taylorSeries x s₀))
      (realToLaurent (taylorSeries y s₀)) (realToLaurent (taylorSeries m s₀)) ∧
    realToLaurent (taylorSeries w s₀) ≠ 0 ∧ realToLaurent (taylorSeries x s₀) ≠ 0 ∧
    realToLaurent (taylorSeries y s₀) ≠ 0 ∧
    LaurentSeries.derivative ℂ (realToLaurent (taylorSeries w s₀)) ≠ 0 ∧
    LaurentSeries.derivative ℂ (realToLaurent (taylorSeries m s₀)) ≠ 0 := by
  have hw0 : w s₀ ≠ 0 := (hpos s₀ hs₀).ne'
  have hsys := isMixedArcSystem_taylor hw hx hy hm hpos hwd hmd hen h1 h2 hs₀
  have hinv : realToLaurent (taylorSeries w s₀)⁻¹ = (realToLaurent (taylorSeries w s₀))⁻¹ :=
    realToLaurent_inv (by simpa using hw0)
  refine ⟨hsys.map realToLaurent (fun p => (derivative_realToLaurent p).symm)
    realToLaurent_algebraMap hinv, realToLaurent_ne_zero (taylorSeries_ne_zero hw0),
    realToLaurent_ne_zero (taylorSeries_ne_zero (hxy s₀ hs₀).1),
    realToLaurent_ne_zero (taylorSeries_ne_zero (hxy s₀ hs₀).2), ?_, ?_⟩
  · rw [derivative_realToLaurent]
    refine realToLaurent_ne_zero (derivative_taylorSeries_ne_zero ?_)
    rw [hwd s₀ hs₀]
    exact mul_ne_zero (mul_ne_zero two_ne_zero hw0) (hxy s₀ hs₀).1
  · rw [derivative_realToLaurent]
    refine realToLaurent_ne_zero (derivative_taylorSeries_ne_zero ?_)
    rw [hmd s₀ hs₀]
    exact div_ne_zero (mul_ne_zero two_ne_zero (hxy s₀ hs₀).2) hw0

/-- X156 §2 (2) at a center of a mixed arc, in `ℂ⸨X⸩`: the scalar `h` exists in the Laurent
field because `r = x² + y²` is nonzero there (real series, `x(s₀) ≠ 0`). -/
theorem mixedArc_laurent_exists_h {a b : ℝ}
    (hw : ContDiff ℝ ∞ w) (hx : ContDiff ℝ ∞ x) (hy : ContDiff ℝ ∞ y) (hm : ContDiff ℝ ∞ m)
    (hpos : ∀ s ∈ Set.Ioo a b, 0 < w s)
    (hwd : ∀ s ∈ Set.Ioo a b, deriv w s = 2 * w s * x s)
    (hmd : ∀ s ∈ Set.Ioo a b, deriv m s = 2 * y s / w s)
    (hen : ∀ s ∈ Set.Ioo a b, Moments.r x y s = E - w s / 4)
    (h1 : ∀ s ∈ Set.Ioo a b, deriv (deriv (Moments.S E x y)) s =
      w s * (p₁ + 2 * p₂ * m s + p₃ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - α)
    (h2 : ∀ s ∈ Set.Ioo a b, deriv (Moments.T E g lam Cc w x y m) s =
      w s * (p₀ + 2 * p₁ * m s + p₂ * (m s ^ 2 + (w s)⁻¹ ^ 2)) - β)
    (hxy : ∀ s ∈ Set.Ioo a b, x s ≠ 0 ∧ y s ≠ 0) (hs₀ : s₀ ∈ Set.Ioo a b) :
    ∃ hh : ℂ⸨X⸩,
      let D : ℂ⸨X⸩ → ℂ⸨X⸩ := LaurentSeries.derivative ℂ (V := ℂ)
      let W := realToLaurent (taylorSeries w s₀)
      let X' := realToLaurent (taylorSeries x s₀)
      let Y := realToLaurent (taylorSeries y s₀)
      D X' = (2 * Y - hh) * Y - W * algebraMap ℝ ℂ⸨X⸩ 4⁻¹ ∧ D Y = (hh - 2 * Y) * X' ∧
      fS D E X' Y = (X' ^ 2 + Y ^ 2) * hh + W * Y * algebraMap ℝ ℂ⸨X⸩ 2⁻¹ ∧
      D (fS D E X' Y) = (X' ^ 2 + Y ^ 2) * D hh ∧
      fG D E g lam W X' Y = algebraMap ℝ ℂ⸨X⸩ g - (hh + algebraMap ℝ ℂ⸨X⸩ lam) * fS D E X' Y := by
  obtain ⟨hsys, -, -, -, -, -⟩ :=
    mixedArc_laurent hw hx hy hm hpos hwd hmd hen h1 h2 hxy hs₀
  have hc : ∀ c : ℝ, LaurentSeries.derivative ℂ (V := ℂ) (algebraMap ℝ ℂ⸨X⸩ c) = 0 := by
    intro c
    rw [← realToLaurent_algebraMap, derivative_realToLaurent, PowerSeries.algebraMap_eq,
      PowerSeries.derivative_C, map_zero]
  have hr : realToLaurent (taylorSeries x s₀) ^ 2 + realToLaurent (taylorSeries y s₀) ^ 2 ≠ 0 :=
    realToLaurent_sq_add_sq_ne_zero fun h0 => taylorSeries_ne_zero (hxy s₀ hs₀).1 h0.1
  exact hsys.exists_h (hK := charZero_of_injective_algebraMap (algebraMap ℂ ℂ⸨X⸩).injective)
    (fun a b => map_add _ a b) (fun a b => derivative_mul a b) hc hr

end Laurent

end QS.PeriodicMoment
