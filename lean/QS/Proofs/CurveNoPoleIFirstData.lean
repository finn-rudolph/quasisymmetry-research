module

public import QS.Proofs.CurveNoPoleIIndicial
public import QS.Proofs.CurveNoPoleIResonance
public import QS.Data.CurveNoPoleIFormR1
public import QS.Data.CurveNoPoleIFormR2
public import QS.Data.CurveNoPoleIFormS43
public import QS.Data.CurveNoPoleIFormS2

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar Indicial HahnSeries
noncomputable section

def forms : FiniteChart → Rows
  | .boundedOne => R1.rows
  | .boundedTwo => R2.rows
  | .wallFourThirds => S43.rows
  | _ => S2.rows

def amplitude (ch : FiniteChart) (m : ℕ) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series) (d : ℕ) :
    Fin 3 → ℂ := fun i => (expanded ch m k φ i).coeff (d:ℤ)

def firstLetters (ch : FiniteChart) (m : ℕ) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series)
    (d i : ℕ) : ℂ :=
  if i = 24 then (expanded ch m k φ 2).coeff 0
  else if i = 25 then amplitude ch m k φ d 0
  else if i = 26 then amplitude ch m k φ d 1
  else if i = 27 then amplitude ch m k φ d 2
  else if i = 28 then (exponent ch m d : ℂ)
  else if 29 ≤ i ∧ i < 43 then GermCell.parameter k (i-29) else 0

end
end QS.CurveNoPoleIProof
