module

public import QS.Lib.TaylorFieldLaurent
public import QS.Lib.TaylorFieldAnalytic
public import QS.Lib.TaylorFieldReal
public import QS.Defs.Moments
import QS.Proofs.PeriodicMomentIdentities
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

section Formal

variable {A : Type*} [CommRing A] [Algebra ℝ A] [Inv A]

/-- The first moment `S = x y' - y x' + (E + r) y` for a derivative `D`. -/
noncomputable def fS (D : A → A) (E : ℝ) (x y : A) : A :=
  x * D y - y * D x + (algebraMap ℝ A E + (x ^ 2 + y ^ 2)) * y

/-- `G = g + w²/16 - (x' - 2y²)² - (y' + 2xy)² - λ S`. -/
noncomputable def fG (D : A → A) (E g lam : ℝ) (w x y : A) : A :=
  algebraMap ℝ A g + w ^ 2 * algebraMap ℝ A 16⁻¹ - (D x - 2 * y ^ 2) ^ 2 -
    (D y + 2 * x * y) ^ 2 - algebraMap ℝ A lam * fS D E x y

/-- The second moment `T = G/w - C y - m S'`. -/
noncomputable def fT (D : A → A) (E g lam Cc : ℝ) (w x y m : A) : A :=
  fG D E g lam w x y * w⁻¹ - algebraMap ℝ A Cc * y - m * D (fS D E x y)

/-- The system of X156/rigidity (1) with `w' = 2wx`, `m' = 2y/w` and `r = E - w/4`, for a
derivative `D` on a commutative `ℝ`-algebra. -/
structure IsMixedArcSystem (D : A → A) (E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ) (w x y m : A) : Prop where
  w_deriv : D w = 2 * w * x
  m_deriv : D m = 2 * y * w⁻¹
  energy : x ^ 2 + y ^ 2 = algebraMap ℝ A E - w * algebraMap ℝ A 4⁻¹
  first : D (D (fS D E x y)) =
    w * (algebraMap ℝ A p₁ + 2 * algebraMap ℝ A p₂ * m +
      algebraMap ℝ A p₃ * (m ^ 2 + w⁻¹ ^ 2)) - algebraMap ℝ A α
  second : D (fT D E g lam Cc w x y m) =
    w * (algebraMap ℝ A p₀ + 2 * algebraMap ℝ A p₁ * m +
      algebraMap ℝ A p₂ * (m ^ 2 + w⁻¹ ^ 2)) - algebraMap ℝ A β

variable {B : Type*} [CommRing B] [Algebra ℝ B] [Inv B]

omit [Inv A] [Inv B] in
theorem map_fS (φ : A →+* B) {D : A → A} {D' : B → B} (hD : ∀ a, φ (D a) = D' (φ a))
    (hc : ∀ r : ℝ, φ (algebraMap ℝ A r) = algebraMap ℝ B r) (E : ℝ) (x y : A) :
    φ (fS D E x y) = fS D' E (φ x) (φ y) := by
  simp only [fS, map_add, map_sub, map_mul, map_pow, hD, hc]

theorem map_fT (φ : A →+* B) {D : A → A} {D' : B → B} (hD : ∀ a, φ (D a) = D' (φ a))
    (hc : ∀ r : ℝ, φ (algebraMap ℝ A r) = algebraMap ℝ B r) (E g lam Cc : ℝ) (w x y m : A)
    (hinv : φ w⁻¹ = (φ w)⁻¹) :
    φ (fT D E g lam Cc w x y m) = fT D' E g lam Cc (φ w) (φ x) (φ y) (φ m) := by
  simp only [fT, fG, map_add, map_sub, map_mul, map_pow, map_ofNat, hD, hc, hinv,
    map_fS φ hD hc]

