module

public import QS.Proofs.FlatFrontierComponents
public import QS.Statements.IsodynamicJoinGeometry
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Analysis.SpecialFunctions.Pow.Complex
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FinCases

/-! B4.5, O.1–O.3 (M280 proofs/B4.5_E2b §5, B4.5_expansions §6, X186 sources §2).
The row coefficients are defined for all real trial slopes on a full collar. The equations
only apply on the matching open component. The bases in O.3 are arbitrary fixed meridian
parameters, so the two transverse derivatives there follow the flow of X. -/

@[expose] public section

namespace QS.FlatCollar

open Set
open scoped ContDiff

noncomputable section

/-- The complex frequency scale μ. -/
def modeMu (r : ℝ) (n : ℤ) : ℂ := slopeNorm r * (Complex.I * n)

/-- λ² = in in the scaled homogeneous variables of X186 rotation §3. -/
def modeRoot (n : ℤ) : ℂ := (Complex.I * n) ^ (1 / 2 : ℂ)

/-- Scalar components in the reference chart. -/
def fieldMode (d : FlatCollar) (g : E3 → ℝ) : Modes := modesOf fun z => (g (d.χ z) : ℂ)

/-- The scaled six-vector U of X186 sources §2. Here s = Xu - c B₀ Dd. -/
def obsU (d : FlatCollar) (G : E3 → E3) (n : ℤ) (y : ℝ × ℝ) : Fin 6 → ℂ :=
  let f := d.frame
  let v := d.departure
  let l := modeRoot n
  let x := d.base y
  let D := Complex.I * n
  let dn := d.fieldMode (f.d v) n
  let un := d.fieldMode (f.u v) n
  let e := d.chartT dn y + d.omega y * D * dn y
  let s := chartX un y - (f.ℓ x / f.ρ x ^ 2 : ℝ) * D * dn y
  ![d.fieldMode (f.y v) n y, dn y / l, un y / l, e / l ^ 2, s / l ^ 3,
    d.sourceMode G n y / l]

/-- The scaled source jet V. -/
def obsV (d : FlatCollar) (G : E3 → E3) (r : ℝ) (n : ℤ) (y : ℝ × ℝ) : Fin 3 → ℂ :=
  let σ := d.sigmaMode G n
  ![σ y, chartX σ y / modeMu r n, chartX (chartX σ) y / modeMu r n ^ 2]

/-- Phase difference relative to a base m₀. -/
def phaseDiff (θ γ : ℝ × ℝ → ℝ) (r m m₀ ψ : ℝ) :=
  phase θ γ r (ψ, m) - phase θ γ r (ψ, m₀)

/-- 𝒥 in (18), in exact-phase form. -/
def phaseShift (θ γ : ℝ × ℝ → ℝ) (r m m₀ ψ : ℝ) :=
  deriv (phaseDiff θ γ r m m₀) ψ / slopeNorm r

