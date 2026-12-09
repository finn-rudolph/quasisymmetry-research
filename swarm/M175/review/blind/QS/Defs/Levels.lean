module

public import QS.Defs.Tube
public import QS.Defs.AxisData
public import QS.Defs.CertPoly
public import Mathlib.Analysis.Calculus.IteratedDeriv.Defs

@[expose] public section

namespace QS

open scoped ContDiff ComplexConjugate

noncomputable section

structure IsVacuumArc (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (I : Set ℝ) : Prop where
  isOpen : IsOpen N
  contDiffOn : ContDiffOn ℝ ∞ B N
  curl_eq : ∀ x ∈ N, curl B x = 0
  div_eq : ∀ x ∈ N, divergence B x = 0
  image_subset : σ '' I ⊆ N
  arc : IsAxisArc σ B σ I

def profileDefect (h w : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  partialFG h 0 1 p - p.2 * partialFG (logProfile w) 1 0 p - h p * partialFG (logProfile w) 0 1 p

structure IsFormalProfile (h w : ℝ × ℝ → ℝ) : Prop where
  contDiffAt_h : ContDiffAt ℝ ∞ h ((1 : ℝ), (0 : ℝ))
  contDiffAt_w : ContDiffAt ℝ ∞ w ((1 : ℝ), (0 : ℝ))
  w_ne_zero : w ((1 : ℝ), (0 : ℝ)) ≠ 0
  relation : ∀ i j : ℕ, partialFG (profileDefect h w) i j ((1 : ℝ), (0 : ℝ)) = 0

def residualH (B : E3 → E3) (h : ℝ × ℝ → ℝ) (x : E3) : ℝ := fieldH B x - h (fieldF B x, fieldG B x)

def residualW (B : E3 → E3) (w : ℝ × ℝ → ℝ) (x : E3) : ℝ := fieldW B x - w (fieldF B x, fieldG B x)

def IsLevel (n : ℕ) (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (I : Set ℝ) : Prop :=
  ∀ s ∈ I, (∀ a b : ℕ, a + b + 1 ≤ n → fibreCoeff (residualH B h) σ e₁ e₂ s a b = 0) ∧
    (∀ a b : ℕ, a + b + 2 ≤ n → fibreCoeff (residualW B w) σ e₁ e₂ s a b = 0)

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

def axisJets (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (k : TStar.Constants ℂ) (s : ℝ) : ℕ → ℂ :=
  jetVal (complexCurvature σ e₁ e₂ s) (conj (complexCurvature σ e₁ e₂ s))
    (axisG B σ e₁ e₂ s) (conj (axisG B σ e₁ e₂ s))
    (fun j => iteratedDeriv j (quadrupole B σ e₁ e₂) s)
    (fun j => conj (iteratedDeriv j (quadrupole B σ e₁ e₂) s)) k

def curveJets (K Kb g gb Q Qb : ℝ → ℂ) (k : TStar.Constants ℂ) (s : ℝ) : ℕ → ℂ :=
  jetVal (K s) (Kb s) (g s) (gb s) (fun j => iteratedDeriv j Q s) (fun j => iteratedDeriv j Qb s) k

def curveChartPoint (K Kb g Q Qb : ℝ → ℂ) (s : ℝ) : TStar.Coord → ℂ :=
  chartPoint (K s) (Kb s) (g s) (Q s) (Qb s) (deriv Q s) (deriv Qb s) (deriv (deriv Q) s) (deriv (deriv Qb) s)

def jetValue (p : Cert.CPoly) (den : ℕ) (x : ℕ → ℂ) : ℂ := Cert.eval x p / den

def rowAt (p : Cert.CPoly) (den : ℕ) (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) : ℂ :=
  jetValue p den (axisJets B σ e₁ e₂ (profileConstants h w) s)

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
