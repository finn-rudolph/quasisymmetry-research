module

public import QS.Defs.Space

@[expose] public section

namespace QS.FillingExample

noncomputable section

def q (x : E3) : ℝ := x 0 ^ 2 + x 1 ^ 2

def s (x : E3) : ℝ := (q x - 1) ^ 2 + q x * x 2 ^ 2

def U : Set E3 := {x | s x < 1 / 4}

def Γ : Set E3 := {x | q x = 1 ∧ x 2 = 0}

def I : Set ℝ := Set.Ioo 0 (1 / 4)

def north : E3 := !₂[0, 0, 1]

def resonant (x : E3) : E3 := !₂[-x 1 / q x, x 0 / q x, 0]

def varying (x : E3) : E3 :=
  !₂[-2 * x 0 * x 2 - x 1 / q x,
     -2 * x 1 * x 2 + x 0 / q x,
     4 * (q x - 1) + 2 * x 2 ^ 2]

def pressure (p₀ : ℝ) (x : E3) : ℝ := p₀ - 10 * s x

end

end QS.FillingExample
