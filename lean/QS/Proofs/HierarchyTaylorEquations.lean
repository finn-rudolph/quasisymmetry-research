module

public import QS.Proofs.HierarchySeries

/-! Coefficient form of the field equations, including the Laplace recursion. Every
formula is evaluated on the actual Cartesian coordinate functions of the vacuum field. -/

@[expose] public section

namespace QS.BishopTube

inductive Quantity | scale | tangent | normalX | normalY | potential | F | G | H | W | kx | ky
inductive Equation | gradientS | gradientX | gradientY | laplace | norm | alongF | alongG | volume

namespace Equation

open DirectionalJets
open scoped ContDiff Topology

abbrev E := Formula Quantity

def A : E := .atom .scale
def T : E := .atom .tangent
def X : E := .atom .normalX
def Y : E := .atom .normalY
def C : E := .atom .potential
def F : E := .atom .F
def G : E := .atom .G
def H : E := .atom .H
def W : E := .atom .W

def area (f g : E) : E := f.dx * g.dy - f.dy * g.dx
def transport (f : E) : E := T * f.ds + A * (X * f.dx + Y * f.dy)

def lhs : Equation → E
  | .gradientS => C.ds
  | .gradientX => C.dx
  | .gradientY => C.dy
  | .laplace => T.ds + A * (X.dx + Y.dy)
  | .norm => F
  | .alongF => A * G
  | .alongG => A * H
  | .volume => A * W

def rhs : Equation → E
  | .gradientS => A * T
  | .gradientX => X
  | .gradientY => Y
  | .laplace => (.atom .kx : E) * X + (.atom .ky : E) * Y
  | .norm => T*T + X*X + Y*Y
  | .alongF => transport F
  | .alongG => transport G
  | .volume => F.ds * area G C + G.ds * area C F + C.ds * area F G

noncomputable def functions (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (χ : E3 → ℝ) : Quantity → Sheet → ℝ
  | .scale => scale σ e₁ e₂
  | .tangent => tFlux σ e₁ e₂ B
  | .normalX => xFlux σ e₁ e₂ B
  | .normalY => yFlux σ e₁ e₂ B
  | .potential => pull σ e₁ e₂ χ
  | .F => pull σ e₁ e₂ (fieldF B)
  | .G => pull σ e₁ e₂ (fieldG B)
  | .H => pull σ e₁ e₂ (fieldH B)
  | .W => pull σ e₁ e₂ (fieldW B)
  | .kx => fun p => (complexCurvature σ e₁ e₂ p.1).re
  | .ky => fun p => (complexCurvature σ e₁ e₂ p.1).im

theorem coefficients {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {U : Set Sheet} {χ : E3 → ℝ}
    (hU : IsOpen U) (Eqs : Equations B σ e₁ e₂ U χ) {s : ℝ} (hp : (s,0) ∈ U) (e : Equation)
    {i j : ℕ} (hL : e.lhs.valid (i+j)) (hR : e.rhs.valid (i+j)) :
    let J := Formula.actual (functions B σ e₁ e₂ χ)
    e.lhs.coeff J i j s = e.rhs.coeff J i j s := by
  let V := functions B σ e₁ e₂ χ
  have hs (q : Quantity) : ContDiffOn ℝ ∞ (V q) U := by
    cases q
    exacts [Eqs.smoothScale,Eqs.smoothT,Eqs.smoothX,Eqs.smoothY,Eqs.smoothPotential,Eqs.smoothF,
      Eqs.smoothG,Eqs.smoothH,Eqs.smoothW,Eqs.smoothKx,Eqs.smoothKy]
  have eq (p : Sheet) (hp : p ∈ U) : e.lhs.field V p = e.rhs.field V p := by
    cases e
    · exact (Eqs.gradient p hp).1
    · exact (Eqs.gradient p hp).2.1
    · exact (Eqs.gradient p hp).2.2
    · exact Eqs.divergence p hp
    · change pull σ e₁ e₂ (fieldF B) p = tFlux σ e₁ e₂ B p * tFlux σ e₁ e₂ B p +
        xFlux σ e₁ e₂ B p * xFlux σ e₁ e₂ B p + yFlux σ e₁ e₂ B p * yFlux σ e₁ e₂ B p
      simpa only [sq] using Eqs.norm p hp
    · exact Eqs.along _ Eqs.smoothF (fun p hp => (Eqs.differentiableFG p hp).1) p hp
    · exact Eqs.along _ Eqs.smoothG (fun p hp => (Eqs.differentiableFG p hp).2) p hp
    · exact Eqs.volume p hp
  exact (Formula.sound hU hs _ hL hp).symm.trans
    ((cf_congr (Filter.eventuallyEq_of_mem (hU.mem_nhds hp) eq) i j).trans (Formula.sound hU hs _ hR hp))

end Equation
end QS.BishopTube
