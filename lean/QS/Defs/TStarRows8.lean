module

public import QS.Data.TStarRows8
public import QS.Data.TStarUpperCoefficients
public import QS.Defs.TStarSystem

/-! M163, Theorem A (`swarm/M163/lane/result.md` §1). The eight chart rows come from
M146's expanded tables. `TStarUpperCoefficients` combines the five coefficients in
M163's `work/syzygy_coeffs.txt` with the displayed binomial coefficient on R₃. -/

@[expose] public section

namespace QS.TStar

/-- M146's chart order: Xi, W12, W21, H04, H13, H22, H31, H40. -/
def rowTable8 (j : Fin 8) : TermTable :=
  Fin.addCases (motive := fun _ : Fin (4 + 4) => TermTable)
    rowTable ![Cert.A1.R4_H13, Data.R5_H22, Data.R6_H31, Data.R7_H40] j

noncomputable section

/-- The eight rows specialized to the fixed constants in the Laurent chart ring. -/
def row8 (k : Constants ℂ) (j : Fin 8) : ChartRing := proj (specialize k (rowTable8 j))

/-- The six generators in the order of M163's coefficient tables.
The last two are ordinary first derivatives in the chart ring. -/
def theoremAGenerators (k : Constants ℂ) : Fin 6 → ChartRing :=
  ![row k 0, row k 1, row k 2, row k 3, D k (row k 1), D k (row k 2)]

/-- The right side of identity A(i+1). In the generator order above, the coefficient
of R₀ is −τᵢ₊₁ and the coefficient of R₃ is binom(4,i+1)/t^(i+1). -/
def upperRowExpansion (k : Constants ℂ) (i : Fin 4) : ChartRing :=
  ∑ j : Fin 6, proj (specialize k (UpperSeed.coefficients i j)) * theoremAGenerators k j

end
end QS.TStar
