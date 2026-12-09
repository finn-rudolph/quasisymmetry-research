module

public import QS.Defs.FieldFunctions
public import QS.Defs.TStarTerms
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

@[expose] public section

namespace QS

open scoped ContDiff

noncomputable section

structure IsProfile (B : E3 → E3) (U : Set E3) (h w : ℝ × ℝ → ℝ) : Prop where
  isOpen : IsOpen U
  W_ne_zero : ∀ x ∈ U, fieldW B x ≠ 0
  H_eq : ∀ x ∈ U, fieldH B x = h (fieldF B x, fieldG B x)
  W_eq : ∀ x ∈ U, fieldW B x = w (fieldF B x, fieldG B x)
  contDiffAt_h : ContDiffAt ℝ ∞ h ((1 : ℝ), (0 : ℝ))
  contDiffAt_w : ContDiffAt ℝ ∞ w ((1 : ℝ), (0 : ℝ))
  w_ne_zero : w ((1 : ℝ), (0 : ℝ)) ≠ 0

def partialFG (f : ℝ × ℝ → ℝ) (i j : ℕ) (p : ℝ × ℝ) : ℝ :=
  iteratedFDeriv ℝ (i + j) f p
    (Fin.append (fun _ : Fin i => ((1 : ℝ), (0 : ℝ))) (fun _ : Fin j => ((0 : ℝ), (1 : ℝ))))

def logProfile (w : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := Real.log (w p / w ((1 : ℝ), (0 : ℝ)))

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

def IsNormalizedAlong (γ : ℝ → E3) (B : E3 → E3) : Prop := ∀ t, ‖B (γ t)‖ = 1

def normalizedB (γ : ℝ → E3) (B : E3 → E3) : E3 → E3 := fun x => ‖B (γ 0)‖⁻¹ • B x

def normalizedU (γ : ℝ → E3) (B u : E3 → E3) : E3 → E3 := fun x => ‖B (γ 0)‖ • u x

end

end QS
