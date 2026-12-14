module

public import QS.Proofs.MomentForcing
public import QS.Proofs.ZeroMomentTraceCore
public import QS.Proofs.ZeroMomentTraceCurrent
import QS.Proofs.MomentForcingJet
import QS.Proofs.ZeroMomentTransport
import QS.Proofs.ZeroMomentTraceCalculus
import QS.Proofs.ZeroMomentFields
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! The quartic forcing substituted into the trace identity (lane M242, companion 09; X156 (4),
(7), (8)).

M230's `laplacian_accel_field` holds on all of `U` for a fixed oriented orthonormal frame
`(t, n, t × n)`:
`Σ_u D²ζ(u, u) = R + ⟨β, ΔB⟩`, `R = d(tr (DB)²)(B) + d(Σ_u |DB u|²)(B) + 2 Σ_u ⟨DB DB u, DB u⟩`
(`traceRest`). Differentiating at a core point `η l` along `v`:
* the left side is `quartic_forcing_V` / `quartic_forcing_Z` (`MomentForcing`);
* `d⟨β, ΔB⟩(v) = -d(Vλ)(v) - 3k⟨N, v⟩ Vλ` (M230, `fderiv_inner_accel_laplacianFrame_param`),
  and `Vλ = 0` on `Γ` (M216, `binormal_current`).

Hence (`fderiv_traceRest_V`, `fderiv_traceRest_Z`)
`dR(V) = -8 w (p₁ + 2p₂m + p₃(m² + w⁻²)) + V(Vλ)`,
`dR(Z) = -8 w (p₀ + 2p₁m + p₂(m² + w⁻²)) + Z(Vλ)`,
with `(p₀, p₁, p₂, p₃) = 3/A₀ (b₄, c₄, d₄, e₄)`, `Z = W - mV`. So the two open moment equations
`first_moment`, `second_moment` follow from `dR(V) = -8 S''` and `dR(Z) = -8 𝒯'` alone
(`first_moment_of_traceRest`, `second_moment_of_traceRest`); these two identities are part (b). -/

public section

namespace QS.MomentForcing

open scoped ContDiff Topology
open Set Filter
open ZeroMoment

/-- The right side of `laplacian_accel_field` without `⟨β, ΔB⟩`:
`d(tr (DB)²)(B) + d(Σ_u |DB u|²)(B) + 2 Σ_u ⟨DB DB u, DB u⟩` over the frame `(t, n, t × n)`. -/
@[expose] noncomputable def traceRest (B : E3 → E3) (t n : E3) (z : E3) : ℝ :=
  fderiv ℝ (traceSq B) z (B z) + fderiv ℝ (frobFrame B t n) z (B z) +
    2 * (inner ℝ (fderiv ℝ B z (fderiv ℝ B z t)) (fderiv ℝ B z t) +
      inner ℝ (fderiv ℝ B z (fderiv ℝ B z n)) (fderiv ℝ B z n) +
      inner ℝ (fderiv ℝ B z (fderiv ℝ B z (cross t n))) (fderiv ℝ B z (cross t n)))

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {A₀ Ψ₀ σ : ℝ}

/-- `laplacian_accel_field` rearranged: `R = Σ_u D²ζ(u, u) - ⟨β, ΔB⟩` on `U`. -/
theorem traceRest_eq {p : E3 → ℝ} (hE : IsEquilibrium U B p) {z : E3} (hz : z ∈ U) {t n : E3}
    (ht : ‖t‖ = 1) (hn : ‖n‖ = 1) (htn : inner ℝ t n = 0) :
    traceRest B t n z =
      (fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z t t +
        fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z n n +
        fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z (cross t n) (cross t n)) -
      inner ℝ (fieldAccel B z) (laplacianFrame B t n z) := by
  rw [laplacian_accel_field hE hz ht hn htn, traceRest, laplacianFrame]
  ring

section Core

