module

public import QS.Proofs.ZeroMomentCore
public import QS.Proofs.ZeroMomentCurve

/-! The second-order frame of `B` on the unit-strength core (lane M243, companion 09; the analogue
of X156 (2) for `D²B`).

At `η l`, with the Frenet frame `(T, N, L)`, `k`, `τ`, `x = k'/k`, the core value `λ` of the
parallel current and `G₁ = dλ(N)`:
* `second_frame_tangent`: the mixed derivatives `D²B(T, ·)`, the tangential derivative of the
  first-order frame of M216 (`D²B(T, u) = (DB u)' - DB u'`).
* `second_frame_normal`: the transverse derivatives `D²B(N, N)`, `D²B(N, L)`, `D²B(L, L)`. Their
  `T` components come from `d(curl B)(a) = dλ(a) B + λ DB a` (`G`, `DG` vanish on `Γ`), their
  `N` components from `D²ζ = 0` (`ζ = ⟨β, B⟩` cubic, 06) with the full symmetry of `D²β`
  (`β = ∇(F/2 + p)`), so that `⟨D²β(a, b), T⟩ = ⟨D²β(T, a), b⟩ = ⟨(Dβ a)' - Dβ a', b⟩`, and their
  `L` components from `d(div B) = 0` and the axial curl component for `a = N`.
  The axial curl component for `a = L` is then the trace identity `k dλ(L) = 4E'` (M230).

Both are derived and checked symbolically in `swarm/M243/sym/frame2.py`; that script also checks
`k dλ(L) = 4E'` and `Φ = 4E + 3w` from the same data. -/

public section

namespace QS.ZeroMoment

open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {A₀ Ψ₀ σ : ℝ}

