module

public import QS.Defs.Tube
public import QS.Defs.AxisData
public import QS.Defs.CertPoly
public import Mathlib.Analysis.Calculus.IteratedDeriv.Defs

/-! The levels of the near-axis hierarchy, and the values of its jet rows along an arc.
A vacuum arc is an arc of a field line of a `C^∞` curl-free and divergence-free field `B`, parametrized by arclength
with `|B| = 1` on it. For functions `h`, `w` of `(F, G)`, level `n` holds on the arc if the fibre coefficients of
`R = H - h(F, G)` of degree at most `n - 1` and those of `S = W - w(F, G)` of degree at most `n - 2` vanish along it.
The jet rows are polynomials (`QS/Data/JetRows*.lean`, in the format of `QS/Defs/CertPoly.lean`) in the symbols
`i, K, K̄, 1/K, 1/K̄, g, ḡ`, thirteen constants and `Q_j, Q̄_j`; `jetVal` is the valuation of these symbols and
`axisJets` its value along an arc, the bars being complex conjugates.
Source: `swarm/M145/hierarchy.md` §1 ((D), Level `n`), §4 (the ring of the rows), §6 (Conventions);
`rounds/R19/formalization_plan/definitions.md` #11; English text `lean/statements/GenuineRows.md`, Definitions. -/

@[expose] public section

namespace QS

open scoped ContDiff ComplexConjugate

noncomputable section

