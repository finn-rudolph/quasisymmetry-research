module

public import QS.Defs.FieldFunctions
public import QS.Defs.TStarTerms
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! The profile `(h, w)` of a vector field `B` near the point `(F, G) = (1, 0)`: `H = h(F, G)` and `W = w(F, G)` on
an open set. The fourteen constants of the reduced system as functions of a profile. The normalization
`(B/b, b u)` of a pair. A profile is a germ at `(1, 0)`: the statements quantify over `(U, h, w)`; that the
constants do not depend on the choice is a theorem (M156 Prop. `prop:box` (a)), not part of a definition.
Source: `swarm/M156/composition.tex` §1 (a flow box, the thirteen constants), §2 (the normalization, after
Prop. `prop:field`), §4 (`δ`); `statements/N_proof_nodes.md` §3-4 (Constants). -/

@[expose] public section

namespace QS

open scoped ContDiff

noncomputable section

/-- `(U, h, w)` is a profile of the field `B`: on the open set `U`, `W ≠ 0`, `H = h(F, G)` and `W = w(F, G)`;
the functions `h`, `w` of two real variables are C^∞ at `(1, 0)` and `w(1, 0) ≠ 0`.
(With `B` curl-free and divergence-free on `U`, this is a flow box of M156 §1; the point `(1, 0)` is the value of
`(F, G)` on a field line in `U` on which `|B| = 1`.) -/
structure IsProfile (B : E3 → E3) (U : Set E3) (h w : ℝ × ℝ → ℝ) : Prop where
  isOpen : IsOpen U
  W_ne_zero : ∀ x ∈ U, fieldW B x ≠ 0
  H_eq : ∀ x ∈ U, fieldH B x = h (fieldF B x, fieldG B x)
  W_eq : ∀ x ∈ U, fieldW B x = w (fieldF B x, fieldG B x)
  contDiffAt_h : ContDiffAt ℝ ∞ h ((1 : ℝ), (0 : ℝ))
  contDiffAt_w : ContDiffAt ℝ ∞ w ((1 : ℝ), (0 : ℝ))
  w_ne_zero : w ((1 : ℝ), (0 : ℝ)) ≠ 0

/-- The mixed partial derivative `∂_F^i ∂_G^j f (p)` of a function `f(F, G)` of two real variables: the derivative
of order `i + j` of `f` at `p`, applied to `i` copies of `(1, 0)` and `j` copies of `(0, 1)`. -/
def partialFG (f : ℝ × ℝ → ℝ) (i j : ℕ) (p : ℝ × ℝ) : ℝ :=
  iteratedFDeriv ℝ (i + j) f p
    (Fin.append (fun _ : Fin i => ((1 : ℝ), (0 : ℝ))) (fun _ : Fin j => ((0 : ℝ), (1 : ℝ))))

/-- `L = log(w / w₀)` with `w₀ = w(1, 0)`, for a function `w` with `w₀ ≠ 0`; near `(1, 0)` the quotient is
positive. -/
def logProfile (w : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := Real.log (w p / w ((1 : ℝ), (0 : ℝ)))

/-- The fourteen constants of the reduced system, for the profile functions `h`, `w`, in the order of
`TStar.Constants`: `δ = -i w₀/2` with `w₀ = w(1, 0)`; `h_F, h_FF, h_FFF, h_FFFF`, the first four `F`-derivatives
of `h` at `(1, 0)`; `ω_F, ω_G`, the first, `ℓ_FF, ℓ_FG, ℓ_GG`, the second, and `m_FFF, m_FFG, m_FGG, m_GGG`, the
third derivatives of `L = log(w / w₀)` at `(1, 0)`. All but `δ` are real numbers. -/
def profileConstants (h w : ℝ × ℝ → ℝ) : TStar.Constants ℂ where
  dl := -Complex.I * (w ((1 : ℝ), (0 : ℝ)) : ℂ) / 2
  hF := (partialFG h 1 0 (1, 0) : ℝ)
  hFF := (partialFG h 2 0 (1, 0) : ℝ)
  hFFF := (partialFG h 3 0 (1, 0) : ℝ)
  hFFFF := (partialFG h 4 0 (1, 0) : ℝ)
  omF := (partialFG (logProfile w) 1 0 (1, 0) : ℝ)
  omG := (partialFG (logProfile w) 0 1 (1, 0) : ℝ)
  lFF := (partialFG (logProfile w) 2 0 (1, 0) : ℝ)
  lFG := (partialFG (logProfile w) 1 1 (1, 0) : ℝ)
  lGG := (partialFG (logProfile w) 0 2 (1, 0) : ℝ)
  mFFF := (partialFG (logProfile w) 3 0 (1, 0) : ℝ)
  mFFG := (partialFG (logProfile w) 2 1 (1, 0) : ℝ)
  mFGG := (partialFG (logProfile w) 1 2 (1, 0) : ℝ)
  mGGG := (partialFG (logProfile w) 0 3 (1, 0) : ℝ)

/-- The field `B` is normalized along the curve `γ`: `|B| = 1` at every point of the curve. -/
def IsNormalizedAlong (γ : ℝ → E3) (B : E3 → E3) : Prop := ∀ t, ‖B (γ t)‖ = 1

/-- The first field `B/b` of the normalization `(B/b, b u)` of the fields `(B, u)` along the curve `γ`, with
`b = |B(γ 0)|`. For a pair, `|B| = b` on the whole curve (M156 Prop. `prop:field` (a)); this is a theorem, not part
of the definition. -/
def normalizedB (γ : ℝ → E3) (B : E3 → E3) : E3 → E3 := fun x => ‖B (γ 0)‖⁻¹ • B x

/-- The second field `b u` of the normalization `(B/b, b u)` of the fields `(B, u)` along the curve `γ`, with
`b = |B(γ 0)|`. -/
def normalizedU (γ : ℝ → E3) (B u : E3 → E3) : E3 → E3 := fun x => ‖B (γ 0)‖ • u x

end

end QS
