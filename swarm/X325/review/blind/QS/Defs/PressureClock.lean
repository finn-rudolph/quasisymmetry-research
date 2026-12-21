module

public import QS.Defs.PressureGerms
public import Mathlib.Analysis.Complex.Exponential
public import Mathlib.LinearAlgebra.FiniteDimensional.Defs

@[expose] public section

namespace QS

noncomputable section

def TransportPairs.ActiveAt (c : TransportPairs) (s : ℝ) (j m : ℕ) : Prop :=
  0 < c.a j m s ^ 2 + c.b j m s ^ 2

def PressureData.ActiveThroughAt (d : PressureData) (s : ℝ) (r : ℕ) : Prop :=
  ∃ j m : ℕ, j ≤ r ∧ TransportPairs.slot j m ∧ d.modes.ActiveAt s j m

namespace Pressure

def TaylorRowsThrough (d : PressureData) (s : ℝ) (r : ℕ) : Prop :=
  taylorAt (fun l => 2 * d.τ l + d.kSq l * deriv d.σ l +
    d.profiles.n * ((d.kSq l)⁻¹ + d.kSq l * (1 + d.σ l ^ 2)) - 2 * d.profiles.I₂) s = 0 ∧
  ∀ m : ℕ, 2 ≤ m → m ≤ r + 1 →
    taylorAt (Q d m) s = 0 ∧ ∀ i : ℕ, 2 ≤ i → i < m → taylorAt (C d m i) s = 0

def derivativeSeries (f : ℝ → ℝ) (s : ℝ) (a : ℕ) : LaurentSeries ℂ :=
  taylorAt (iteratedDeriv a f) s

end Pressure

namespace PressureData

open Pressure

def clockAt (d : PressureData) (s : ℝ) : LaurentSeries ℂ :=
  (PowerSeries.mk fun j => iteratedDeriv j
    (fun l : ℝ => Complex.exp (Complex.I * (d.profiles.g⁻¹ : ℝ) * l)) s /
      (j.factorial : ℂ) : PowerSeries ℂ)

def clockField (d : PressureData) (s : ℝ) : IntermediateField ℂ (LaurentSeries ℂ) :=
  IntermediateField.adjoin ℂ {d.clockAt s}

def curvatureJetField (d : PressureData) (s : ℝ) (b : ℕ) :
    IntermediateField ℂ (LaurentSeries ℂ) :=
  IntermediateField.adjoin ℂ (derivativeSeries d.k s '' Set.Iic b)

def curvatureField (d : PressureData) (s : ℝ) : IntermediateField ℂ (LaurentSeries ℂ) :=
  IntermediateField.adjoin ℂ (Set.range (derivativeSeries d.k s))

def curvatureClockField (d : PressureData) (s : ℝ) : IntermediateField ℂ (LaurentSeries ℂ) :=
  IntermediateField.adjoin ℂ (insert (d.clockAt s) (Set.range (derivativeSeries d.k s)))

def FiniteClockStateAt (d : PressureData) (s : ℝ) (r : ℕ) : Prop :=
  let E := IntermediateField.adjoin (d.clockField s)
    {taylorAt d.k s, taylorAt d.σ s, taylorAt d.τ s}
  FiniteDimensional (d.clockField s) E ∧
    ∀ a : ℕ, derivativeSeries d.k s a ∈ E ∧ derivativeSeries d.σ s a ∈ E ∧
      derivativeSeries d.τ s a ∈ E ∧ derivativeSeries d.x s a ∈ E ∧
      derivativeSeries d.pD s a ∈ E ∧ derivativeSeries d.Yc s a ∈ E ∧
      ∀ j m : ℕ, j ≤ r → TransportPairs.slot j m →
        derivativeSeries (d.modes.a j m) s a ∈ E ∧ derivativeSeries (d.modes.b j m) s a ∈ E

end PressureData

end

end QS
