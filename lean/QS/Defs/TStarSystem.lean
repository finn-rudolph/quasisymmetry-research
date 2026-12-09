module

public import QS.Data.TStar4
public import QS.Defs.TStarChart

/-! Specialization of the field and rows of `statements/N_proof_nodes.md` §4 at fixed
complex constants, followed by the differential ideal of §5(b) with four generators. -/

@[expose] public section

namespace QS.TStar

def fieldTable : Coord → TermTable
  | .t => Data.D_t
  | .c => Data.D_c
  | .d => Data.D_d
  | .a => Data.D_a
  | .u => Data.D_u
  | .v => Data.D_v
  | .eta => Data.D_e

def rowTable : Fin 4 → TermTable := ![Data.R0_Xi, Data.R1_W12, Data.R2_W21, Data.R3_H04]

noncomputable section

/-- Send the seven coordinates and the three inverse symbols to the corresponding
indeterminates, and specialize the fourteen parameters to complex scalar coefficients. -/
def specialize (k : Constants ℂ) (s : TermTable) : Poly :=
  s.eval (symbols (x .t) (x .c) (x .d) (x .a) (x .u) (x .v) (x .eta)
    (xi 0) (xi 1) (xi 2) MvPolynomial.C k)

def field (k : Constants ℂ) (i : Coord) : Poly := specialize k (fieldTable i)

/-- The ℂ-derivation of the chart ring at the chosen constants. -/
def D (k : Constants ℂ) : Derivation ℂ ChartRing ChartRing := chartDerivation (field k)

def row (k : Constants ℂ) (j : Fin 4) : ChartRing := proj (specialize k (rowTable j))

/-- All ordinary iterates, including the four rows themselves at order zero. -/
def J (k : Constants ℂ) : Ideal ChartRing :=
  Ideal.span (Set.range fun nj : ℕ × Fin 4 => (D k)^[nj.1] (row k nj.2))

end
end QS.TStar
