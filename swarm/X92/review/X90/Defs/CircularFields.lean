module

public import QS.X90.Defs.Space
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! Explicit fields for the nonvacuity witnesses for M156, §0, Corollary 2. -/

@[expose] public section

namespace QS.X90.CircleWitness

noncomputable section

/-- The unit circle in the horizontal coordinate plane. -/
def path (t : ℝ) : E3 := !₂[Real.cos t, Real.sin t, 0]

/-- The generator of rotation about the vertical axis. -/
def rotation (p : E3) : E3 := !₂[-p 1, p 0, 0]

/-- Squared distance from the vertical axis. -/
def radiusSq (p : E3) : ℝ := p 0 ^ 2 + p 1 ^ 2

/-- The reciprocal squared radius, used on the domain where the radius is nonzero. -/
def invRadiusSq (p : E3) : ℝ := (radiusSq p)⁻¹

/-- The neighbourhood of the unit circle obtained by deleting the vertical axis. -/
def domain : Set E3 := {p | radiusSq p ≠ 0}

/-- The azimuthal vacuum field plus a divergence-free poloidal perturbation of amplitude `a`. -/
def field (a : ℝ) (p : E3) : E3 :=
  !₂[-p 1 * invRadiusSq p + a * p 0 * p 2, p 0 * invRadiusSq p + a * p 1 * p 2,
     a * (1 - radiusSq p - p 2 ^ 2)]

/-- The rotation generator with the same poloidal perturbation as `field 1`. -/
def perturbedRotation (p : E3) : E3 :=
  !₂[-p 1 + p 0 * p 2, p 0 + p 1 * p 2, 1 - radiusSq p - p 2 ^ 2]

end

end QS.X90.CircleWitness