variable (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
  (hη : IsAxisParam Γ B η P)
include H hη

/-- The derivative of `R` at `η l` along any `v`: the derivative of the frame sum of `D²ζ`
plus `d(Vλ)(v) + 3k⟨N, v⟩ Vλ`. -/
theorem fderiv_traceRest (l : ℝ) {t n : E3} (ht : ‖t‖ = 1) (hn : ‖n‖ = 1)
    (htn : inner ℝ t n = 0) (v : E3) :
    fderiv ℝ (traceRest B t n) (η l) v =
      fderiv ℝ (fun z => fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z t t +
          fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z n n +
          fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z (cross t n)
            (cross t n)) (η l) v +
        fderiv ℝ (Moments.Vlambda B) (η l) v +
        3 * Moments.Vlambda B (η l) * (Frenet.curvature η l * inner ℝ (Frenet.normal η l) v) := by
  have hE := H.equilibrium
  have hxU := H.subset (hη.mem l)
  have hU := hE.isOpen.mem_nhds hxU
  -- the left side of the trace identity is differentiable
  have hζ : ContDiffAt ℝ ∞ (fun y => inner ℝ (fieldAccel B y) (B y)) (η l) :=
    ((contDiffOn_fieldAccel hE).inner ℝ hE.field_smooth).contDiffAt hU
  have hd2 : DifferentiableAt ℝ (fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))))
      (η l) :=
    ((hζ.fderiv_right (m := ∞) (by simp)).fderiv_right (m := 1) (by simp)).differentiableAt
      (by simp)
  have hu : ∀ u : E3, DifferentiableAt ℝ
      (fun z => fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z u u) (η l) :=
    fun u => differentiableAt_apply_const (differentiableAt_apply_const hd2 u) u
  have hL : DifferentiableAt ℝ
      (fun z => fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z t t +
        fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z n n +
        fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z (cross t n) (cross t n))
      (η l) := ((hu t).fun_add (hu n)).fun_add (hu (cross t n))
  -- so is `⟨β, ΔB⟩`
  have hBx : ContDiffAt ℝ ∞ B (η l) := hE.field_smooth.contDiffAt hU
  have hDD : DifferentiableAt ℝ (fderiv ℝ (fderiv ℝ B)) (η l) :=
    ((hBx.fderiv_right (m := ∞) (by simp)).fderiv_right (m := 1) (by simp)).differentiableAt
      (by simp)
  have hw : ∀ u : E3, DifferentiableAt ℝ (fun z => fderiv ℝ (fderiv ℝ B) z u u) (η l) :=
    fun u => differentiableAt_apply_const (differentiableAt_apply_const hDD u) u
  have hΔ : DifferentiableAt ℝ (laplacianFrame B t n) (η l) := by
    show DifferentiableAt ℝ (fun z => fderiv ℝ (fderiv ℝ B) z t t + fderiv ℝ (fderiv ℝ B) z n n +
      fderiv ℝ (fderiv ℝ B) z (cross t n) (cross t n)) (η l)
    exact ((hw t).fun_add (hw n)).fun_add (hw (cross t n))
  have hβ : DifferentiableAt ℝ (fieldAccel B) (η l) :=
    ((contDiffOn_fieldAccel hE).contDiffAt hU).differentiableAt (by simp)
  have hQ : DifferentiableAt ℝ (fun z => inner ℝ (fieldAccel B z) (laplacianFrame B t n z))
      (η l) := hβ.inner ℝ hΔ
  -- `R = Σ_u D²ζ(u, u) - ⟨β, ΔB⟩` near `η l`
  have hev : traceRest B t n =ᶠ[𝓝 (η l)] fun z =>
      (fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z t t +
        fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z n n +
        fderiv ℝ (fderiv ℝ (fun y => inner ℝ (fieldAccel B y) (B y))) z (cross t n) (cross t n)) -
      inner ℝ (fieldAccel B z) (laplacianFrame B t n z) := by
    filter_upwards [hU] with z hz
    exact traceRest_eq hE hz ht hn htn
  rw [hev.fderiv_eq, fderiv_fun_sub hL hQ, ContinuousLinearMap.sub_apply,
    fderiv_inner_accel_laplacianFrame_param H hη l ht hn htn v]
  ring