/-- The mixed second derivatives `D²B(T, T)`, `D²B(T, N)`, `D²B(T, L)` on the core:
`-2k² T + 2kx N + k(2τ - λ) L`, `2kx T + (2k² - λτ + 2τ² - x') N - (2τx + τ') L`,
`2kτ T - (2τx + τ') N + (λτ - 2τ² + x') L`. Open: differentiate `DB T = kN`,
`DB N = kT - xN + (λ - τ)L`, `DB L = -τN + xL` (M216, M230) along `η` and subtract
`DB T'`, `DB N'`, `DB L'` (Frenet). -/
theorem second_frame_tangent (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    (l : ℝ) :
    fderiv ℝ (fderiv ℝ B) (η l) (deriv η l) (deriv η l) =
        (-2 * Frenet.curvature η l ^ 2) • deriv η l +
          (2 * Frenet.curvature η l * xf η l) • Frenet.normal η l +
          (Frenet.curvature η l * (2 * Frenet.torsion η l - lam)) • Frenet.binormal η l ∧
    fderiv ℝ (fderiv ℝ B) (η l) (deriv η l) (Frenet.normal η l) =
        (2 * Frenet.curvature η l * xf η l) • deriv η l +
          (2 * Frenet.curvature η l ^ 2 - lam * Frenet.torsion η l +
            2 * Frenet.torsion η l ^ 2 - deriv (xf η) l) • Frenet.normal η l +
          (-2 * Frenet.torsion η l * xf η l - deriv (Frenet.torsion η) l) • Frenet.binormal η l ∧
    fderiv ℝ (fderiv ℝ B) (η l) (deriv η l) (Frenet.binormal η l) =
        (2 * Frenet.curvature η l * Frenet.torsion η l) • deriv η l +
          (-2 * Frenet.torsion η l * xf η l - deriv (Frenet.torsion η) l) • Frenet.normal η l +
          (lam * Frenet.torsion η l - 2 * Frenet.torsion η l ^ 2 + deriv (xf η) l) •
            Frenet.binormal η l := sorry

/-- The transverse second derivatives `D²B(N, N)`, `D²B(N, L)`, `D²B(L, L)` on the core, in
`k`, `x, x', x''`, `τ, τ', τ''`, `λ` and `G₁ = dλ(N)`. Open: see the module docstring. -/
theorem second_frame_normal (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    (l : ℝ) :
    fderiv ℝ (fderiv ℝ B) (η l) (Frenet.normal η l) (Frenet.normal η l) =
        (2 * Frenet.curvature η l ^ 2 - lam ^ 2 + 2 * Frenet.torsion η l ^ 2 -
            deriv (xf η) l) • deriv η l +
          ((-4 * Frenet.curvature η l ^ 2 * xf η l + 4 * lam * deriv (Frenet.torsion η) l -
              2 * Frenet.torsion η l ^ 2 * xf η l -
              10 * Frenet.torsion η l * deriv (Frenet.torsion η) l + 2 * xf η l ^ 3 -
              4 * xf η l * deriv (xf η) l + deriv (deriv (xf η)) l) /
            Frenet.curvature η l) • Frenet.normal η l +
          ((Frenet.curvature η l *
                (fderiv ℝ (parallelCurrentCoeff B) (η l) (Frenet.normal η l) +
                  Frenet.curvature η l * lam - 2 * Frenet.curvature η l * Frenet.torsion η l) +
              lam * Frenet.torsion η l ^ 2 - lam * xf η l ^ 2 - lam * deriv (xf η) l -
              2 * Frenet.torsion η l ^ 3 + 2 * Frenet.torsion η l * xf η l ^ 2 +
              4 * Frenet.torsion η l * deriv (xf η) l +
              2 * deriv (Frenet.torsion η) l * xf η l + deriv (deriv (Frenet.torsion η)) l) /
            Frenet.curvature η l) • Frenet.binormal η l ∧
    fderiv ℝ (fderiv ℝ B) (η l) (Frenet.normal η l) (Frenet.binormal η l) =
        (-lam * xf η l - 2 * Frenet.torsion η l * xf η l - deriv (Frenet.torsion η) l) •
            deriv η l +
          ((-2 * Frenet.curvature η l ^ 2 * Frenet.torsion η l + lam * Frenet.torsion η l ^ 2 -
              lam * xf η l ^ 2 - lam * deriv (xf η) l - 2 * Frenet.torsion η l ^ 3 +
              2 * Frenet.torsion η l * xf η l ^ 2 + 4 * Frenet.torsion η l * deriv (xf η) l +
              2 * deriv (Frenet.torsion η) l * xf η l + deriv (deriv (Frenet.torsion η)) l) /
            Frenet.curvature η l) • Frenet.normal η l +
          ((2 * Frenet.curvature η l ^ 2 * xf η l - 4 * lam * deriv (Frenet.torsion η) l +
              2 * Frenet.torsion η l ^ 2 * xf η l +
              10 * Frenet.torsion η l * deriv (Frenet.torsion η) l - 2 * xf η l ^ 3 +
              4 * xf η l * deriv (xf η) l - deriv (deriv (xf η)) l) /
            Frenet.curvature η l) • Frenet.binormal η l ∧
    fderiv ℝ (fderiv ℝ B) (η l) (Frenet.binormal η l) (Frenet.binormal η l) =
        (-2 * Frenet.torsion η l ^ 2 + deriv (xf η) l) • deriv η l +
          ((2 * Frenet.torsion η l ^ 2 * xf η l +
              2 * Frenet.torsion η l * deriv (Frenet.torsion η) l - 2 * xf η l ^ 3 -
              4 * xf η l * deriv (xf η) l - deriv (deriv (xf η)) l) /
            Frenet.curvature η l) • Frenet.normal η l +
          ((-lam * Frenet.torsion η l ^ 2 + lam * xf η l ^ 2 + lam * deriv (xf η) l +
              2 * Frenet.torsion η l ^ 3 - 2 * Frenet.torsion η l * xf η l ^ 2 -
              4 * Frenet.torsion η l * deriv (xf η) l -
              2 * deriv (Frenet.torsion η) l * xf η l - deriv (deriv (Frenet.torsion η)) l) /
            Frenet.curvature η l) • Frenet.binormal η l := sorry

end QS.ZeroMoment
