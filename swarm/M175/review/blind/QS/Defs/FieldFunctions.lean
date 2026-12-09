module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.Gradient.Basic

@[expose] public section

namespace QS

noncomputable section

def fieldDeriv (B : E3 → E3) (f : E3 → ℝ) (x : E3) : ℝ := fderiv ℝ f x (B x)

def fieldF (B : E3 → E3) (x : E3) : ℝ := ‖B x‖ ^ 2

def fieldG (B : E3 → E3) : E3 → ℝ := fieldDeriv B (fieldF B)

def fieldH (B : E3 → E3) : E3 → ℝ := fieldDeriv B (fieldG B)

def fieldW (B : E3 → E3) (x : E3) : ℝ :=
  inner ℝ (cross (gradient (fieldF B) x) (gradient (fieldG B) x)) (B x)

end

end QS