/-- Transport of the system along a ring homomorphism commuting with the derivatives, the real
constants and the inverse of `w`. -/
theorem IsMixedArcSystem.map {D : A → A} {D' : B → B} {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ}
    {w x y m : A} (h : IsMixedArcSystem D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m) (φ : A →+* B)
    (hD : ∀ a, φ (D a) = D' (φ a)) (hc : ∀ r : ℝ, φ (algebraMap ℝ A r) = algebraMap ℝ B r)
    (hinv : φ w⁻¹ = (φ w)⁻¹) :
    IsMixedArcSystem D' E g lam Cc α β p₀ p₁ p₂ p₃ (φ w) (φ x) (φ y) (φ m) where
  w_deriv := by
    have := congrArg φ h.w_deriv
    simpa only [hD, map_mul, map_ofNat] using this
  m_deriv := by
    have := congrArg φ h.m_deriv
    simpa only [hD, map_mul, map_ofNat, hinv] using this
  energy := by
    have := congrArg φ h.energy
    simpa only [map_add, map_sub, map_mul, map_pow, hc] using this
  first := by
    have := congrArg φ h.first
    simpa only [hD, map_fS φ hD hc, map_add, map_sub, map_mul, map_pow, map_ofNat, hc, hinv]
      using this
  second := by
    have := congrArg φ h.second
    simpa only [hD, map_fT φ hD hc E g lam Cc w x y m hinv, map_add, map_sub, map_mul, map_pow,
      map_ofNat, hc, hinv] using this

/-- X156/rigidity §2, display (2), in any field with a derivation: if `r = x² + y² ≠ 0` there is
`h` with `x' = (2y - h)y - w/4`, `y' = (h - 2y)x`, and then `S = r h + w y/2`, `S' = r h'` and
`G = g - (h + λ)S`. Only `w' = 2wx` and the energy relation are used. -/
theorem IsMixedArcSystem.exists_h {K : Type*} [Field K] [hK : CharZero K] [Algebra ℝ K] {D : K → K}
    (hadd : ∀ a b, D (a + b) = D a + D b) (hmul : ∀ a b, D (a * b) = D a * b + a * D b)
    (hc : ∀ c : ℝ, D (algebraMap ℝ K c) = 0) {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m : K}
    (h : IsMixedArcSystem D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m) (hr : x ^ 2 + y ^ 2 ≠ 0) :
    ∃ hh : K, D x = (2 * y - hh) * y - w * algebraMap ℝ K 4⁻¹ ∧ D y = (hh - 2 * y) * x ∧
      fS D E x y = (x ^ 2 + y ^ 2) * hh + w * y * algebraMap ℝ K 2⁻¹ ∧
      D (fS D E x y) = (x ^ 2 + y ^ 2) * D hh ∧
      fG D E g lam w x y = algebraMap ℝ K g - (hh + algebraMap ℝ K lam) * fS D E x y := by
  have hsub : ∀ a b, D (a - b) = D a - D b := fun a b => by
    have := hadd (a - b) b
    rw [sub_add_cancel] at this
    rw [this]
    ring
  have hsq : ∀ a, D (a ^ 2) = 2 * a * D a := fun a => by
    rw [sq, hmul]
    ring
  have c4 : algebraMap ℝ K 4⁻¹ = (4 : K)⁻¹ := by rw [map_inv₀, map_ofNat]
  have c2 : algebraMap ℝ K 2⁻¹ = (2 : K)⁻¹ := by rw [map_inv₀, map_ofNat]
  have c16 : algebraMap ℝ K 16⁻¹ = (16 : K)⁻¹ := by rw [map_inv₀, map_ofNat]
  -- derivative of the energy relation
  have hE : x * (D x + w / 4) + y * D y = 0 := by
    have h1 := congrArg D h.energy
    rw [hadd, hsq, hsq, hsub, hc, hmul, hc, h.w_deriv, c4] at h1
    linear_combination h1 / 2
  obtain ⟨hh, hh_def⟩ : ∃ hh : K, hh = 2 * y + (x * D y - y * (D x + w / 4)) / (x ^ 2 + y ^ 2) :=
    ⟨_, rfl⟩
  have hx' : D x = (2 * y - hh) * y - w / 4 := by
    rw [hh_def]
    field_simp
    linear_combination (4 * x) * hE
  have hy' : D y = (hh - 2 * y) * x := by
    rw [hh_def]
    field_simp
    linear_combination (4 * y) * hE
  have hS : fS D E x y = (x ^ 2 + y ^ 2) * hh + w * y / 2 := by
    have hen := h.energy
    rw [c4] at hen
    simp only [fS]
    rw [hx', hy']
    linear_combination (-y) * hen
  refine ⟨hh, by rw [hx', c4]; ring, hy', by rw [hS, c2]; ring, ?_, ?_⟩
  · rw [hS]
    have hr' : D (x ^ 2 + y ^ 2) = -(w * x) / 2 := by
      rw [hadd, hsq, hsq, hx', hy']
      ring
    have h2 : D (w * y / 2) = (D w * y + w * D y) / 2 := by
      rw [div_eq_mul_inv, hmul, hmul, ← c2, hc, c2]
      ring
    rw [hadd, hmul, hr', h2, h.w_deriv, hy']
    ring
  · simp only [fG]
    rw [c16, hS, hx', hy']
    ring

end Formal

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

Open. Source: graph 68049543 (ACCEPTED, X156 REVIEW verdict 5). Every step of §§2–4 is
differential algebra over the field generated by the data: transcendence degree, Newton–Puiseux
expansions over function fields, and §4's compact curve of `ℂ(ν, m, ν')`. Only constants `ℂ` of
the derivation and nonvanishing of `w, x, y` and of `1 + m_ν²` (real at the center) are used; all
hold here (`mixedArc_laurent`, `derivative_eq_zero_iff`). No analyticity is needed because the
conclusion is read off at the center (`mixed_arc_S_const_of_formal`). -/
theorem formal_mixed_arc_S_const {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m : ℝ⟦X⟧}
    (h : IsMixedArcSystem (d⁄dX) E g lam Cc α β p₀ p₁ p₂ p₃ w x y m) (hE : 0 < E)
    (hw : 0 < constantCoeff w) (hx : constantCoeff x ≠ 0) (hy : constantCoeff y ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) :
    d⁄dX (fS (d⁄dX) E x y) = 0 := sorry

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