/-- Exact triangular matrix in (18). -/
def obsR (θ γ : ℝ × ℝ → ℝ) (r : ℝ) (n : ℤ) (m m₀ ψ : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  let j : ℂ := phaseShift θ γ r m m₀ ψ
  let e : ℂ := Complex.ofReal (deriv (deriv (phaseDiff θ γ r m m₀)) ψ) / (modeMu r n * slopeNorm r)
  !![1, 0, 0; -j, 1, 0; j ^ 2 - e, -2*j, 1]

/-- The leading row in (19), before transfer to the base. -/
def obsLeading (d : FlatCollar) (θ γ : ℝ × ℝ → ℝ) (i : ℕ) (r : ℝ)
    (y : ℝ × ℝ) : Fin 3 → ℂ :=
  let x := d.base y
  let Qc := (1 + d.frame.η x) / (2 * d.frame.ℓ x)
  let a : ℂ := ((-d.phaseCoeff θ γ r y / slopeNorm r) ^ i * Qc : ℝ)
  ![a * (d.phaseG θ γ r y / slopeNorm r ^ 2 : ℝ), 0, a]

end

/-- Seven raw reduced rows. -/
structure ObservationRows where
  A : Fin 7 → ℤ → ℝ × ℝ → Fin 6 → ℂ
  B : Fin 7 → ℝ → ℤ → ℝ × ℝ → Fin 3 → ℂ

/-- O.1 including the component-wise residual and (19). -/
structure Reduced (d : FlatCollar) (ε₀ : ℝ) (G : E3 → E3) (k' : ℤ × ℤ)
    (θ γ : ℝ × ℝ → ℝ) (W : ObservationRows) : Prop where
  eqn : d.ModeBoundOn 2 {p | ∃ J r, d.IsSlopeComponent ε₀ k' J r ∧ ∃ i,
    p = (J, fun n y => W.A i n y ⬝ᵥ d.obsU G n y + W.B i r n y ⬝ᵥ d.obsV G r n y)}
  bounds : ∀ j : ℕ, ∃ C : ℝ, 0 < C ∧ ∀ (i : Fin 7) (n : ℤ), n ≠ 0 → ∀ r : ℝ,
    ∀ y : ℝ × ℝ, y.1 ∈ Icc 0 ε₀ →
    ContDiffAt ℝ ∞ (W.A i n) y ∧ ContDiffAt ℝ ∞ (W.B i r n) y ∧
    ∀ a ≤ j,
      ‖iteratedFDeriv ℝ a (W.A i n) y‖ ≤ C * Real.sqrt |(n : ℝ)| ^ (max 5 (i.val + 4)) ∧
      ‖iteratedFDeriv ℝ a (fun z k => W.B i r n z k / modeMu r n ^ (i.val + 2) -
        d.obsLeading θ γ i.val r z k) y‖ ≤ C / (Real.sqrt |(n : ℝ)| * slopeNorm r)

/-- O.2, the consequence of eliminating U at m. Only the coefficients need differentiated
convergence in (20). The values of the residual are used on the matching component. -/
def Eliminated (d : FlatCollar) (ε₀ : ℝ) (G : E3 → E3) (k' : ℤ × ℤ) (θ γ : ℝ × ℝ → ℝ)
    (m : ℝ) : Prop :=
  ∃ ε₁ ∈ Ioc 0 ε₀, ∃ N : ℕ, ∃ C : ℝ, 0 < C ∧ ∃ B : ℝ → ℤ → ℝ → Fin 3 → ℂ,
    (∀ (r : ℝ) (n : ℤ), n ≠ 0 → (N : ℝ) ≤ |(n : ℝ)| → ∀ ψ ∈ Icc 0 ε₁,
      ContDiffAt ℝ ∞ (B r n) ψ ∧ ∀ a ≤ 18,
      ‖iteratedDeriv a (fun z => B r n z - d.obsLeading θ γ 6 r (z, m)) ψ‖ ≤
        C / (Real.sqrt |(n : ℝ)| * slopeNorm r)) ∧
    ∀ (a : ℕ) (δ : ℝ), 0 < δ → δ < 1 → ∃ K : ℝ, 0 < K ∧ ∃ η ∈ Ioc 0 ε₁,
      ∀ τ ∈ Ioc 0 η, ∀ J r, d.IsSlopeComponent ε₀ k' J r → ∀ n : ℤ,
        n ≠ 0 → (N : ℝ) ≤ |(n : ℝ)| → ∀ ψ ∈ J ∩ Icc 0 τ,
          |(n : ℝ)| ^ a * ‖B r n ψ ⬝ᵥ d.obsV G r n (ψ, m)‖ ≤ K * d.F τ ^ (2 - δ)

end QS.FlatCollar

namespace QS.FlatFrontierObservations

open Set FlatCollar

/-- **O.1**, the reduced rows, from R, G and S. -/
theorem reduced (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear)
    {d : FlatCollar} (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n)
    {ε₀ : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε₀ G) {k' : ℤ × ℤ} (_hk' : d.IsComplement k')
    {θ γ : ℝ × ℝ → ℝ} (_hθ : d.IsAngleLift ε₀ G k' θ γ) :
    ∃ ε₁ ∈ Ioc 0 ε₀, ∃ W, d.Reduced ε₁ G k' θ γ W := sorry

/-- **O.2**, row six after elimination at a point off the turns. -/
theorem eliminated (_hJ1 : IsodynamicJoinGeometry) (_hC : FlatFrontierEstimates)
    (_hJ2 : IsodynamicJoinShear) {d : FlatCollar} (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) {ε₀ : ℝ} {G : E3 → E3}
    (_hG : d.IsLevelMap ε₀ G) {k' : ℤ × ℤ} (_hk' : d.IsComplement k')
    {θ γ : ℝ × ℝ → ℝ} (_hθ : d.IsAngleLift ε₀ G k' θ γ) (m : ℝ)
    (_hm : d.frame.t (d.base (0, m)) ≠ 0) : d.Eliminated ε₀ G k' θ γ m := sorry

open Filter Topology
open scoped ContDiff

private theorem diff_deriv {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {g : ℝ → E} {x : ℝ} (hg : ContDiffAt ℝ ∞ g x) :
    DifferentiableAt ℝ (deriv g) x := by
  have hd : ContDiffAt ℝ ∞ (deriv g) x :=
    (hg.fderiv_right (by simp : ∞ + 1 ≤ ∞)).clm_apply contDiffAt_const
  exact hd.differentiableAt (by simp)

private theorem exp_diff {g : ℝ → ℂ} {a : ℝ → ℝ} (D : ℂ) {x : ℝ}
    (ha : DifferentiableAt ℝ a x) (hg : DifferentiableAt ℝ g x) :
    HasDerivAt (fun z => Complex.exp (-(D * a z)) * g z)
      (Complex.exp (-(D * a x)) * (deriv g x - D * deriv a x * g x)) x := by
  refine ((((ha.hasDerivAt.ofReal_comp.const_mul D).neg).cexp).mul hg.hasDerivAt).congr_deriv ?_
  simp only [Pi.neg_apply]
  ring

/-- Dephase a transverse jet through order two. -/
theorem phase_jet (f g : ℝ → ℂ) (a : ℝ → ℝ) (D : ℂ) {x : ℝ}
    (he : ∀ᶠ z in 𝓝 x, f z = Complex.exp (-(D * a z)) * g z)
    (ha : ContDiffAt ℝ ∞ a x) (hg : ContDiffAt ℝ ∞ g x) :
    Complex.exp (D * a x) * f x = g x ∧
    Complex.exp (D * a x) * deriv f x = deriv g x - D * deriv a x * g x ∧
    Complex.exp (D * a x) * deriv (deriv f) x =
      ((D * deriv a x) ^ 2 - D * deriv (deriv a) x) * g x -
      2 * D * deriv a x * deriv g x + deriv (deriv g) x := by
  have hfg : f =ᶠ[𝓝 x] fun z => Complex.exp (-(D * a z)) * g z := he
  have he' : deriv f =ᶠ[𝓝 x] fun z =>
      Complex.exp (-(D * a z)) * (deriv g z - D * deriv a z * g z) := by
    refine hfg.deriv.trans ?_
    filter_upwards [(ha.of_le (show 1 ≤ ∞ by simp)).eventually (by simp),
      (hg.of_le (show 1 ≤ ∞ by simp)).eventually (by simp)] with z h₁ h₂
    exact (exp_diff D h₁.differentiableAt_one h₂.differentiableAt_one).deriv
  have hd : HasDerivAt (fun z => deriv g z - D * deriv a z * g z)
      (deriv (deriv g) x - (D * deriv (deriv a) x * g x + D * deriv a x * deriv g x)) x :=
    (diff_deriv hg).hasDerivAt.sub (((diff_deriv ha).hasDerivAt.ofReal_comp.const_mul D).mul
      (hg.differentiableAt (by simp)).hasDerivAt)
  have he'' := he'.deriv_eq.trans (exp_diff D (ha.differentiableAt (by simp))
    hd.differentiableAt).deriv
  rw [hd.deriv] at he''
  rw [he'', he'.eq_of_nhds, hfg.eq_of_nhds, ← mul_assoc, ← mul_assoc, ← mul_assoc,
    ← Complex.exp_add, add_neg_cancel, Complex.exp_zero, one_mul, one_mul, one_mul]
  exact ⟨rfl, rfl, by ring⟩

private theorem transfer_algebra {D b : ℂ} (hD : D ≠ 0) (hb : b ≠ 0)
    {z u v w a p q j k : ℂ} (h₀ : z * u = a)
    (h₁ : z * v = p - D * j * a)
    (h₂ : z * w = ((D * j) ^ 2 - D * k) * a - 2 * D * j * p + q) :
    z • ![u, v / (b * D), w / (b * D) ^ 2] =
    (!![1, 0, 0; -(j / b), 1, 0; (j / b)^2 - k / (b * D * b), -2 * (j / b), 1] :
      Matrix (Fin 3) (Fin 3) ℂ).mulVec ![a, p / (b * D), q / (b * D) ^ 2] := by
  funext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_three, ← mul_div_assoc, h₀, h₁, h₂]
  all_goals field_simp
  all_goals ring

/-- **O.3**. Differentiate the exact phase twice on the open component. -/
theorem transfer {d : FlatCollar} (hv : d.Valid) {ε₀ : ℝ} {G : E3 → E3}
    (hG : d.IsLevelMap ε₀ G) {k' : ℤ × ℤ} (hk' : d.IsComplement k')
    {θ γ : ℝ × ℝ → ℝ} (hθ : d.IsAngleLift ε₀ G k' θ γ)
    {J : Set ℝ} {r : ℝ} (hJ : d.IsSlopeComponent ε₀ k' J r)
    {n : ℤ} (hn : n ≠ 0) {ψ : ℝ} (hψ : ψ ∈ J) (m m₀ : ℝ) :
    Complex.exp (Complex.I * n * (phaseDiff θ γ r m m₀ ψ : ℂ)) • d.obsV G r n (ψ, m) =
      (obsR θ γ r n m m₀ ψ).mulVec (d.obsV G r n (ψ, m₀)) := by
  let a := phaseDiff θ γ r m m₀
  let f (z : ℝ) := d.sigmaMode G n (z, m)
  let g (z : ℝ) := d.sigmaMode G n (z, m₀)
  have hn' : Complex.I * (n : ℂ) ≠ 0 :=
    mul_ne_zero Complex.I_ne_zero (by exact_mod_cast hn)
  have hb : (slopeNorm r : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (slopeNorm_pos r).ne'
  have he : ∀ᶠ z in 𝓝 ψ, f z = Complex.exp (-(Complex.I * n * a z)) * g z := by
    filter_upwards [hJ.open'.mem_nhds hψ] with z hz
    simpa only [a, phaseDiff, Complex.ofReal_sub, f, g, sigmaMode, sigma] using!
      FlatFrontierComponents.phase_mode hv hG hk' hθ hv.sigma_smooth.continuousOn
        hJ.sigma n (ψ := z) ⟨hz, hJ.mem_strip hz⟩ m m₀
  have hψ' := hJ.mem_strip hψ
  have hl (b : ℝ) : ContDiffAt ℝ ∞ (fun z => phase θ γ r (z, b)) ψ :=
    (hθ.phase_smooth r (y := (ψ, b)) hψ').comp ψ
      (contDiffAt_id.prodMk contDiffAt_const)
  have ha : ContDiffAt ℝ ∞ a ψ := (hl m).sub (hl m₀)
  have hg : ContDiffAt ℝ ∞ g ψ :=
    (hG.mode_smooth hv hv.sigma_smooth n (y := (ψ, m₀)) hψ').comp ψ
      (contDiffAt_id.prodMk contDiffAt_const)
  obtain ⟨h₀, h₁, h₂⟩ := phase_jet f g a (Complex.I * n) he ha hg
  unfold obsR phaseShift
  simp only [Complex.ofReal_div]
  exact transfer_algebra hn' hb h₀ h₁ h₂

end QS.FlatFrontierObservations