/-- `σ`, on the parameter set `I`, is a vacuum arc of the field `B` in `N`: `N` is open, `B` is `C^∞`, curl-free
and divergence-free on `N`, `σ` maps `I` into `N`, and on `I` it is a field line of `B` parametrized by arclength
with `|B| = 1`: `σ'(s) = B(σ s)` and `|B(σ s)| = 1` (the predicate `IsAxisArc`, with the arc as its own curve). -/
structure IsVacuumArc (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (I : Set ℝ) : Prop where
  isOpen : IsOpen N
  contDiffOn : ContDiffOn ℝ ∞ B N
  curl_eq : ∀ x ∈ N, curl B x = 0
  div_eq : ∀ x ∈ N, divergence B x = 0
  image_subset : σ '' I ⊆ N
  arc : IsAxisArc σ B σ I

/-- The defect of the profile relation (D) of the functions `h`, `w` of `(F, G)`:
`∂_G h - G ∂_F L - h ∂_G L` with `L = log(w / w(1, 0))`, at the point `p = (F, G)`. -/
def profileDefect (h w : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  partialFG h 0 1 p - p.2 * partialFG (logProfile w) 1 0 p - h p * partialFG (logProfile w) 0 1 p

/-- `(h, w)` is a formal profile: `h` and `w` are `C^∞` at `(1, 0)`, `w(1, 0) ≠ 0`, and the profile relation (D),
`∂_G h = G ∂_F L + h ∂_G L` with `L = log(w / w(1, 0))`, holds to infinite order at `(1, 0)`: every partial
derivative of its defect vanishes there. -/
structure IsFormalProfile (h w : ℝ × ℝ → ℝ) : Prop where
  contDiffAt_h : ContDiffAt ℝ ∞ h ((1 : ℝ), (0 : ℝ))
  contDiffAt_w : ContDiffAt ℝ ∞ w ((1 : ℝ), (0 : ℝ))
  w_ne_zero : w ((1 : ℝ), (0 : ℝ)) ≠ 0
  relation : ∀ i j : ℕ, partialFG (profileDefect h w) i j ((1 : ℝ), (0 : ℝ)) = 0

/-- `R = H - h(F, G)`, for the field `B` and the function `h`. -/
def residualH (B : E3 → E3) (h : ℝ × ℝ → ℝ) (x : E3) : ℝ := fieldH B x - h (fieldF B x, fieldG B x)

/-- `S = W - w(F, G)`, for the field `B` and the function `w`. -/
def residualW (B : E3 → E3) (w : ℝ × ℝ → ℝ) (x : E3) : ℝ := fieldW B x - w (fieldF B x, fieldG B x)

/-- Level `n` holds on the parameter set `I` of the curve `σ` with the frame `(e₁, e₂)`, for the field `B` and the
functions `h`, `w`: at every `s ∈ I`, the fibre coefficients `R_ab(s)` with `a + b ≤ n - 1` and `S_ab(s)` with
`a + b ≤ n - 2` vanish, where `R = H - h(F, G)` and `S = W - w(F, G)`. (The source defines it for `n ≥ 2`.) -/
def IsLevel (n : ℕ) (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (I : Set ℝ) : Prop :=
  ∀ s ∈ I, (∀ a b : ℕ, a + b + 1 ≤ n → fibreCoeff (residualH B h) σ e₁ e₂ s a b = 0) ∧
    (∀ a b : ℕ, a + b + 2 ≤ n → fibreCoeff (residualW B w) σ e₁ e₂ s a b = 0)

/-- The valuation of the symbols of the jet rows (the variables of `QS/Data/JetRows*.lean`), with the barred
symbols independent: `0 ↦ i`, `1 ↦ K`, `2 ↦ K̄`, `3 ↦ 1/K`, `4 ↦ 1/K̄`, `5 ↦ g`, `6 ↦ ḡ`; `7, …, 19 ↦` the constants
`h_F, h_FF, h_FFF, h_FFFF, ω_F, ω_G, ℓ_FF, ℓ_FG, ℓ_GG, m_FFF, m_FFG, m_FGG, m_GGG` of `k` (its `δ` does not enter);
`20 + 2j ↦ Q_j` and `21 + 2j ↦ Q̄_j`. -/
def jetVal (K Kb g gb : ℂ) (Q Qb : ℕ → ℂ) (k : TStar.Constants ℂ) : ℕ → ℂ
  | 0 => Complex.I
  | 1 => K
  | 2 => Kb
  | 3 => K⁻¹
  | 4 => Kb⁻¹
  | 5 => g
  | 6 => gb
  | 7 => k.hF
  | 8 => k.hFF
  | 9 => k.hFFF
  | 10 => k.hFFFF
  | 11 => k.omF
  | 12 => k.omG
  | 13 => k.lFF
  | 14 => k.lFG
  | 15 => k.lGG
  | 16 => k.mFFF
  | 17 => k.mFFG
  | 18 => k.mFGG
  | 19 => k.mGGG
  | n + 20 => if n % 2 = 0 then Q (n / 2) else Qb (n / 2)

/-- The jets of the axis data of the field `B` along `σ` in the frame `(e₁, e₂)` at the parameter `s`, with the
constants `k`: `jetVal` at `K(s)`, `g(s)`, the derivatives `Q_j = Q^(j)(s)` of the quadrupole, and their complex
conjugates for the barred symbols. -/
def axisJets (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (k : TStar.Constants ℂ) (s : ℝ) : ℕ → ℂ :=
  jetVal (complexCurvature σ e₁ e₂ s) (conj (complexCurvature σ e₁ e₂ s))
    (axisG B σ e₁ e₂ s) (conj (axisG B σ e₁ e₂ s))
    (fun j => iteratedDeriv j (quadrupole B σ e₁ e₂) s)
    (fun j => conj (iteratedDeriv j (quadrupole B σ e₁ e₂) s)) k

/-- The jets of six complex functions `K, K̄, g, ḡ, Q, Q̄` of a real parameter at `s`, with the constants `k`: the
barred functions are independent, and `Q_j`, `Q̄_j` are the `j`-th derivatives of `Q`, `Q̄` at `s`. -/
def curveJets (K Kb g gb Q Qb : ℝ → ℂ) (k : TStar.Constants ℂ) (s : ℝ) : ℕ → ℂ :=
  jetVal (K s) (Kb s) (g s) (gb s) (fun j => iteratedDeriv j Q s) (fun j => iteratedDeriv j Qb s) k

/-- The chart coordinates `(t, c, d, a, u, v, η)` of the functions `K, K̄, g, Q, Q̄` at `s`: `chartPoint` at their
values and at the first two derivatives of `Q` and `Q̄`. -/
def curveChartPoint (K Kb g Q Qb : ℝ → ℂ) (s : ℝ) : TStar.Coord → ℂ :=
  chartPoint (K s) (Kb s) (g s) (Q s) (Qb s) (deriv Q s) (deriv Qb s) (deriv (deriv Q) s) (deriv (deriv Qb) s)

/-- The value at the jets `x` of the source polynomial stored as the list `p` with the denominator `den`
(`p = den * f`): `eval x p / den`. -/
def jetValue (p : Cert.CPoly) (den : ℕ) (x : ℕ → ℂ) : ℂ := Cert.eval x p / den

/-- The value at the parameter `s` of the arc of the row stored as `(p, den)`: its value at the jets of the axis
data of `B` along `σ` in the frame `(e₁, e₂)`, with the constants of the functions `h`, `w`. -/
def rowAt (p : Cert.CPoly) (den : ℕ) (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) : ℂ :=
  jetValue p den (axisJets B σ e₁ e₂ (profileConstants h w) s)

/-- Real constants as complex constants. -/
def complexConstants (k : TStar.Constants ℝ) : TStar.Constants ℂ where
  dl := k.dl
  hF := k.hF
  hFF := k.hFF
  hFFF := k.hFFF
  hFFFF := k.hFFFF
  omF := k.omF
  omG := k.omG
  lFF := k.lFF
  lFG := k.lFG
  lGG := k.lGG
  mFFF := k.mFFF
  mFFG := k.mFFG
  mFGG := k.mFGG
  mGGG := k.mGGG

end

end QS
