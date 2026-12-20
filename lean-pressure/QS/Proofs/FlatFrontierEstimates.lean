module

public import QS.Statements.FlatFrontierEstimates
import QS.Proofs.FlatFrontierEstimatesRules

/-! C, M280 proofs/B4.5 §§1–3. The assembly of the five parts.
The generic closure rules 1, 2 and 5 are in `FlatFrontierEstimatesRules`.
None of the parts reads the flux jets: they use only `FlatCollar.Valid`. -/

namespace QS.FlatCollar

open Set

/-! ### Open parts, each with its exact statement -/

/-- C.1. The departure is flat on the join, so the slab maxima decay faster than any power.
Source: B4.5 §3.3, "Proof of C.1": Taylor along the `r`-lines of the chart, from the vanishing
jet of `Z - R` on the join (known side below and continuity of derivatives). -/
public theorem departure_flat (d : FlatCollar) (hd : d.Valid) :
    ∀ M : ℕ, ∃ C : ℝ, 0 < C ∧ ∀ τ ∈ Ioc 0 d.ε, d.F τ ≤ C * τ ^ M := sorry

/-- C.2. Interpolation, B4.5 §3.3 I1–I3, with the order of choices given there. -/
public theorem departure_bound (d : FlatCollar) (hd : d.Valid) :
    d.VectorBound 1 d.departure := sorry

/-- C.3, first item: the flux minus its rotation average. -/
public theorem mean_bound (d : FlatCollar) (hd : d.Valid) :
    d.ScalarBound 1 (d.Ψ - d.mean) := sorry

/-- C.3, second item: the field minus the reference field. -/
public theorem star_bound (d : FlatCollar) (hd : d.Valid) :
    d.VectorBound 1 (d.B - d.star) := sorry

/-- C.3, third item: `σ_a = -div v` (B4.1d). -/
public theorem sigma_bound (d : FlatCollar) (hd : d.Valid) :
    d.ScalarBound 1 (translationSigma d.B d.Z) := sorry

/-- C.3, fourth item: the source `h_a = -λ / w`. -/
public theorem source_bound (d : FlatCollar) (hd : d.Valid) :
    d.ScalarBound 1 d.source := sorry

/-- C.5. The rotating mean is quadratic: B4.5 §3.3, "Proof of C.5". -/
public theorem rotatingMean_bound (d : FlatCollar) (hd : d.Valid) :
    ∀ γ ∈ Ioo (0 : ℝ) 1, ∃ C : ℝ, 0 < C ∧ ∃ η ∈ Ioc 0 d.ε,
      ∀ τ ∈ Ioc 0 η, ∀ x ∈ d.slab τ, ‖d.rotatingMean x‖ ≤ C * d.F τ ^ (2 - γ) := sorry

/-- Rule 3, smooth substitution. Generic: it needs only `0 ≤ F` and `F → 0` on short slabs. -/
public theorem smoothSubstitution_of (d : FlatCollar) (hF0 : ∀ τ ∈ Ioc 0 d.ε, 0 ≤ d.F τ)
    (hF : ∀ c > 0, ∃ η ∈ Ioc 0 d.ε, ∀ τ ∈ Ioc 0 η, d.F τ ≤ c) :
    d.SmoothSubstitution := sorry

/-- Rule 4, azimuthal Fourier coefficients. Generic: no condition on `F`. -/
public theorem modes_of (d : FlatCollar) :
    ∀ k : ℝ, k = 1 ∨ k = 2 → ∀ S : Set Signal, d.Bound k S →
    (∀ f ∈ S, ∀ r ∈ Icc 0 d.ε, ∀ m : ℝ,
      Function.Periodic (fun φ => f (r, m, φ)) (2 * Real.pi)) →
    d.ModeBound k (modesOf '' S) := sorry

/-- Rule 6, displaced evaluation. It reads the chart (compactness of the slab, bounded inverse
of its differential), so it is stated for a valid collar. -/
public theorem displacedEvaluation_of (d : FlatCollar) (hd : d.Valid) :
    d.DisplacedEvaluation := sorry

/-! ### Assembly -/

/-- Slab maxima are nonnegative. -/
public theorem F_nonneg (d : FlatCollar) (hd : d.Valid) : ∀ τ ∈ Ioc 0 d.ε, 0 ≤ d.F τ := by
  intro τ hτ
  obtain ⟨x, -, hx⟩ := (hd.maximum τ hτ).1
  rw [← hx]
  exact norm_nonneg _

/-- Slab maxima tend to zero, from C.1 with `M = 1`. -/
public theorem F_small (d : FlatCollar) (hd : d.Valid) :
    ∀ c > 0, ∃ η ∈ Ioc 0 d.ε, ∀ τ ∈ Ioc 0 η, d.F τ ≤ c := by
  intro c hc
  obtain ⟨C, hC, h⟩ := departure_flat d hd 1
  refine ⟨min d.ε (c / C), ⟨lt_min hd.width (div_pos hc hC), min_le_left _ _⟩, fun τ hτ => ?_⟩
  have h1 := h τ ⟨hτ.1, hτ.2.trans (min_le_left _ _)⟩
  rw [pow_one] at h1
  calc d.F τ ≤ C * τ := h1
    _ ≤ C * (c / C) := mul_le_mul_of_nonneg_left (hτ.2.trans (min_le_right _ _)) hC.le
    _ = c := by field_simp

/-- C.4, the six closure rules. -/
public theorem closureRules_of (d : FlatCollar) (hd : d.Valid) : d.ClosureRules where
  add k _ := bound_add d k
  coeff k _ := bound_coeff d k
  diff k _ := bound_diff d k
  mode_add k _ := modeBound_add d k
  mode_coeff k _ := modeBound_coeff d k
  mode_diff k _ := modeBound_diff d k
  product := bound_product d (F_nonneg d hd)
  weaken := bound_weaken d (F_nonneg d hd) (F_small d hd 1 one_pos)
  smooth := smoothSubstitution_of d (F_nonneg d hd) (F_small d hd)
  modes := modes_of d
  polynomial k _ := modeBound_polynomial d k
  displace := displacedEvaluation_of d hd

end QS.FlatCollar

open QS.FlatCollar in
public theorem QS.FlatFrontierEstimates.proof : QS.FlatFrontierEstimates := by
  intro d hd _
  exact ⟨departure_flat d hd, departure_bound d hd, mean_bound d hd, star_bound d hd,
    sigma_bound d hd, source_bound d hd, closureRules_of d hd, rotatingMean_bound d hd⟩