/-- X156 (4) and (7) along `V`: `dR(V) = -8 w (p₁ + 2p₂m + p₃(m² + w⁻²)) + V(Vλ)` at `η l`. -/
theorem fderiv_traceRest_V {m : ℝ → ℝ} {a₄ b₄ c₄ d₄ e₄ : ℝ}
    (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) {t n : E3} (ht : ‖t‖ = 1)
    (hn : ‖n‖ = 1) (htn : inner ℝ t n = 0) :
    fderiv ℝ (traceRest B t n) (η l) (Moments.V B (η l)) =
      -8 * (wf η l * (3 / A₀ * c₄ + 2 * (3 / A₀ * d₄) * m l +
        3 / A₀ * e₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2))) +
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.V B (η l)) := by
  rw [fderiv_traceRest H hη l ht hn htn, quartic_forcing_V H hη hQ l ht hn htn,
    binormal_current H (η l) (hη.mem l)]
  ring

/-- X156 (4) and (7) along `Z = W - mV`: `dR(Z) = -8 w (p₀ + 2p₁m + p₂(m² + w⁻²)) + Z(Vλ)` at
`η l`. -/
theorem fderiv_traceRest_Z {m : ℝ → ℝ} {a₄ b₄ c₄ d₄ e₄ : ℝ}
    (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) {t n : E3} (ht : ‖t‖ = 1)
    (hn : ‖n‖ = 1) (htn : inner ℝ t n = 0) :
    fderiv ℝ (traceRest B t n) (η l) (Moments.W η l - m l • Moments.V B (η l)) =
      -8 * (wf η l * (3 / A₀ * b₄ + 2 * (3 / A₀ * c₄) * m l +
        3 / A₀ * d₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2))) +
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.W η l - m l • Moments.V B (η l)) := by
  rw [fderiv_traceRest H hη l ht hn htn, quartic_forcing_Z H hη hQ l ht hn htn,
    binormal_current H (η l) (hη.mem l)]
  ring

/-- `first_moment` (X156 (8), first row) at `l` from part (b) along `V`: `dR(V) = -8 S''`. -/
theorem first_moment_of_traceRest {lam E : ℝ} {m : ℝ → ℝ} {a₄ b₄ c₄ d₄ e₄ : ℝ}
    (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) {t n : E3} (ht : ‖t‖ = 1)
    (hn : ‖n‖ = 1) (htn : inner ℝ t n = 0)
    (hb : fderiv ℝ (traceRest B t n) (η l) (Moments.V B (η l)) =
      -8 * deriv (deriv (Moments.S E (xf η) (yf η lam))) l) :
    deriv (deriv (Moments.S E (xf η) (yf η lam))) l =
      wf η l * (3 / A₀ * c₄ + 2 * (3 / A₀ * d₄) * m l +
        3 / A₀ * e₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)) -
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.V B (η l)) / 8 := by
  have h := fderiv_traceRest_V H hη hQ l ht hn htn
  linarith

/-- `second_moment` (X156 (8), second row) at `l` from part (b) along `Z = W - mV`:
`dR(Z) = -8 𝒯'`. -/
theorem second_moment_of_traceRest {lam γ E : ℝ} {m : ℝ → ℝ} {a₄ b₄ c₄ d₄ e₄ : ℝ}
    (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) {t n : E3} (ht : ‖t‖ = 1)
    (hn : ‖n‖ = 1) (htn : inner ℝ t n = 0)
    (hb : fderiv ℝ (traceRest B t n) (η l) (Moments.W η l - m l • Moments.V B (η l)) =
      -8 * deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) (wf η) (xf η)
        (yf η lam) m) l) :
    deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) (wf η) (xf η)
        (yf η lam) m) l =
      wf η l * (3 / A₀ * b₄ + 2 * (3 / A₀ * c₄) * m l +
        3 / A₀ * d₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)) -
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.W η l - m l • Moments.V B (η l)) / 8 := by
  have h := fderiv_traceRest_Z H hη hQ l ht hn htn
  linarith

end Core

end QS.MomentForcing
